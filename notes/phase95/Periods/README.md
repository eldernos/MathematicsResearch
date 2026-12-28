# What the regulator determines, and how much a base search costs

Phase 95 G · Informed self-review at `76e855a872779cce7d218b7ae7ef26040db4c1df`, tree `1e7e79a9929dcde472dc61fa970326c7f6023dc4` · [Exact checks](verify.py) · [Transcript](expected.txt)

**G1.** For the curve 37a1 the full real period times the height of a generator lies strictly between 0.3059997731 and 0.3059997746. No rational with denominator at most 8,000 lies in this interval. This **Finite certificate** uses the basis proof below. Irrationality remains **Open**. The period calculation in [GF-680](../../phase94/Periods/README.md) passes as a classical specialization. **Do not publish the periods work as a stand-alone research paper.**

**G2.** For √2 and ln 2 the [B1](../Order/README.md) searches, including boundary decisions, admit primitive recursive bounds. One permutation serves both in at most three trials per stage. Even the predetermined order 2, 3, 4, … admits an explicit upper bound for the first failure, with double logarithm at most $(\log 2+o(1))N$ at fixed tolerance. This **Paper proof** gives neither a positive lower rate for these constants nor a fixed-base digit law.

## G1. Periods, local corrections and the rank-one question

### Source boundary and dependency check

On 28 December 2026 I compared the [source record](../../phase94/Periods/Sources.md), [E review](../../../reviews/phase94/E-review.md), [GF-555](../../phase64/add2-curve-periods-astra.md), [registry](../../../docs/registry/GF.toml#L12663) and [external-input review](../../../reviews/phase94/ExternalInputs.md) at the base above. This is an offline reconstruction. The project cache had no primary texts. The primary locators, versions and third-party results below are those recorded in the repository. I could check their mathematical use and the register, but could neither reauthenticate the papers nor refresh live corrections or replay reports. No external Lean closure was run. Cross-model review is not independent human peer review.

* **External input 382.** [openai-math-2026](../../../docs/data/external-inputs.toml#L442) still has `unrefereed-claim`, provenance checked 22 December. The [11 December edition](../../phase94/Periods/Sources.md#december-11-editions) landed on the 12th at `0a7d702ba75db81ba09de7600adeefcd637588c1`. In [ApproximationAndSubspace](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/lean/OAI/NumberTheory/Transcendence/CurvePeriods/ApproximationAndSubspace.lean#L15), blob `39015677d52b776faaa865abecef822794b4f269`, use `OAI.NumberTheory.Transcendence.CurvePeriods`, lines 15–32 for the field, 60 for `irrationality_exponent`, 186 for `integer_subspace`. The last two are separate inputs. The solution imports `PolynomialApproximation`. Compare challenges `CurvePeriodApproximation` 15–39 and `CurvePeriodSubspace` 84–94. The recorded agreement of those files at the later pin leaves the imports unchecked. The [14 December report](https://math.mit.edu/~drew/leopoldt/) recorded both passes including standard axioms. The supplementary lean4lean pass was reported without a retained log. Euler–π, Schanuel and mixed-Tate statements do not check these targets.
* **External input 387.** The [register](../../../docs/data/external-inputs.toml#L596) now has a separate `openai-strong-bsd-2026` entry, checked 28 December, still `unrefereed-claim`. At `0364b3e06d1c3b91010358658966a9ae79491f15` use [strong BSD over the rationals, Theorem 1.1, p. 1](https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/preprints/The-strong-Birch-and-Swinnerton-Dyer-conjecture-for-elliptic-curves-over-Q-December-25-2026/build/main.tex) of 25 December. The [source record](../../phase94/Periods/Sources.md#december-25) pins the PDF and the formal definitions. `StrongBSD.lean` 11–146 and 153–174 define and pose the challenge with a placeholder. The [solution](https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/lean/OAI/NumberTheory/EllipticCurve/BSD/MinimalEquation.lean#L72) is `OAI.NumberTheory.EllipticCurve.BSD.strong_bsd`, blob `49828b1e9871925bbe6e785fe4a1fbf4de720889`. It transports the minimal equation, lattice, pairing and local data through `bsd` and `bsd_two` and specifies entire continuation from real part above 3/2. The paper uses rank and finiteness, twists, interpolation and Synthetic III relative volumes. The separate Formal Conjectures wrapper assumes finite generation. The [27 December 17:27 UTC snapshot](https://math.mit.edu/~drew/full-bsd/) had 70/88 checks passed, six passes for StrongBSD with comparator and Lean paranoid running. A memory stop settles nothing. Completion since that snapshot is unverified here.
* **Correction boundary.** At `25d68c071b4859f800ddbe07a3d51f37830104d2`, Family 386's two Theorems 1.1 on rank and Sha finiteness supply no leading coefficient. The [25 December correction](../../phase94/Periods/Sources.md#december-19) to the 19 December finiteness proof, Proposition 18.3 p. 479, restricts moderateness at $S$ to the station list, bounds generator count by a fixed power of $e_{18}$ and controls input arity at High. The statement survived. Neither the earlier 48 reported checks nor the unchanged rank conclusion in the revised wrapper verifies 387.

### Reconstructing the classical calculation

**Paper proof.** Fix a global minimal integral equation over the rationals with origin $O$. Use the Néron differential $\omega=dx/(2y+a_1x+a_3)$, so on the uniformizing torus $\omega=dz$. Write $w$ for its least positive real period, $\tau$ for a complementary period with positive imaginary part and $c$ for the number of real circles. The identity circle has length $w$, and translation preserves length. Thus $\Omega=cw$ with $c=2$ for positive discriminant and $c=1$ for negative discriminant. Equivalently integrate over all real sheets in $x$. Each simple branch contributes an integrable inverse square root, and infinity contributes no atom. Multiplying again by a real Tamagawa factor would double-count the second circle.

For reduced $x=A/B$, $B>0$, write $h_x=\log\max(|A|,B)$ and set $h_x(O)=0$. The conventions in [Bruin, pp. 386, 389–390](https://doi.org/10.4064/aa160-4-5) and [Silverman, pp. 788–789, (2)–(3) and §1](https://cr.yp.to/bib/1997/silverman.pdf#page=2) translate as follows, with the local sum for $P\ne O$.

~~~math
H(P)=\lim_{n\to\infty}4^{-n}h_x(2^nP)
=2\hat h_{\rm Sil}(P)=2\sum_v\lambda_v(P).
~~~

~~~math
B(P,Q)=\frac{H(P+Q)-H(P)-H(Q)}2,\qquad B(P,P)=H(P).
~~~

Use the determinant of $B$ on an integral basis modulo torsion, with empty determinant one. Half-polarizing Silverman's height instead divides this regulator by $2^r$ in rank $r$. Bruin's extrema estimate (2.1) does not evaluate a local height at a point.

For nontorsion $P$ take $Q=mP$, $m=2\prod_p c_p$, where $c_p$ is the index of the nonsingular subgroup at $p$. Then $Q,2Q$ are in those subgroups and the identity circle. On them the finite local heights equal $\max(0,-v_p(x)/2)\log p$ up to constants independent of the point. Indeed at infinity on the model the formal parameter $-x/y$ gives a double pole for $x$. Thus the reduced denominator is $d_P^2$ and the local differences sum to $\log(d_{2Q}/d_Q)$. Quadraticity gives

~~~math
3m^2 H(P)=2\left(\lambda_\infty(2Q)-\lambda_\infty(Q)
+\log\frac{d_{2Q}}{d_Q}\right).
~~~

The coefficient three comes from subtracting once. Subtracting four times destroys the height information. Torsion has height zero.

Put $X=x+(a_1^2+4a_2)/12=\wp(z)$ and $Y=2y+a_1x+a_3=\wp'(z)$. For $Y^2=f(X)$, Bézout $af+bf'=1$ gives $\omega=aY\,dX+2b\,dY$ even at $Y=0$. The translated loop $\Gamma=\tau/2+[0,w]$ has algebraic two-torsion endpoints and avoids all real-axis lifts modulo the lattice. It integrates $\omega$ to $w$ and $X\omega$ to $-\eta$, where $\eta=\zeta(z+w)-\zeta(z)$ is real. Bruin's sigma formula is $-\log|\sigma|$ plus half a real quadratic form and a constant. Its quadratic form takes value $w\eta$ at $w$. On $(0,w)$ the second derivative is $X+\eta/w$, and periodic evenness kills the first derivative at $w/2$. Integrate twice from there, choosing **separate** lifts $u_R\in(0,w)$ for $R=Q,2Q$. The archimedean increment is the outer-first word $(\omega,X\omega)$ plus $\eta(u_R-w/2)^2/(2w)$. Reversing direction is allowed. Doubling a lift without reducing may cross a pole.

Here is the check using ordinary integrals alone. Choose positive multiples $Q_i=m_iP_i$ in these subgroups with lifts $0<u_i<w/8$. Positive multiples of the first allowed multiple are dense on the identity circle by irrational rotation. Take $T=Q_1$, $t=u_1$ and $\gamma_j=[t,t+u_j]$. Define

~~~math
\alpha_i=-\frac{Y-Y(Q_i)}{2(X-X(Q_i))}\omega,\qquad
\ell_i=\Re\int_\Gamma\alpha_i.
~~~

~~~math
D_{ij}=\int_{\gamma_j}\alpha_i+
\log\frac{d_{T+Q_i+Q_j}d_T}{d_{T+Q_i}d_{T+Q_j}}.
~~~

The apparent pole at $Q_i$ cancels because $Y(Q_i)\ne0$. The remaining poles $O,-Q_i$ miss the loops and the real segments, including all points needed for the second difference since $t+u_i+u_j<3w/8$. In the horizontal derivative of $\lambda_\infty(z+u_i)-\lambda_\infty(z)$ the zeta addition law gives $\Re(\alpha_i/dz)-\zeta(u_i)$ and the quadratic term contributes $\eta u_i/w$, even off the axis. Integration round $\Gamma$ forces the total constant to equal $-\ell_i/w$. Real part is the average on the loop and its conjugate. Integrate on $\gamma_j$ and add the finite differences. The mixed difference of $H/2$ at $T$ is exactly $B(Q_i,Q_j)$. Consequently

~~~math
D_{ij}-\ell_i u_j/w=m_i m_j B(P_i,P_j).
~~~

Border $D$ above by the row $(u_j)$, on the left by the column $(\ell_i)$ and at the corner by $w$, obtaining $M$. Subtract $\ell_i/w$ times the top row from each lower row. Then

~~~math
\Omega\,\mathrm{Reg}=\frac{c\det M}{(\prod_i m_i)^2}.
~~~

This also works at rank zero with $M=(w)$. The two border vectors need not be proportional. Only the Schur complement must be symmetric. The square accounts for both pairing arguments.

Delete the poles and also the fiber $X=a$ for purely imaginary algebraic $a$ of modulus larger than all the finite deleted coordinates, branch values and path maxima. Lift $X=a+s$ for $1\le s\le p$ on either sheet. This avoids every deletion and branch, has algebraic endpoints and integrates $dX/(X-a)$ to $\log p$. All letters now live on one smooth affine curve over the algebraic numbers. Regular forms are finite sums of $f\,dg$. Affine parametrizations of the segments extend constantly outside $[0,1]$ with common piecewise smooth evaluations and algebraic endpoint evaluations. These meet the 382 definition of the field $F$ generated by iterated integrals. The product is polynomial of degree at most $r+1$ in length-one integrals. **The regulator requires division by $w$ in this argument.** The wording “both … as explicit bordered determinants” in the registry should be read with this qualification. Field closure suffices.

[Scholl §V, pp. 10–11](https://www.dpmms.cam.ac.uk/~ajs1005/preprints/remarks.pdf#page=10) discusses finite height corrections and a determinant under cycle hypotheses. [Kontsevich–Zagier §3.5, (15)–(19)](https://www.ihes.fr/~maxim/TEXTS/Periods.pdf#page=28) already give the BSD period assertion with extended lattices and finite corrections. See the [recorded comparison](../../phase94/Periods/Sources.md#classical-sources). The one-curve realization implements that idea for this precise field. No priority claim for the determinant or its division is justified.

### Two rank-one bases without a database rank assumption

**Paper proof with finite arithmetic.** Use $y^2+y=x^3+a x^2+c'x$ and $P=(0,0)$ in both cases. The [earlier numerical review](../../../reviews/phase94/E-review.md) suggested the multiples. Here we certify their use algebraically.

| Curve | $(a,c')$ | Discriminant | $c_4$ | Real circles | Counts at 2, 3 | $m$ |
|---|---|---:|---:|---:|---|---:|
| 37a1 | $(0,-1)$ | 37 | 48 | 2 | 5, 7 | 10 |
| 43a1 | $(1,0)$ | −43 | 16 | 1 | 5, 6 | 14 |

The minimality follows from the discriminants. Reduction at the unique bad prime is multiplicative of type $I_1$, hence $c_p=1$. Completing the square gives the monic cubic $g(x)=x^3+a x^2+c'x+1/4$ with square value $(y+1/2)^2$. Twice a root has Eisenstein polynomial

~~~math
f(T)=T^3+2aT^2+4c'T+2.
~~~

There is no rational two-torsion. Good reduction injects torsion of order prime to the residue characteristic. The counts rule out all odd torsion (use 2 first and 3 for the possible 5). Thus $P$ has infinite order.

**Descent.** For a root $\theta$ of $f$ put $K=\mathbb Q(\theta)$ and $e=\theta/2$. The map $R\mapsto x(R)-e$ modulo squares in $K$, sending $O$ to 1, embeds $E(\mathbb Q)/2E(\mathbb Q)$ into the norm-square classes. Here are details to avoid relying on tabulated descent. Evaluate the monic cubic minus the square of a secant or tangent line in completed coordinates at $e$. The three factors $x(R_i)-e$ multiply to the square of the line value, and vertical pairs give squares too. For the kernel take conjugate square roots $r_i$ of $x-e_i$ supplied by a square root in $K$, changing their common sign so that $r_1r_2r_3=-(y+1/2)$. With $s=\sum r_i$, $v=\sum_{i<j}r_ir_j$, the rational point in completed coordinates

~~~math
(x+v,\; -(y+1/2)-sv)
~~~

doubles to $R$. Indeed the line of slope $-s$ through $(x,-(y+1/2))$ cuts the cubic with abscissa polynomial $(X-x)(X-x-v)^2$ by expansion. This proves the kernel assertion, including tangencies.

The discriminants of $f$ are $148,-172$. The odd factors are squarefree and Eisenstein at 2 gives local maximality (the valuations of the three power-basis terms are distinct modulo 3 in uniformizer units). Hence the full ring is $\mathbb Z[\theta]$. At odd primes where $x$ is integral, any divisor of $x-e$ above $p$ has $\theta\equiv2x$ in the residue field, so there is at most one such prime ideal and it has degree one, even at ramification. Its valuation is even by the square norm. For negative valuation of $x$ use its even denominator valuation. At 2 there is only one prime of residue degree one, so the norm again suffices.

Minkowski's bound $(4/\pi)^{r_2}(2/9)\sqrt{|\Delta_K|}$ is below 3 and 4 respectively. The prime of norm 2 is generated by $\theta$. For 43a1 the only root modulo 3 is $-1$ and $f(-1)=3$, giving a generator $\theta+1$ for the only prime of norm 3. Both class groups are trivial. Our classes are therefore represented by units of positive norm modulo squares. By Dirichlet's unit theorem and the negative norm of $-1$, there are two such classes for the mixed cubic and four for the totally real cubic. In the latter case the ordered roots of $f$ lie in $(-3,-2),(0,1),(1,2)$. The signs of $x-e_i$ can only be $+++$ or $+--$. The norm-one unit $\theta-1$ has signs $--+$, so multiplication by it pairs each admissible class with an inadmissible one. At most two classes remain. Mordell–Weil and the point already exhibited now give rank exactly one for each curve.

**Index.** For rational abscissas the duplication quotient has numerator and denominator

~~~math
F=x^4-2c'x^2-2x-(a-(c')^2),\qquad G=4g(x).
~~~

After homogenizing to degree four on coprime inputs there is no cancellation. At a denominator prime the numerator is a unit. For integral $x$, $F=(3x^2+2ax+c')^2-(a+2x)G$. At 2, $G$ is a unit. At odd primes a common zero would be a multiple root of $G$, possible only at the bad prime. These roots are 5 modulo 37 and 28 modulo 43. In both cases $G$ has valuation one at the indicated representative and hence throughout its residue class, impossible for $(2y+1)^2$.

For $M=\max(1,|x|)$ the maximum of the two absolute values is between $M^4/2$ and $9M^4$. The upper bound follows by coefficient sums. For 37a1 use $F=x^4+2(x-1/2)^2+1/2$. For 43a1 use $G\ge1$ on $[-1,1]$, $G\ge4x^3$ on $[1,2]$ and $F\ge x^4/2$ on both remaining rays. Telescoping yields

~~~math
h_x-\frac{\log 2}3\le H\le h_x+\frac{\log 9}3.
~~~

If $P=kR$ with $|k|\ge2$, then $h_x(R)\le(\log9)/12+(\log2)/3<\log2$. Thus $x(R)$ is $0,1$ or $-1$. The first three multiples of $P$ exhaust those abscissas, and the two ordinates are negatives in the group. This contradicts infinite order. The index is one.

**Paths for these bases.** Write $Q=mP$ with the table's $m$. The points $Q,2Q,4Q$ all have $2y+1<0$ by exact addition. In the identity circle $\wp'$ is negative precisely on $(0,w/2)$ modulo $w$, by its pole expansion and unique real half-period zero there on the circle. Applying the sign test successively gives $0<u_Q<w/8$. For $T=Q$ the logarithm inside $D$ is $\log(d_{3Q}d_Q/d_{2Q}^2)$. The two denominator triples are

* 37a1 — $(4,16264,7911171596)$.
* 43a1 — $(197,37029252553,1076685351255906765843999)$.

Neither finite correction vanishes. The prefactors $c/m^2$ are $1/50$ and $1/196$. Dropping the component or the index square would change the comparison.

### A bounded exclusion for 37a1

**Finite certificate.** Here are the error bounds behind [the transcript](expected.txt). For $e$ the largest root of $4x^3-4x+1$, sign and monotonicity give $920912935117<2^{40}e<920912935118$. The identity circle traverses both real sheets over $[e,\infty)$. Substitute $x=e+1/t^2$ and invert $t$ above one. With $A=3e$, $B=3e^2-1$, the full period is

~~~math
4\int_0^1\left(\frac1{\sqrt{1+At^2+Bt^4}}
+\frac1{\sqrt{B+At^2+t^4}}\right)dt.
~~~

At either endpoint of the root enclosure $0<A<3$, $1<B<2$. Each radicand is at least one with first and second derivatives bounded by 14 and 30. Each inverse square root has second derivative bounded by $3\cdot14^2/4+30/2<170$. For each summand use 65,536 midpoints, error at most $170/(24\cdot65536^2)$ by Taylor integration. Both summands decrease in $e$. Integer square roots round each value down to multiples of $2^{-40}$, adding one such unit for the upper bound.

For the height, start at $(0,1)$ and iterate the homogeneous duplication pair divided each time by the maximum $M_i$ of its two outputs before normalization. Both coordinates stay nonnegative (the denominator comes from a square). Homogeneity and coprimality give $H(P)=\sum_{i\ge1}4^{-i}\log M_i$. The tail after 24 steps has modulus below $4^{-24}$ since $1/2\le M_i\le9$. At each step evaluate positive and negative monomials at opposite interval ends, divide outwards and intersect with $[0,1]$, rounding outwards to 192 binary places. To enclose logarithms, scale by powers of two to $1\le u\le2$. Round $z=(u-1)/(u+1)$ down to 52 binary places and sum $2\sum_{i=0}^{19}z^{2i+1}/(2i+1)$. The derivative of the full sum is at most $9/4$ and the omitted tail at most $2/(41\cdot3^{41}(1-1/9))$. Adding $4\cdot2^{-52}$ covers both errors. Apply the same rule to $\log2$ and respect the exponent sign.

Multiplying enclosures gives the interval at the top of this note. For its closed endpoints $l,h$ the verifier checks $\lceil ql\rceil>\lfloor qh\rfloor$ for **every** $1\le q\le8000$. In particular the nearby value $153/500$ is excluded. This test has no unbounded-denominator conclusion.

### What would decide rationality?

For an integral generator and $Q=mP$, rationality of $\Omega\,\mathrm{Reg}$ is equivalent to either of the following conditions.

~~~math
wD-\ell u\in\mathbb Q
\qquad\Longleftrightarrow\qquad
H(P)\in w^{-1}\mathbb Q_{>0}.
~~~

For example a sufficient **Conditional** independence input is transcendence of $D$ over $\overline{\mathbb Q}(w,\ell,u)$. Even exclusion of $D$ from that field suffices. One can also test a proposed period symmetry. If every algebraic-coefficient polynomial relation of $(w,\ell,u,D)$ persisted under a translation of the last coordinate by a common nonzero number fixing the first three, an algebraic value $a=wD-\ell u$ would give the same equation after translation. Subtraction gives a contradiction. This is a sufficient symmetry hypothesis, with no assertion that a numerical period tuple admits it. Changing paths alone does not prove preservation of numerical relations.

[Schneider (1937), §1 Satz I, p. 2](https://doi.org/10.1007/BF01571618) at the **nonpole** $w/2$ applies with algebraic invariants, algebraic $\wp(w/2)$ and coefficients $(1,0)$, giving transcendence of $w$ and $\Omega$. It does not handle the displayed bilinear combination of an incomplete third-kind integral, finite logs, a loop integral and an elliptic logarithm. Linear independence of separate periods would not exclude a quadratic relation. The reviewed 382 punctured-line and mixed-Tate claims and the $p$-adic unit regulator do not supply this hypothesis. Synthetic III compares relative volumes. No theorem covering this numerical height relation was identified in the reviewed sources.

**Elementary alternative.** In every rank, if $R=\mathrm{Reg}\ne0$, at least one of $R,\Omega R$ is transcendental. Otherwise their quotient $\Omega$ would be algebraic. The field constraints alone allow the formal choices $R=1,1/\Omega,\Omega$ with respectively the first, second or neither entry algebraic. These are logical controls, not examples of actual positive-rank regulators. At rank zero $R=1$ decides the product. At positive rank stop here. Requiring the determinant to avoid every rational is precisely the missing arithmetic assertion.

### Three different digit claims

1. **Unconditional, Lean-supported paper proof (GF-680).** For floor digits in any integer base $b\ge2$, matching two consecutive places of real $x,y$ forces the corresponding two digits of $x-y$ to be both zero or both $b-1$ by borrowing. If $e_k$ indicates disagreement, $H_N$ counts disagreements and $C_N$ counts adjacent changes, then for $N\ge2$ the [kernel-verified inequality](../../../NormalityChecker/Phase94FourierRange.lean#L2664) is $C_N(x-y)+e_1+e_N\le2H_N$. For $x-y=\log q$, fixed positive rational $q\ne1$, [CC-90](../../phase88/Radices/SharedFibre.md) gives $H_N\gg_q(\log N)^{3/2}/\log\log N$ uniformly in the base and translate. This uses no BSD or 382 claim.
2. **Conditional application (GF-679).** For the uncompleted function including bad Euler factors, 387 gives order $r$, finite Sha and $L^*=L^{(r)}(E,1)/r!=q_E\Omega R$, with $q_E=|\mathrm{Sha}|\prod_{p<\infty}c_p/|E(\mathbb Q)_{\rm tors}|^2$. Thus $L^*/R=q_E\Omega$ is transcendental. The log comparison for $L^*$ and $\Omega R$ needs $q_E\ne1$. At unity every place agrees. For the two examples $q_E=|\mathrm{Sha}|$ under this identity. No nonunit factor is assumed. Compare the [classical 11a1 case](../../phase94/Periods/README.md#a-check-independent-of-the-december-claims) with $q_E=1/5$.
3. **Additional External input (382).** For an irrational real in $F$, the exponent statement gives ordinary irrationality exponent two. The separate subspace statement covers nonzero integral vectors in dimension at least two with product of all row magnitudes over infinity and a fixed finite prime set at most the sup height to a negative fixed power. It requires independent rows at each place, archimedean coefficients in $F$ and finite ones algebraic over the rationals. The conclusion is a finite cover by proper rational subspaces. [GF-555 §§2, 4](../../phase64/add2-curve-periods-astra.md) uses finite identities, no primitivity and **splits lags before applying the theorem**. For unbounded lag use rows $U,V,x(U-V)-W$ on $(b^j,b^i,P)$ along $j-i\to\infty$, with $P$ the floor difference. For fixed lag $h$ use $U,(b^h-1)xU-V$ on $(b^i,P)$ since the triple already lies on a rational plane. Smooth denominators use $U,xU-V$ on $(q,p)$. This supplies sublinear repeated lengths relative to the later offset, superlinear word complexity and fixed-base discrepancy gap bounds, including $N(1-D_N)/(\log N)^2\to\infty$. Apply to $\Omega$, and to $L^*/R$ under the rational proportionality. To apply to $L^*$ itself through this route one still needs irrationality of the product. None gives normality.

**Publication verdict.** Retain the path audit, two basis checks and finite exclusion as supporting notes. The determinant has classical precedents, the alternative is field arithmetic and the Hamming rate comes from the existing change count. No stand-alone periods submission is warranted on this evidence.

## G2. A bounded implementation on unchanged constants

### Tests and orders

Use the [Index definitions](../Index/README.md#1-tests-and-rate). At trial $k$ use base $b_k\ge2$ and the $N$ samples $\{b_k^i x\}$, $0\le i<N$, with terminating expansions at endpoints. Discrepancy is the supremum of the absolute difference between empirical frequency and length over half-open intervals in $[0,1)$, restricted to initial intervals for star. Fix $0<\epsilon<1$. Instantaneous star and instantaneous extreme fail at length $N$ for discrepancy strictly above $\epsilon$. Persistent star and persistent extreme fail if the corresponding test fails at **some** length $M\ge N$ at that base. Equality passes. For each test $J$ is the least failing index, infinity if absent. Persistent extreme is earliest and instantaneous star latest, allowing ties. There are $J-1$ preceding passes. Keep $b_J$, the largest base tried through $J$, and the least numerical failing base $F$ separate.

Apply [B1](../Order/README.md#b1-searching-for-a-concentrated-orbit) to the named family $(\sqrt2,\log2)$, BC-01 and BC-09. At stages $j=2,3,\ldots$ take $d=2^j-1$. For each member in that order append the **least unused** base satisfying

~~~math
0<\{b^i x\}<1/j\qquad(1\le i\le d).
~~~

Then append the least unused integer at least two. Separate searches require no independence of the constants. The effective bounds below allow this least-hit rule, whereas the general B1 dovetail may return another hit. No base repeats and after $k$ fillers all of $2,\ldots,k+1$ have appeared. The inverse position of $b$ is at most $3(b-1)$.

For $N\le d+1$ the star excess on $[0,1/j)$ is at least $1-1/N-1/j$, allowing for the unrestricted zeroth point. With $j=\lceil\log_2 N\rceil$ this exceeds every fixed tolerance eventually. Thus $J\le3(j-1)$ for both members, all four tests and every sufficiently large length. The order ignores the tolerance. A single-target version uses one hit and one filler, with $J\le2j-3$. In either case $(\log J)/N\to0$. Neither the unreported rejected trials nor the size of the selected integers is charged by $J$.

### Two effective arithmetic inputs

Write $\|z\|$ for distance to the nearest integer. We use an all-denominator estimate with explicit integers $C,\nu$,

~~~math
\|qx\|\ge 2^{-C}q^{-\nu}\qquad(q\ge1).
~~~

The exponent on $|x-p/q|$ is $\nu+1$. Each source also has a primitive recursive rational enclosure of width at most $2^{-p}$ at precision $p\ge1$.

* **√2, $(C,\nu)=(2,1)$.** For the nearest integer $a$ to $q\sqrt2$, $|2q^2-a^2|\ge1$ by parity descent and $q\sqrt2+a<4q$. Division proves the estimate. This elementary quadratic measure matches exponent two by Dirichlet approximation. Compare [GF-677 §2.3](../../phase94/Structure/README.md#23-operational-hypothesis-classification-of-classical-constants-vs-proved-constructions). With $S=2^p$, $k=\lfloor\sqrt{2S^2}\rfloor$, the strict bracket is $k/S<\sqrt2<(k+1)/S$, computable by integer squaring and bisection. For instance $1414213/10^6<\sqrt2<1414214/10^6$.
* **ln 2, $(C,\nu)=(45,21)$.** Sum $a_p=\sum_{k=1}^p1/(k2^k)$ and add $1/((p+1)2^p)$ for the upper endpoint by geometric summation. Compare [GF-555 on Taylor heads](../../phase64/add2-curve-periods-astra.md#2-paper-proof-using-external-input--all-lags). [Marcovecchio, Theorem 1.1](https://doi.org/10.4064/aa139-2-5) gives the much better asymptotic upper bound 3.57455391 on the ordinary exponent as [recorded here](../../../docs/registry/CC.toml#L1273). We use no implicit threshold from that citation. The following proof adapts the [Alladi–Robinson integral method](https://doi.org/10.1515/crll.1980.318.137) and [repository kernel](../../../NormalityChecker/LogTwoLinearForms.lean#L15) to **every** denominator, independently of any unpublished claim.

Put $L_n=\mathrm{lcm}(1,\ldots,n)$. Then $L_n\le4^n$. Indeed $L_n/L_{\lceil n/2\rceil}$ divides the middle binomial coefficient, since for each prime the new power in the upper half contributes one in the factorial valuation difference and no prime has two new powers. For even $n=2k$ bound the coefficient by $4^k$, and for odd $n=2k+1$ use two equal maxima to obtain the same bound. Induct from one.

~~~math
I_n=\int_1^2 (3-t-2/t)^n\,\frac{dt}{t}
=A_n\log 2+B_n/L_n.
~~~

The constant Laurent coefficient $A_n$ is a positive integer at most $6^n$ by expansion (equal positive and negative powers give positive sign). The other terms give integral $B_n$, since the coefficient of $t^{-k}$ is divisible by $2^k$. The kernel is $(t-1)(2-t)/t$, at most $3-2\sqrt2<3/16$ and at least $1/18$ on $[4/3,5/3]$. Thus $18^{-n}/6\le I_n<(3/16)^n$ for $n\ge1$.

Take $n=3(\lfloor\log_2 q\rfloor+2)$. Then $0<qL_n I_n\le q(3/4)^n<1/2$. Its distance to the nearest integer equals itself and is at most $L_n A_n\|q\log2\|$. Consequently

~~~math
\|q\log2\|\ge\frac{1}{6\cdot108^n}>2^{-45}q^{-21},
~~~

using $108<2^7$ and $n\le3\log_2 q+6$. In particular both inputs are irrational.

### Explicit polynomial Weyl bound

**Paper proof.** Here $d\ge1$ may be arbitrary, $j\ge2$, and up to $3j$ bases may be unavailable. Let $L(n)=\lceil\log_2 n\rceil$ for positive integers, evaluated by the bit length of $n-1$. Define integer exponents

~~~math
V=(4j)^d,\quad k=L(8d\cdot4jV),\quad t_0=2+L(V),
~~~

~~~math
t_{r+1}=2+2t_r\quad(0\le r<d-1),\qquad t=t_{d-1}.
~~~

Use $h=t$ if $d\ge2$, and $h=0$ otherwise. Set

~~~math
Q=k+(d-1)(h+L(d)),
~~~

~~~math
s=\max\{3+h+t,\ t+C+\nu Q,\ L(2(3j+1)V)\}.
~~~

**Claim.** Among the $B=2^s$ consecutive integers starting at 2 there is a fresh hit, even with each coordinate strictly between $1/(4j)$ and $3/(4j)$. The same count works on any translated block of $B$ bases.

To prove this, center a periodic triangular tent of height one and radius $a=1/(4j)$ at $2a$. Its mean is $a$. Before translation it is the convolution of the indicator of $[-a/2,a/2]$ with itself divided by $a$, so its Fourier coefficients are nonnegative, summing to one by absolute convergence and evaluation at zero. At nonzero integer $n$ each is at most $1/(a n^2)$. Translation preserves absolute values. The product tent on $d$ coordinates has mean $1/V$, absolute coefficient sum one and absolute tail beyond maximum frequency $2^k$ at most $2d/(a2^k)\le1/(4V)$.

Consider any retained nonzero frequency row $m$. Its phase on the bases is $P(b)=x\sum_{i=1}^d m_i b^i$. Bound the modulus of the average of $\exp(2\pi\mathrm i P(b))$ by $2^{-t_0}$. At depth $r$ let $T=2^{t_r}$ and, if the current degree exceeds one, take $H=4T^2=2^{t_{r+1}}$ shifts $1,\ldots,H$. Replacing the average by its mean over these shifts costs at most $2H/B\le1/(4T)$ by end effects. Cauchy–Schwarz in $b$ bounds the squared shifted modulus by $1/H$ from the diagonal plus the maximum off-diagonal difference average in modulus. That average has degree one lower and target $1/(4T^2)$. Thus the original modulus is bounded by $(1/4+1/\sqrt2)/T<1/T$.

At the linear leaf the slope is $q x$ with $1\le|q|\le2^Q$. Indeed each difference multiplies the leading integer by the current degree and a nonzero shift difference of absolute value at most $2^h$, at most $d-1$ times. The geometric sum bound is

~~~math
\frac1{2B\|qx\|}\le 2^{C+\nu Q-s-1}\le 2^{-t}.
~~~

This proves the induction also for rows starting below degree $d$. Thus the mean product tent on the block is at least $1/V-1/(4V)-1/(4V)=1/(2V)$. Since values are at most one, at least $B/(2V)\ge3j+1$ bases have positive value. This handles all exclusions, even if previous output bases were huge.

### Precision, work and observed costs

For candidates through $b\le2^l$ use

~~~math
p=C+1+(\nu+1)(L(j)+dl).
~~~

At positive time $i\le d$ the scaled enclosure for $jb^i x$ has width at most $jb^i2^{-p}$, strictly less than its guaranteed distance $2^{-C}(jb^i)^{-\nu}$ to an integer. The endpoints therefore lie strictly in one unit cell. Its floor is divisible by $j$ exactly for a hit in this coordinate. Irrationality excludes the zero boundary. The factor $\nu$ in $s$ controls cancellation, and the extra one in $\nu+1$ pays for scaling.

With $l=s+1$ these are explicit **worst-case upper bounds**, including $2^s+1$ as the largest candidate, at most $2^s d$ coordinate tests per search, and at most $s+2$ bits per candidate. Exact arithmetic on one enclosure suffices. Bisection for √2 uses at most $p+1$ squarings of $O(p)$-bit integers. For ln 2 take common denominator $2^p(p+1)!$ for both endpoints, using $O(p)$ integer operations including exact divisions. There are at most $(p+1)+(p+1)L(p+1)$ denominator bits. With $W=O(p\log(2p)+dl+\log j)$ bits throughout, schoolbook multiplication and long division give $O((p+2^s(d+j))W^2)$ bit operations per search including scanning the $O(j)$ earlier outputs for exclusions, for the fixed family and increasing stage bounds. The small exponent recursions and filler scans fit this bound. One can instead recompute precision in successive dyadic blocks to avoid paying for the worst case up front.

| Stage | Source | Ceiling exponent s | Worst p | First fresh hit | Bases tested | Coordinates tested | Local p |
|---:|---|---:|---:|---:|---:|---:|---:|
| 2 | √2 | 173 | 1,049 | 10 | 9 | 16 | 29 |
| 2 | ln 2 | 2,636 | 174,110 | 9 | 8 | 16 | 332 |
| 3 | √2 | 13,481 | 188,755 | 4,764 | 4,760 | 7,135 | 189 |
| 3 | ln 2 | 244,744 | 37,690,820 | 1,075 | 1,071 | 1,624 | 1,784 |

The **Finite certificate** rechecks each prefix through the stated hit with $l=L(\mathrm{hit})$, skipping used bases and stopping each failed test at the first bad coordinate. This local precision is a replay budget using the supplied endpoint. It is neither minimal nor advice needed for the general algorithm. Fillers are 2 and 3. These stages test concentration, with no guarantee of strict failure at an arbitrary tolerance for these short lengths.

**Primitive-recursive verdict.** Yes for these two names, the least-hit version and the original B1 dovetail with these enclosure programs. In the latter, round $\max(2^s,p)$ already includes all candidates and sufficient precision. Bounded loops, the stage recursion and a finite coded used list suffice. The inverse is bounded by the filler rule. More generally this proof needs a primitive recursive approximation algorithm and an explicit or primitive recursively supplied separation bound. A finite exponent with no threshold does not give the displayed uniform budget, and a computable name may have arbitrarily slow evaluation even for √2. No complexity classification for arbitrary computable names or arbitrarily accelerated horizons follows.

### Predetermined order and the limits of transfer

**Source-independent trial rule.** Take $b_k=k+1$, computable in linear bit time. For any fixed tolerance take a fixed integer $j>2/(1-\epsilon)$ and $N>2/(1-\epsilon)$. Set $d=N-1$ directly in the bound above. The unchanged source has an instantaneous star failure by trial $2^s$, hence all four indices satisfy that bound. No name is used to generate this order. For fixed $j,C,\nu$, $t_r=2^r(t_0+2)-2$, so $s=O_{j,C,\nu}(N^2 2^N)$ and

~~~math
\limsup_{N\to\infty}\frac{\log\log\max(3,J)}N\le\log 2.
~~~

This bounds a search through bases, with no claim that the search is efficient. The trial generator is efficient. The proof also covers translated blocks and permutations that only reverse adjacent pairs (at most one extra position). The single-target and family permutations spend uncharged computation on the source before emitting their early hits.

**Lower rates.** For every permutation $F\le b_J$ whenever a failure exists. Thus a cap $b_k\le A k^a$ forces a lower rate at least $1/a$ times the natural lower rate, and $b_J$ needs at least $\log_2 F$ output bits. [B2](../Order/README.md#b2-the-cost-of-reaching-a-failure) sharpens this under the positive natural law. It is **Open here** whether either named constant has that law. [A1](../Index/README.md) gives the rate $I(\epsilon)=\inf_{0<p<1-\epsilon}D_{\rm KL}(p+\epsilon\Vert p)$ for a fixed injective list almost surely under Lebesgue, and separately under each circle probability with integer Fourier tail at most $\exp(-A\sqrt{\log H})$ eventually for **each** $A>0$. Countable intersection covers computable permutations. A point mass has Fourier modulus one. [B1's converse](../Order/README.md#no-universal-computable-defeating-permutation) even supplies a computable irrational with positive lower rates for each prescribed computable order. The quantifiers cannot be interchanged.

**GF-677 controls.** On a single binary orbit the depth-zero split deficit is already half the squared normalized imbalance. Vanishing deficits through depth $r-1$ are equivalent to uniform depth-$r$ word frequencies by [C1.2](../../phase94/Structure/README.md). Asking for empirical Fourier decay at every fixed nonzero frequency restates Weyl's criterion. Neither step creates cancellation. In [the prefix controls](../../phase94/Structure/README.md), GF-633 can match a normal background through any prescribed cut while retaining the same stated approximation exclusion and then tend to discrepancy one. Counts of words of length at most $r$ at $M$ starts require $M+r-1$ matched bits. GF-634 can have both fair and collapsing subsequences on one orbit. Conversely the [computable slow witness](../../phase93/Effective/Slow.md) is absolutely normal despite arbitrarily early moving-base failures along a subsequence. Even an entire fixed-base concentration cylinder can be continued by either a normal binary Champernowne tail or a sparse irrational tail with ones at square positions. Finite prefixes change neither limiting conclusion.

**No inference about ordinary base-2 normality follows from a target-dependent permutation.** We neither change the source nor permute its digits. No claim of axiomatic independence follows from the cost. No paused track is reopened, including initialized Pell, logarithm determinants, the 4/11 plateau, Stoneham, π/e, prime-pool Fourier search, natural reciprocal-prime irrationality and continuing-prime covariance. A prime trial base makes no change to a prime concatenation. **Zero benchmark status changes, BC-01 through BC-50 unchanged.**

## Replay and scope

Copy [verify.py](verify.py) and [expected.txt](expected.txt) into an otherwise empty scratch directory. Run each command with raw binary capture and compare stdout byte for byte with the transcript. Require exit zero and empty stderr.

~~~sh
python -I -B verify.py
python -I -B -O verify.py
~~~

The verifier checks the curve data, small points, sign and denominator tests, the 37a1 interval, rank-zero through rank-two rational border models, the formal transcendence alternatives, elementary measure constants and all four finite searches. It rejects a zero regulator in the quotient argument, an omitted exponent charge and both attempted normality decisions from one cylinder. Its monomial controls use a formal transcendental $T$ in place of $\Omega$. They test the logic of division, without verifying Schneider's theorem. The interval proof and descent use the mathematical arguments above. No finite run verifies a literature claim, an infinite digit law or a complexity lower bound.

In separate fresh directories on Windows AMD64, CPython 3.13.13 returned zero with empty stderr in both modes. Both outputs matched all 579 LF bytes, SHA-256 `c31f144f0aa19d4c5916220d7d8573a1a11110916a7bf7281e25c70f5eb4966f`. Both modes rejected scratch mutations halving the period lower endpoint, dropping the index square and stopping the stage-three square-root scan at 4,763.
