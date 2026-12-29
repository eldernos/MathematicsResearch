# Mixed quadratic traces and three quarters of an orbit

**Paper proof (E1–E3).** Fix a real quadratic irrational $x$ whose field has a unit $u>1$ of norm $-1$. For every integer $N\ge5$ we can construct an integer base $b_N$ in deterministic time polynomial in $N$, with

~~~math
\ell(b_N)=O_x(N^2\log N),\qquad
D_N(x;b_N)>\frac34+\frac1{8N}.
~~~

Here $\ell$ counts binary digits. For $N\ge2$ a simpler construction with $O_x(N^2)$ bits gives $D_N>3/4-13/(16N)$. Examples include $\sqrt2$ and $\varphi=(1+\sqrt5)/2$, using $1+\sqrt2$ and $\varphi$ respectively. The base changes with the horizon. Neither bound promises $b_N\le 2^N$, a star discrepancy threshold, or an extension to fields without such a unit. The strict improvement shrinks with $N$.

Take $y_i=\{b^i x\}$ for $0\le i<N$, including $y_0$. Extreme discrepancy $D_N$ is the supremum of the absolute difference between empirical mass and length on half-open subintervals of $[0,1)$. Star discrepancy $D_N^\star$ restricts the left endpoint to zero. Write $\|v\|$ for distance to the nearest integer. If $H$ samples satisfy $\|b^i x\|<r<1/2$, the interval $[r,1-r)$ contains at most $N-H$ samples. Thus $D_N\ge H/N-2r$. In fact the inequality is strict, since we can decrease $r$ slightly while retaining the finite set of hits.

The [blind derivation E0](../../../reviews/phase98/E0-blind.md) found the two scales independently. We use [D1](../HalfThreshold/README.md#21-statement-and-independent-proof-weyl-differencing--triangular-tent) to recover one additional sample, and [GF-697 §4](../../phase96/BinarySearch/README.md#4-a-single-permutation-for-arbitrary-polynomial-lists) to schedule the bases. These are paper arguments. [Finite checks](#finite-certificate) certify only the indicated inputs. No Lean verification, priority claim or benchmark change is asserted. Cross-model review is not independent human peer review.

## E1. Integer traces and signed errors

Fix an integer $A\ge1$ such that $Ax$ is an algebraic integer, for example the positive leading coefficient of an integral quadratic equation for $x$. Bars denote the other embedding. Fix integers $q\ge1$, odd $k\ge1$, and even $m\ge N$. Put

~~~math
z=u^k,\qquad f(Z)=Z-Z^{-1}+Z^m+Z^{-m},\qquad b=Aq f(z).
~~~

Since $\bar z=-z^{-1}$, the two summands $z-z^{-1}$ and $z^m+z^{-m}$ are the traces of $u^k$ and $u^{km}$. Both are positive integers and the second exceeds two. In particular $b$ is a base. The identity $f(-Z^{-1})=f(Z)$ gives $c_{-t}=(-1)^t c_t$ for the coefficients of $f^i=\sum_t c_t Z^t$.

For $1\le i<N$ subtract the integer

~~~math
M_i=A^{i-1}q^i\sum_{t>0}c_t\,\mathrm{Tr}((Ax)z^t).
~~~

Each positive power cancels exactly. Its partner leaves the difference of the two embeddings of $x$ times the conjugate power. Hence

~~~math
b^i x-M_i=(Aq)^i c_0x+\delta_i,\qquad
\delta_i=(Aq)^i(x-\bar x)\sum_{t>0}(-1)^t c_t z^{-t}.
~~~

The sum of absolute coefficients is at most $4^i$ by convolution. Thus

~~~math
\|b^ix-(Aq)^i c_0x\|\le|\delta_i|
\le |x-\bar x|(4Aq)^N/z.
~~~

The sign may change. Even complete control of the circular distance does not place all these points on one side of zero.

## E2. Which constant terms vanish?

Write an exponent as $a+mh$, with $a$ the signed excess of small steps and $h$ that of large steps. If $h\ne0$, then $|a|\le i-1<m$ for $i<m$. A zero exponent therefore requires $a=h=0$. Each pair of opposite steps must balance separately, so an odd power has no constant term.

At $i=2s$ let $j$ be the number of **each** small step. There are $s-j$ of each large step, with sign $(-1)^j$ from the small negative steps. Counting arrangements gives

~~~math
[Z^0] f^{2s}
=\sum_{j=0}^s\frac{(-1)^j(2s)!}{j!^2(s-j)!^2}
=\binom{2s}{s}\sum_{j=0}^s(-1)^j\binom{s}{j}^2
=\binom{2s}{s}[v^s] (1-v^2)^s .
~~~

The last equality multiplies $(1-v)^s$ by $(1+v)^s$. The extracted coefficient vanishes for odd $s$ and equals $(-1)^{s/2}\binom{s}{s/2}$ otherwise. Thus precisely the indices $4\nmid i$ vanish in the stated range, with $c_0=1$ at zero and $c_0=-12$ at four when $4<m$.

### Four failure controls

* **Too small a frequency.** At $N=8,m=6,i=7$ there are seven placements of one large step against six small steps in each direction. Both signs are positive, giving $14$ instead of zero. Some smaller choices work for short horizons. The condition is sufficient.
* **Odd $m$.** For $m=7$ conjugation negates the symmetric large pair. Using the actual second trace replaces the plus by a minus, and the constant term of the square becomes $-4$.
* **Even $k$.** Now $\bar z=z^{-1}$, so the small difference changes sign. The actual two traces are both symmetric and the square has constant term $4$ for $m=6$. At $x=\sqrt2,k=20,N=6$, time two misses the radius $1/96$.
* **Only norm $+1$.** In $\mathbb Q(\sqrt3)$ the integers are $\mathbb Z[\sqrt3]$ (a half-integral numerator pair would need $a^2-3b^2\equiv0\bmod4$, forcing both even). Norm $-1$ is impossible modulo three. At $u=2+\sqrt3,k=21,m=N=6$ the true trace sum also misses at time two for $x=\sqrt3$. Every integral linear combination of unit-power traces is formally symmetric in the unit variable. For any nonzero real symmetric Laurent polynomial $h$, $[Z^0]h^{2s}$ is the sum of squares of the coefficients of $h^s$, hence positive. This limits formal cancellation to the odd times. The symmetry hypothesis in [E0 Theorem 4(4)](../../../reviews/phase98/E0-blind.md) matters. Integrality at a **single** unit value cannot force a polynomial identity, as $2+Z^2-4Z+1$ at $2+\sqrt3$ shows. A fixed polynomial integral at infinitely many distinct powers does satisfy it, by clearing denominators in $h(Z)-h(Z^{-1})$.

## E3. Counting and steering

Take $m=2\lceil N/2\rceil$, $w=1/(32N)$, and choose odd $k$ **after** fixing $q$ so that $|x-\bar x|(4Aq)^N/z<w$. Exactly $\lceil N/4\rceil$ indices in the sample are multiples of four, including zero. With $q=1$ we have at least $H_0=N-\lceil N/4\rceil=\lfloor3N/4\rfloor$ hits in radius $w$. The interval argument yields

~~~math
D_N>\frac{H_0}{N}-\frac1{16N}\ge\frac34-\frac{13}{16N}.
~~~

For $N\ge5$ take $\alpha=-12A^4x$. It is a fixed real quadratic irrational, indeed an algebraic integer since $Ax$ is integral. Apply Package D's Lemma D1 with degree four and $c=32$ to find $0<\{\alpha q^4\}<w$. This is exactly the term $(Aq)^4 c_0 x$ modulo one at time four. The triangle inequality on the circle gives distance less than $2w$ there, regardless of the error sign. The other $H_0$ samples still have distance less than $w$. Charging the full length $4w$ gives

~~~math
D_N>\frac{H}{N}-\frac1{8N}\ge\frac34+\frac1{8N},
\qquad H=N-\lceil N/4\rceil+1.
~~~

Here is the rounding check, with $N=4a+r$. The last column gives the margin of the displayed **middle expression** above $3/4$, in units of $1/(8N)$.

| r | First N | H | 4H − 3N | Margin units |
|---:|---:|---:|---:|---:|
| 0 | 8 | 3a + 1 | 4 | 7 |
| 1 | 5 | 3a + 1 | 1 | 1 |
| 2 | 6 | 3a + 2 | 2 | 3 |
| 3 | 7 | 3a + 3 | 3 | 5 |

In particular $H=(3N+1)/4$ at residue one. At $N=5$ the four forced indices are $1,2,3,4$. Strictness at this tight residue uses the open guard and finite shrinking argument above. No positive constant improvement independent of $N$ follows.

### Sizes and deterministic cost

For fixed $x,A,u$ choose integers $B>\max(1,|x-\bar x|)$ and $L$ with $u^L>2$. Round $L\ell(32NB(4Aq)^N)$ upward to an odd $k$. This guarantees $z>4^N$ as well as the error bound. The traces satisfy $T_0=2,T_1=\mathrm{Tr}(u),T_{j+2}=T_1T_{j+1}+T_j$ by the unit equation. Since $z^m<f(z)<4z^m$, the output has $km\log_2 u+\log_2(Aq)+O(1)$ bits. For $q=1$, $k=O_x(N)$ and linear recurrence iteration through $km$ takes $O_x(N^4)$ bit operations by fixed-integer multiplication and addition.

For clarity, D1 uses an integer $C$ with $\|h\alpha\|>1/(C|h|)$ for nonzero integers $h$, obtained by factoring the minimal polynomial at the nearest rational with denominator $|h|$. Its tent has mean $r=w/2$, cutoff $K=8/r^2$, and $v_4=r/4$. The recursion $H_j=4/v_j^2$, $v_{j-1}=v_j^2/8$ for $j=4,3,2$ gives integer shifts and an upper scan limit

~~~math
M=24 C K H_4H_3H_2/v_1=3\cdot2^{245} C N^{24}.
~~~

Indeed the three positive shifts leave nonzero linear multiplier $24h a_4a_3a_2$. D1 bounds the normalized linear sum by $v_1$ and each higher squared sum by $2/H_j+4v_{j-1}=v_j^2$. The tent's low nonconstant modes cost at most $r/4$ in total and its tail less than $r/4$, leaving positive average. All these bounds are for fixed degree. Each comparison uses $O_x(\log N)$-bit quadratic data and exact signed square-root floors, costing $O_x(\log^2 N)$ by schoolbook arithmetic. Thus $k=O_x(N\log N)$, the trace loop costs $O_x(N^4\log^2 N)$ and the total cost is $O_x(N^{24}\log^2 N)$, with one emitted base and no digit oracle. The worst-case scan is impractically large.

### The cut at zero

The [E0 period-eight calculation](../../../reviews/phase98/E0-blind.md) also works at our minimal $m$. A term with unbalanced large steps has absolute exponent at least $m-(i-1)$, at least two for odd $i$ and at least three for even $i$ since then $i\le m-2$. Thus no such term affects the first relevant coefficient. For odd $i=2s+1$ the coefficient at $-1$ is

~~~math
-\binom{2s+1}{s}[v^s] (1-v^2)^s(1+v)
=-(-1)^{\lfloor s/2\rfloor}\binom{2s+1}{s}\binom{s}{\lfloor s/2\rfloor}.
~~~

At $i=4j+2$ the coefficient at $-1$ vanishes and that at $-2$ is

~~~math
\binom{4j+2}{2j}[v^{2j}] (1-v^2)^{2j}(1+v)^2
=\frac{(-1)^j}{j+1}\binom{4j+2}{2j}\binom{2j}{j}.
~~~

Indeed for exponent $-e$ with $i=2a+e$, choosing $h$ of each large step leaves $a-h$ positive small steps and $a+e-h$ negative ones. The resulting sum is $(-1)^e\binom{i}{a}[v^a] (1-v)^a(1+v)^{a+e}$. The first nonzero coefficient dominates the remaining tail since $4^i/z<1$. For $x>\bar x$ the forced points are near $0^+$ at residues $2,5,7$ and near $1^-$ at $1,3,6$ modulo eight. Changing the sign of $x-\bar x$ swaps the sides.

Each side therefore gets $3N/8+O(1)$ **designated** points. The remaining multiples of four can contribute to star discrepancy. The split alone supplies no general upper bound below $1/2$. E0's eight C3 examples do have $D_N^\star<1/2$ by direct measurement. In contrast, for $N=2,x=\varphi,q=1$, both points exceed $1/2$ and the empty initial interval up to $\{\varphi\}$ gives $D_2^\star\ge\{\varphi\}>1/2$. Nor can one infer the star threshold from steering. At $N=8,x=\sqrt2,q=46$ the verifier encloses $D_N$ above $0.873$ and $D_N^\star$ below $0.499$.

### One binary permutation and persistence

Use the singleton steered list for each $N\ge5$, empty earlier. Number requests $j'=N-4$ and reserve slot $s=2j'2^{\lceil\sqrt N\rceil}$. In [GF-697 §4](../../phase96/BinarySearch/README.md#4-a-single-permutation-for-arbitrary-polynomial-lists) an original target $t=b-1$ is promoted at its first request only if $s<2t$. Remaining slots and remaining targets are matched by increasing rank. Every target appears by $2t$, hence repeated or unpromoted requests also appear by their deadlines. For binary trial $j$ only slots through $4j$ are required, for inverse input $b$ only through $2(b-1)$. Through cutoff $V$ recompute the lists only through $\ell(V)^2$, deduplicate, and select free ranks by binary search. This yields a stateless bijection from positive trial numbers to integer bases with both directions polynomial in their input bit lengths, inverse at most $2(b-1)$ and ordinary output at most $2j$. Promoted outputs have $O_x(\ell(4j)^4\log(2\ell(4j)))$ bits.

Let $J$ denote the first failing trial, with failure strict. At tolerance $3/4$ the instantaneous extreme failure also witnesses persistent extreme failure (some length at least $N$ at that very base, here $N$ itself). Therefore

~~~math
1\le J_{\mathrm{PE}}\le J_{\mathrm{E}}\le 2(N-4)2^{\lceil\sqrt N\rceil},\qquad
\lim_{N\to\infty}\frac{\log J_{\mathrm{PE}}}{N}
=\lim_{N\to\infty}\frac{\log J_{\mathrm{E}}}{N}=0.
~~~

The unsteered list suffices eventually for each fixed tolerance below $3/4$. One can interleave the D and E generators or any fixed finite set of eligible sources, replacing $N-4$ by the cumulative request count $O(N)$.

## E4. Can additional frequencies improve the density?

**Paper proof for the specified families. Open in general.** The distinction is between an extra observation, a positive proportion of further observations, and a vanishing pattern for formal constant terms. E3 supplies the first. Here is a criterion for the third to imply the second, and a test of how far it goes.

### A substitution criterion and a ceiling for paired sums

Let $P_N$ be an integer Laurent polynomial in a fixed number $d$ of variables, with coordinate degrees at most $D\ge1$, coefficient sum in absolute value $H$, and prescribed parities $\epsilon_j\in\{0,1\}$. Require invariance under simultaneous substitutions $X_j\mapsto(-1)^{\epsilon_j}X_j^{-1}$. Take positive scales $L_1,\ldots,L_d$ of those parities, starting at one or two, and each next scale the least allowed integer above $2ND$ times its predecessor. Substitute $X_j=Z^{L_j}$. A nonzero exponent vector of coordinate size at most $ND$ cannot give exponent zero, since its last nonzero coordinate outweighs the geometric sum of all earlier terms. This also separates distinct original monomials for $N\ge2$. The resulting Laurent polynomial has degree at most $D\sum L_j=O_d(D(ND)^{d-1})$ and satisfies E1's involution.

Assume it is nonconstant and flip its overall sign if necessary to make the leading coefficient positive. Choosing $z>2H$ makes the leading term dominate, and choosing also $z>32NB(AH)^N$ gives E1's error guard with $H$ replacing four. For polynomial $D$, polynomial $\log(2H)$ and polynomial-time coefficient generation, both the output and the evaluation cost are polynomial. Indeed $k=O_x(N\log(2AH)+\log N)$, the output has $O_x(kD\sum L_j+\log(2AH))$ bits, and a trace loop through $kD\sum L_j$ with polynomially many coefficient multiplications suffices. Each vanishing multivariate constant term through $i<N$ forces one hit. Additional accidental hits are possible. More than $(3/4+\delta)N$ such zeros for all large $N$ would suffice for a fixed positive improvement (say $\delta/2$). The argument gives no such polynomial bound for arbitrarily growing $d$.

Regard multivariate constant term as expectation under independent uniform circle coordinates. In a decoupled sum of real $2a_j\cos\theta_j$ and imaginary $2\mathrm i b_j\sin\phi_j$ modes, vanishing second moment forces $\sum a_j^2=\sum b_j^2$. A real mode has second and fourth moments $2a_j^2,6a_j^4$. Expanding by independence and cancelling the squared variance terms gives

~~~math
\mathbb E Z^4=-6\left(\sum a_j^4+\sum b_j^4\right)<0
~~~

for a nontrivial sum with $\mathbb E Z^2=0$. E0's Kac–Bernstein obstruction to eightfold rotational symmetry also has an elementary bounded-support proof. Independent bounded real and imaginary parts have a rectangular convex hull of their joint support. No nontrivial such rectangle, even degenerate, is invariant under rotation by $\pi/4$. The fourth moment by itself would rule out the full eightfold pattern, but would say little about the density of other zeros.

For a stronger density test let $X_j=U_j-U_j^{-1}+V_j+V_j^{-1}$ on disjoint variable pairs of parity one and zero respectively. Allow real integer Laurent weights $W_j$ on additional circle variables, invariant under their assigned involution and real-valued on the torus. They may share variables with one another, disjoint from all pairs. Examples include symmetric sums on extra even scales. For $P=\sum_j W_j X_j$, condition on the weights. Put $B_h=\binom{4h}{2h}\binom{2h}{h}$. By E2 in independent variables the moments of each $X_j$ vanish off multiples of four and equal $(-1)^h B_h$ at $4h$. The multinomial theorem gives

~~~math
(-1)^r\mathbb E(P^{4r}\mid W)
=(4r)!\sum_{h_1+\cdots+h_p=r}
\prod_{j=1}^p \frac{B_{h_j}W_j^{4h_j}}{(4h_j)!}.
~~~

Every summand is nonnegative and the sum is positive wherever any weight is nonzero. A nonzero Laurent weight is nonzero on an open set of positive measure. Other powers vanish, by the same expansion. Thus **exactly** $\lfloor3N/4\rfloor$ powers vanish for this entire nontrivial paired family, even with shared real weights. This conclusion uses pairwise matching of the amplitudes. E0's general fourth-moment calculation alone does not give this conclusion for arbitrary unmatched amplitudes.

### A coupled test that kills the fourth moment

Use fourteen independent pairs and form

~~~math
P=X_1 X_2+X_3+\cdots+X_{14}.
~~~

This respects the involution. Here $d=28,D=1,H=64$ and all coefficients have absolute value one. The prescription above gives degree $O(N^{27})$, $O_x(N^{28})$ bits and $O_x(N^{56})$ bit operations by linear iteration. The product has fourth moment $144$ and the twelve separate terms contribute $-144$. Off multiples of four the moments still vanish. To compute the others start with $p_r=B_r^2$ and apply the following update twelve times, each time using the old sequence on the right.

~~~math
p'_r=\sum_{h=0}^r\binom{4r}{4h}(-1)^h B_h p_{r-h}.
~~~

This gives $p_1=0$, $p_2=-604800$, $p_3=22046048640$. In particular the putative vanishing of every $i\equiv4\bmod8$ fails at twelve. The guaranteed count for $N\ge5$ is at least $\lfloor3N/4\rfloor+1$, now without steering but at far larger cost. Through degree 32 there are no further zeros at multiples of four. That finite check supplies no upper bound on later zero density. This test produced only an isolated improvement.

Compare [E0 Theorem 3](../../../reviews/phase98/E0-blind.md). Its rational cumulant simplex cancels all $N-1$ positive moments with a positive leading signed error. In that construction clearing barycentric denominators requires at least one copy at each of $N$ vertices. With $K\ge N$ total copies and odd scales growing by factors greater than $N$, the last scale exceeds $N^{K-1}\ge N^{N-1}$. Taking the unit power large enough for leading-term dominance already costs $\Omega_x(N^{N-1})$ output bits. This lower bound applies specifically to that implementation. It does not fit the polynomial-list compiler.

### Actual residuals and a cubic control

For a nonzero central multiplier $l=(Aq)^ic_0$ the quadratic lower bound from D1 applied to $x$ gives

~~~math
\|b^ix\|\ge\|lx\|-|\delta_i|>1/(C_x|l|)-|\delta_i|.
~~~

At fixed $i=4,q=1$ the limiting distance is positive. For $\sqrt2$ it is $17-12\sqrt2>1/40$ by squaring, hence the time-four miss in the unsteered $N=6$ control once the error is below $1/192$. For growing $i$ the lower bound can be much smaller than $1/N$. E0's $i=16$ term $900900\sqrt2$ contributes a terminal hit at $N=24,32$ despite nonvanishing. D1 deliberately exploits this distinction with a growing multiplier. The same issue applies to the formal symmetric obstruction for $\sqrt3$.

For a higher-degree check let $\theta$ be the real root of $T^3-T-1$. The two turning values are negative, and $1<\theta<2$. The other roots $\lambda,\bar\lambda$ have modulus $\theta^{-1/2}$ by the product formula, so $\theta$ is a Pisot unit. Write $S_k=\theta^k+\lambda^k+\bar\lambda^k$ and take $b=S_k$, $x=\theta$. The recurrence $S_{j+3}=S_{j+1}+S_j$ starts at $3,0,2$. Then

~~~math
b\theta-S_{k+1}=(\theta-\lambda)\lambda^k+
(\theta-\bar\lambda)\bar\lambda^k .
~~~

At time two, subtracting $S_{2k+1}$ from $b^2\theta$ leaves the cross term $2\theta^{k+1}(\lambda^k+\bar\lambda^k)$ plus terms of size $O(\theta^{-k})$. The available upper bound for this cross term grows like $\theta^{k/2}$, which gives no lower bound modulo one. Instead, integer bisection at $k=60$ gives $b=21252274$ and

~~~math
85<10^6\{b\theta\}<86,\qquad
781304<10^6\{b^2\theta\}<781305 .
~~~

Thus time one passes radius $1/256$ while the actual distance at time two exceeds $1/5$. This single example rejects automatic propagation. It gives no impossibility theorem for cubic bases. No polynomial-bit construction of density $7/8$, density tending to one, or even a fixed gain above $3/4$ emerged from these tests.

## D and E side by side

All generator rows allow $b=b_N$. Write $s$ for the side determined by $x-\bar x$ (positive means initial), $O$ for the odd times, and $R$ for times not divisible by four. The sample always starts at zero. S and E denote star and extreme respectively. S failure implies E failure. The penultimate column counts candidate multipliers or constructions per horizon, then emitted bases. Bit costs use schoolbook arithmetic with fixed source data. The table records **Paper proof** results, with **Finite certificate** checks indicated separately below.

| Method | Source and unit norm | Side and time set | Tolerance and convention | Horizon | Base bits | Bit operations | Tried → emitted | Evidence |
|---|---|---|---|---|---|---|---|---|
| [GF-708 §2.2](../../phase97/NativeSearch/README.md) | Real quadratic, +1 | s, O | S and E > any fixed ε < 1/2 | Eventually for each ε | $N\log_2(2A)+O_x(\log N)$ | $O_x(N^2)$ | 1 → 1 | Paper proof |
| [GF-708 §2.3](../../phase97/NativeSearch/README.md) | Quadratic integer, +1 | s, O through $N-r_0$ | True S and E > 7/16, surrogate E > 3/8 | $N>16r_0$ with trace available | ≤ N+1, base ≤ $2^N$ | $O_x(N^2)$ | 1 → 1 | Paper proof and finite bridge |
| [D0](../../../reviews/phase98/D0-blind.md) | Real quadratic, +1 | s, O and 2 | S and E > 1/2, width $1/(4N)$ | N ≥ 3 | $O_x(N\log N)$ | $O_x(N^2\log^2 N)$ | 1 → 1 | Paper proof |
| [D1 and D2](../HalfThreshold/README.md) | Real quadratic, +1 | s, O and 2 | S and E > 1/2, width $1/(8N)$ | N ≥ 3 | $O_x(N\log N)$ | $O_x(N^6\log^2 N)$ | ≤ $2^{47} C N^6$ → 1 | Paper proof |
| E1–E3, q = 1 | Real quadratic, −1 | Circular, R | E > any fixed ε < 3/4 eventually | Bound from N ≥ 2 | $O_x(N^2)$ | $O_x(N^4)$ | 1 → 1 | Paper proof |
| E1–E3, d = 4 | Real quadratic, −1 | Circular, R and 4 | E > $3/4+1/(8N)$ | N ≥ 5 | $O_x(N^2\log N)$ | $O_x(N^{24}\log^2 N)$ | ≤ $3\cdot2^{245} C N^{24}$ → 1 | Paper proof |
| [E0 simplex](../../../reviews/phase98/E0-blind.md) | √2 and φ, −1 | Initial, all positive times | S and E ≥ $1-1/N-\eta$ | N ≥ 2, $0<\eta<1/2$ | $\Omega(N^{N-1})$ | At least printing cost | Existence, one witness per source | Paper proof |
| [Shared fibre](../../phase88/Radices/SharedFibre.md) | Gaussian-rational exponential and affine images, no unit | Full orbit | Lower bound on 1 − E | Large N, $2\le b\le N/G(N)$ | Fixed or $O(\log N)$ | No generator | All eligible bases | Paper proof |

Here $r_0$ is the fixed truncation in GF-708 and $C$ depends on the steered irrational in each row. D0's recurrence multiplies by fixed coefficients, so the quadratic cost in output length suffices. The capped row concerns a particular generator. General surrogate acceptance above $3/8$ certifies true E above $5/16$ by the $1/16$ perturbation bound. It does not certify true E above $1/2$.

## Fixed-base bridge

[Phase 88](../../phase88/Radices/SharedFibre.md) assumes $x\ne0$ real and $\exp(\gamma x)$ Gaussian rational for a nonzero Gaussian integer $\gamma$. It treats rational-affine $z=ax+c$ with $a\ne0$, including the identity map. Put $G(N)=(\log N)^{3/2}/\log\log N$. For all sufficiently large $N$ it proves at least a constant times $G(N)$ adjacent fractional digit changes in **every** radix. For $2\le b\le N/G(N)$ it also proves

~~~math
N(1-D_N(z;b))\gg_{x,\gamma,a,c}(\log N/\log b)G(N).
~~~

For a fixed radix this is a lower bound on the gap from one. It does not imply positive digit density or discrepancy tending to zero. D and E use different arithmetic hypotheses, produce lower bounds on discrepancy, and their chosen bases eventually exceed the displayed range.

**What transfers to a fixed radix?** Fix $B\ge2$ and let $p=\lfloor B^L x\rfloor$. Since $0\le x-p/B^L<B^{-L}$, every mixed hit at radius $r$ necessarily satisfies

~~~math
\left\|b_N^i p/B^L\right\|<r+b_N^{N-1}B^{-L}.
~~~

Choosing $L=\lceil\log_B(32N b_N^{N-1})\rceil$ gives a verifiable constraint on a long radix-$B$ prefix, losing at most $1/(32N)$. It tests modular products by $b_N^i$. To read them as visits of the radix-$B$ orbit one would need a relation such as $b_N^i=B^{j_i}$, or a proven small bound on $\|(b_N^i-B^{j_i})x\|$ with enough distinct indices $j_i$ in the desired range. Equality of the two samples for irrational $x$ forces equality of the multipliers. Even if $b_N=B^{h_N}$, one would sample only every $h_N$-th time through $(N-1)h_N$, giving density of order $1/h_N$ when $h_N$ grows. No such dense correspondence follows here.

**Which direction does the range bound go?** At a fixed tolerance let $F(N)$ be the least numerical failing base and $J_\pi(N)$ the first failing rank in a fixed permutation. A witness gives $F(N)\le b_N$, $J_\pi(N)\le\pi^{-1}(b_N)$. Thus the initial passing ranges have lengths at most $b_N-2$ and $\pi^{-1}(b_N)-1$ respectively. To deduce convergence for every fixed base one would need, for every positive rational tolerance and every finite cutoff, eventual passage of **all** bases through that cutoff. This is exactly divergence of the lower passing ranges, by taking a maximum over finitely many onsets. The same equivalence holds for persistent tests. An upper bound growing with $N$ cannot supply this lower bound. Substituting a sequence of changing bases for one fixed base would exchange the quantifiers. No fixed-base benchmark status changes.

## Finite certificate

Run both commands from the repository root and compare raw stdout with [expected.txt](expected.txt). [verify.py](verify.py) uses only the Python standard library. Both runs must exit zero with empty stderr.

~~~sh
python3 -I -B notes/phase98/MixedTraces/verify.py
python3 -I -B -O notes/phase98/MixedTraces/verify.py
~~~

**Construction and coverage.** The program exponentiates in the quadratic quotient ring for base generation. It also expands the signed Laurent powers by sparse convolution. It never uses trace residuals to compute the samples.

* Sixteen circular examples use $\sqrt2,\varphi$ at $N=5,8,9,12,16,17,24,32$. Search the two edge cells for $-12q^4 x$ at width $1/(32N)$ and take $k=5+2(\ell(1024N)+N(2+\ell(Aq)))$. The recorded sign is the **central term's** side. A terminal hit suffices for the circular argument. Four more runs at $x=-\sqrt2/2,A=2,N=5,6,7,8$ enforce the initial cell of D1 with the full $-12A^4$ factor. All finite scans have a failure cutoff of 200000, independent of the asymptotic proof.
* The [eighteen D2 controls](../HalfThreshold/expected.txt) use $\sqrt2,\sqrt3,-\sqrt3/2$ at $N=5,8,9,16,25,32$. They use the first positive-index trace exceeding $1+128Nd(2Aq)^N$ for radicand $d$ and test the signed orbit, including terminal hits for the negative source.
* Both capped GF-708 examples take the largest admissible unit trace at $N=100$ and the floor approximation to $x$ at 9905 binary places. The surrogate floors in units of $10^{-8}$ are 49931112 and 49684819. Both true discrepancies are below one half.
* The eight E0 C3 examples use $m=N+2$ and the first odd trace above $8N\Delta 4^{N-1}$ with $\Delta=8,5$ respectively. The transcript marks every point, including the extra terminal hit at time 16 for $\sqrt2$. Another 32 unsteered runs test the minimal even frequency for $2\le N\le17$ on both sources.
* The final tests check the coupled moments through 32 and the cubic residuals. Deliberate failures cover the four E2 controls, the actual incorrect time-two predictions, an absent time four, insufficient precision, reversed side, untuned time four and counting time zero. Each must raise the expected error even under optimization.

**Independent floors.** Set $P=(N+1)\ell(b)+96$. Using integer square roots, bracket the signed source strictly between consecutive multiples of $2^{-P}$. Propagate both endpoints by multiplication by $b$, extracting the common integer part at every step. Reject any bracket crossing an integer internally. For the first three times and small floors also compare with a fresh signed radical floor. The transcript hashes the complete ordered list of quadratic orbit floors before the negative controls, each as a four-byte big-endian length followed by a signed big-endian value of $\lfloor\ell(|v|)/8\rfloor+1$ bytes (zero uses one byte).

Sort the lower and upper fractional endpoints separately. At rank $j=1,\ldots,N$ this brackets each order statistic $y_{(j)}$. The maximum of $j/N-y_{(j)}$ and the maximum of $y_{(j)}-(j-1)/N$ give the two one-sided deviations by the limits at jumps. Their sum gives E and their larger value gives S. Report bounds rounded outward in parts per million. All inequalities use integers before rounding. The transcript is a replay target, never an input to the verifier.
