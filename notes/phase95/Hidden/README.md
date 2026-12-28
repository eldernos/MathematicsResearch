# When every pair passes but the triple fails

**Phase 95 C1 · Paper proof.** In every nonempty rational open interval there is a computable transcendental *x* for which all three pairs among *x*, *x*² and *x*³ have the exact box rates. Yet the triple fails joint normality in base three. The obstruction is the sum *x* + *x*² + *x*³. Every pair leaves out a term, so no rational linear combination of that pair can reproduce the sum even up to nonzero rational scaling and rational translation.

## The finite classification

Let $V$ be a finite set of distinct nonzero integers. Let $\mathcal K$ be a family of subsets of $V$ containing the empty set and every singleton, and closed under taking subsets. For **each** nonempty open interval with rational endpoints there exists **one computable transcendental** $x$ in it with the following simultaneous properties. For every nonempty $S\subseteq V$, take the tuple $z_S=(x^k)_{k\in S}$ in any order.

* If $S\in\mathcal K$, all four box ranges of $z_S$ have exact rate $I(\epsilon)$ at every fixed real $0<\epsilon<1$.
* Otherwise $z_S$ fails joint normality in base three and cannot have the full rate law.

Conversely, among inputs with the full scalar law on every listed power, the families of tuples with the full box law are exactly these families. We include the empty tuple by convention and make no rate assertion in dimension zero.

**Conventions.** For a vector $z$ of dimension $D\ge1$, sample $\{b^i z\}$ coordinatewise at the same integer base $b\ge2$ and times $0\le i<N$. Use fractional parts in $[0,1)$ and terminating expansions at radix endpoints. Joint normality in base $b$ means convergence of empirical mass to volume on every half-open axis-parallel box in the unit cube. Extreme discrepancy takes the supremum of the absolute errors over these boxes. Star discrepancy restricts to products of initial intervals. A base passes at discrepancy at most $\epsilon$.

The instantaneous extreme and instantaneous star ranges are the last base in the initial passing run starting at 2 for each test, with 1 for an empty run and infinity for an unbounded run. The persistent extreme and persistent star ranges take the respective infima over all lengths $M\ge N$ at the same tolerance. The full law requires, for each range $\mathcal R$ and each such fixed tolerance, with natural logarithms,

~~~math
\lim_{N\to\infty}\frac{\log\mathcal R(N,\epsilon)}{N}=I(\epsilon).
~~~

For $0<p,u<1$ put

~~~math
D(u\Vert p)=u\log\frac{u}{p}
 +(1-u)\log\frac{1-u}{1-p}.
~~~

The common rate is

~~~math
I(\epsilon)=\inf_{0<p<1-\epsilon}D(p+\epsilon\Vert p).
~~~

It is at least $2\epsilon^2$ since the second derivative in $u$ is $1/(u(1-u))\ge4$ and the value and first derivative vanish at $u=p$. Hence the law forces joint normality in every fixed base by eventual passage at each positive rational tolerance. A failure in one base rules out the law over **all** tolerances taken together. It need not obstruct every tolerance separately.

## Proof

**Input from GF-676.** We use the [finite-union theorem and separate box theorem](../../phase94/Typicality/README.md) with the [effective selection proof, §§1–8](../../phase94/Typicality/Selection.md). For a nonempty finite list of non-affine rational functions $f$ over $\mathbb Q$, set $E_f=\mathbb Q+\mathbb Q f$. In any such interval one computable transcendental point makes every listed $f$ fail base-three normality and gives the full box law to every fixed nonempty tuple over $\mathbb Q(t)$ for which every integer combination with weights not all zero lies outside **each** $E_f$. Membership is tested as an identity of functions. Clearing the weights' denominators gives the same criterion for rational combinations. The exceptional set is a union of spaces. Taking their joint linear span could introduce extra obstructions by cancellation.

**Minimal exclusions.** Let $\mathcal A$ consist of the inclusion-minimal subsets outside $\mathcal K$. It is an antichain. A set is excluded precisely when it contains some $T\in\mathcal A$, by downward closure in one direction and descent in a finite set in the other. Each $T$ has at least two elements. Prescribe

~~~math
f_T(t)=\sum_{k\in T}t^k.
~~~

Distinct Laurent monomials are independent over $\mathbb Q$. Multiplication by a sufficiently large power of $t$ reduces any putative identity to equality of polynomial coefficients. At least one exponent in $T$ lies outside $\{0,1\}$, so $f_T$ is non-affine, including when some exponents are negative.

**Laurent support lemma.** For every nonempty finite $T$ and finite $S$ of nonzero integer exponents, there exist rational coefficients $(q_k)_{k\in S}$, not all zero, and $a,c\in\mathbb Q$ with

~~~math
\sum_{k\in S}q_k t^k=a+c f_T(t)
~~~

if and only if $T\subseteq S$. Extend the coefficients by zero. The constant coefficient forces $a=0$. If $c=0$ all coefficients vanish. Thus $c\ne0$, and the coefficient at each $k\in T$ equals $c$, forcing $k\in S$. Conversely use the indicator of $T$ with $a=0,c=1$. This includes $S=\varnothing$, where neither side of the equivalence holds.

**Interface for H.** In the additive group of finitely supported functions from $\mathbb Z$ to $\mathbb Z$, write $e_j$ for the unit vector at $j$ and $v_T$ for the sum of $e_j$ over $j\in T$. Given finite $S,T$ avoiding zero and $T$ nonempty, the following predicate is equivalent to $T\subseteq S$.

* There exist integers $a,c$ and a nonzero finitely supported vector $w$ with support contained in $S$ and $w=a e_0+c v_T$.

Evaluate at zero, then at each element of $T$, as above. The reverse witness is $w=v_T$. A common denominator clears $a,c$ and all the rational coefficients at once, so this integer formulation suffices. It isolates the algebraic step for optional formalization. It makes no assertion about the construction of a real.

**The empty list and the domain.** If $\mathcal A$ is empty, take $m=1+\max(\{1\}\cup V)$ and use just $t^m$. The lemma with $T=\{m\}$ rules out any obstruction on $V$, even when $V$ itself is empty. In all cases the prescribed list is finite and nonempty.

Choose a smaller rational open interval whose closure lies inside the given interval, avoids zero and avoids all zeros of the listed first and second derivatives. This is effective by rational subdivision and strict interval bounds, since those derivatives are nonzero rational functions with finitely many zeros and poles. Negative powers and all rational linear combinations of our Laurent polynomials have no other possible finite pole than zero. For more general rational expressions, reduce first and avoid the finitely many denominator roots for the expressions under consideration. GF-676 localizes its tests separately for each finite set of directions. There is no need for one interval avoiding all rational-function poles. Transcendence of the selected point itself excludes every algebraic pole.

**Realization.** Apply GF-676 once in this smaller interval. The lemma identifies eligibility exactly with membership in $\mathcal K$ for nonempty $S$. On an excluded $S$, choose a minimal exclusion $T\subseteq S$. Summing the coordinates in $T$ modulo one sends the orbit of $z_S$ to the orbit of $f_T(x)$. It sends uniform volume to uniform length, since varying just one summand uniformly suffices. Joint uniformity would therefore force scalar uniformity by continuous periodic tests, contradicting the prescribed failure. This uses the integer projection directly. It needs no assumption that a single Fourier coefficient at frequency one detects failure.

All finite list operations are effective. The selector also gives a computable onset for each allowed nonempty tuple, rational tolerance and positive rational error in the normalized logarithms. No efficiency bound, growing dimension, moving tolerance or infinite list is claimed.

**Necessity.** Fix an input having the full law on every singleton. For nonempty $U\subseteq S$ and $j\in U$, extend boxes by full sides. For each of the four tests this gives

~~~math
\mathcal R_S\le\mathcal R_U\le\mathcal R_{\{j\}}.
~~~

Indeed projection can only decrease discrepancy, and infima over later lengths preserve the range inequalities. If $S$ has the law, its lower limit and the scalar upper limit at $j$ squeeze the normalized logarithm for $U$ to the same rate. The scalar upper bound is essential to this inference from inequalities. In the stated pass-or-fail dichotomy one can also project joint normality to rule out an excluded subtuple.

An extended list with a repeated exponent has a zero difference projection. Exponent zero gives the constant 1 at any nonzero input. Both prevent joint normality in every base for any tuple containing the offending pair or constant. Neither is an extra vertex allowed by the theorem.

## Examples

For $V=\{1,2,3\}$ exclude only the triple. With $f(t)=t+t^2+t^3$, the missing coefficient at the omitted exponent of each pair forces the multiplier of $f$ to vanish in the lemma. All three pairs therefore pass the full box law, while the sum of the triple fails in base three. For any fixed integer $k\ge1$, take $k+1$ distinct nonzero exponents and exclude just the full set. Every nonempty tuple of at most $k$ of them passes and the first failure occurs at order $k+1$.

For a different pattern take $V=\{-2,-1,1,2,3\}$ with minimal exclusions $\{-2,1\}$, $\{-2,-1,2\}$ and $\{-1,1,3\}$. The set $\{-1,1,2\}$ is allowed even though its monomials span the difference of the first two sums. This is why testing each space separately matters.

## GF-676 audit and editorial decision

**Early verdict for Typicality 1.0.** I found no flaw requiring correction to GF-676. C1 is an optional corollary immediately after the finite-union box theorem. The existing theorem and examples can stand unchanged. This is an informed proof audit. Cross-model review is not independent human peer review.

* **Box estimate.** In [Selection §§1–5](../../phase94/Typicality/Selection.md), the grid and degree $K$ are fixed before localization. In a product expansion at large base $b$, the lower digits perturb the leading vector by at most $K/(b-1)$ in sup norm. The local estimate covers this entire neighborhood. Small bases use square lengths and interpolation. The first coordinate supplies star failure for the opposite range bound, with both near-pair terms retained in (4) and (5). Fixed scalar rates on projections alone would leave the sharp box lower bound unjustified.
* **Several maps and one point.** In §§6–8 eligibility makes $R'$ and $R''f'-R'f''$ nonzero as rational functions for every required integer form $R$ and each listed $f$. Indeed vanishing of the second expression makes $R'/f'$ constant, giving $R\in E_f$. Compact local margins survive small real perturbations. In §8 the previous density is fixed before the scale $L$ is chosen. The two bounds $C_j L^{-2}$ and $C_j L^{10}/|t|$, split at $|t|=L^{16}$, cost at most $C_j/L$ after weighting by $\max(1,|t|)^{1/16}$. The summable increments therefore control the same limit law. The grouped tails, positive cutoffs and algebraic avoidance in §7 supply the computable choice. Almost-sure existence alone would not suffice.
* **Failures.** The closed conditions in §8 give a block of $d$ ternary zeros immediately after place $8d$ for arbitrarily large $d$ for each map. Simple normality would give only $d/3+o(d)$ zeros there by differencing prefix counts. This proves failure directly for the sums. For a nonconstant rational affine transform, [GF-665, C1](../../phase93/Images/README.md) transfers ordinary normality in both directions in the fixed base. A rational constant is eventually periodic. No omitted digit or failure of simple normality is inferred for a general affine image. Even dividing a ternary expansion with digits 0 and 2 by two can introduce 1.

**Suggested manuscript insertion** (after the finite-union theorem).

> **Corollary.** Let $V$ be a finite set of nonzero integer exponents and $\mathcal K$ a family of subsets closed under taking subsets and containing the empty set and all singletons. In every nonempty rational open interval one computable transcendental $x$ realizes $\mathcal K$ as the sets $S\subseteq V$ for which $(x^j)_{j\in S}$ has all four exact box rates, counting the empty set by convention. Every excluded tuple fails joint normality in base three.
>
> **Proof.** For every minimal excluded $T$ prescribe $f_T(t)=\sum_{j\in T}t^j$. Each sum is non-affine since $T$ has at least two distinct nonzero exponents. Work in a subinterval away from zero. Comparing Laurent coefficients, some nontrivial rational combination of the monomials on $S$ belongs to $\mathbb Q+\mathbb Q f_T$ exactly when $T\subseteq S$. If there are no exclusions, prescribe a monomial of degree at least two outside $V$. The finite-union box theorem gives all allowed rates. On each excluded tuple the sum over a contained $T$ is a failing integer projection. In particular, prescribing $t+t^2+t^3$ gives the full rates on every pair among $x,x^2,x^3$ while the triple fails in base three.

## Finite certificate and replay

[verify.py](verify.py) enumerates every choice of optional faces on the first $n$ labels of $(-2,1,-1,3)$ for $0\le n\le4$. Labels are retained, with no quotient by permutations. Single deletions test closure, all proper subsets independently check minimality, and the upward closures must reconstruct the complement. The numbers of families are 1, 1, 2, 9 and 114. For every family, every subset including the empty one and each prescribed map, integer elimination checks rational rank of the columns $1,f_T,(t^j)_{j\in S}$. The first two are independent, so a rank defect requires a nonzero tuple coefficient. The verifier compares this result with support containment and checks the union of failures. It repeats the tests on both examples and rejects six invalid inputs, testing the affine-map guard separately.

In a fresh empty directory containing only copies of the verifier and [expected.txt](expected.txt), run

~~~sh
python -I -B verify.py --check expected.txt
python -I -B -O verify.py --check expected.txt
python -I -B verify.py --check verify.py
~~~

The first two commands must return zero with empty stderr and byte-identical stdout matching the reference. The third must return one for a transcript mismatch. These checks certify finite algebra and enumeration only. The existence and asymptotic conclusions are paper deductions from GF-676.
