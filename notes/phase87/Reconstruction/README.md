# Polynomial reconstruction from proper unions

**Paper proof.** An exact degree *d* ≥ 1 polynomial vanishing at zero takes
**2^(*d*+1) − 2** distinct proper queries to reconstruct on independent
atoms. Every minimum support consists of the nontrivial unions of a
partition into *d*+1 groups. On a fixed-total hyperplane the degree alone
can give the wrong answer. For any common polynomial menu, one
minimization with **two** polynomials gives the exact cost and all minimum
supports (§3). A test involving just two consecutive homogeneous parts
decides whether all constant rows lift to formal identities (§4).

For the three [Phase 86 triangular outputs](../../phase86/Endpoints/README.md)
and arbitrary higher levels with rational coefficients and nonzero pure
logarithm powers as their entire leading forms, even allowing all levels
at once, the respective exposure costs are 2, 6, 14, 30, 62, … .
Only irrationality of the logarithm is required. Other triangular
extensions can cost 6 at degree four and 2 at degree five (§5).
No new digit law follows.

## 1. Model and formal identities

Let *N* be a set of *n* ≥ 1 nonempty atoms, with independent vectors
*X*ᵢ of indeterminates of a common finite positive dimension. Write
*X*(*S*) for their sum over *S*. Every nonempty proper *S* is available
unless a restriction is specified. One query returns all menu entries
at *X*(*S*). A row adds fixed linear combinations of those answers.
Merge repetitions first and charge each distinct *S* with nonzero
resulting polynomial once. There are no products of answers, adaptive
coefficients, or free summaries. Fixed affine changes of an input can be
included in the menu in advance. Subtract known constant terms when
offsets are allowed. Otherwise the menu below vanishes at zero. Unknown
target values cannot be supplied as offsets.

For formal reconstruction work over a field of characteristic zero.
For the applications the polynomials have rational coefficients. Rational
rows can be cleared to integer characters at the price of scaling the
target. Exact integer normalization is treated separately below. Denote
by *m*ᵥ(*A*) the sum of the weights *v*ₛ for *S* containing *A*.

**Formal criterion.** For one polynomial *f* of exact degree *d* ≥ 1
with *f*(0) = 0, the following identity holds precisely when
*m*ᵥ(*A*) = 1 for every nonempty *A* of size at most *d*.

~~~math
\sum_S v_S f(X(S))= f(X(N)).
~~~

Indeed, choose a direction *u* with leading homogeneous part
*f*₍𝑑₎(*u*) nonzero, possible over an infinite field. Set *X*ᵢ = *t*ᵢ*u*.
For each such *A* use a monomial of degree *d* with positive exponents
on exactly *A*. Its nonzero multiplier is the leading value times a
multinomial coefficient. Conversely every monomial after expansion
uses a nonempty set of at most *d* atoms and is multiplied by that moment.

More generally let *P*ₛ be the polynomial used at *S*, with target *F*
at *N*. For every nonempty *A*, the exact condition is

~~~math
\deg\left(\sum_{S\supseteq A}P_S-F\right)<|A|.
\tag{1}
~~~

To see necessity apply the same direction test at each homogeneous
degree ≥ |*A*| to the difference. Sufficiency follows by expansion.
Use degree zero for the zero polynomial throughout. Formula (1) also
tests vanishing sums with *F* = 0. Choose a basis of the menu span
adapted to the degree filtration, so the leading forms at each degree
are independent (extend a basis one degree at a time). Then (1) is
exactly one moment condition per basis entry through its own degree.
This handles arbitrary lower-degree auxiliaries, higher outputs with
zero prescribed totals, and multiple independent leading forms. For
example *x*ᵈ and *y*ᵈ can be recovered simultaneously on one minimum
support. A scalar combination of two entries sharing their leading
form can have lower degree, as with *x*³ + *y* and *x*³.

**Controls.** With products of answers, two complementary vector sums
already suffice to evaluate any polynomial. In characteristic *p*, the
*p*th power is additive. Characteristic zero can be weakened for the
formal moment test to characteristic greater than the degree. Without
centering, a nonzero constant term additionally requires ∑*v*ₛ = 1.
This changes the minimum for both parities (§2). The identically zero target needs
no queries. Dependence can change even scalar recovery, for example
equal atoms give the whole *d*th power from one singleton by scaling.

## 2. Support and all equality cases

The [Phase 86 proof, §5](../../phase86/Endpoints/README.md) and
[recheck](../../../reviews/phase86/E-recheck-1.md) already give the
support induction and alternating upper bound in all degrees. We
recall the induction with an observation useful for integral rows.
A nonzero cube weight with values in **any abelian group** whose sums
over supersets of all *A* of sizes 0 through *d* vanish needs at least
2^(*d*+1) nonzero vertices. Total sum zero proves the base case.
Split on a bit taking both values on the support. The one slice
annihilates through *d*−1 by adjoining the bit to each test, and the
zero slice by subtraction. Apply induction to both.

Here is a direct proof of the known equality shape for scalar weights
in characteristic zero. Put *k* = *d*+1. At equality some *k*-bit moment
is nonzero, by the bound one degree higher. Project to those bits.
On their cube the weights are now *a*(−1)^(k−|*B*|) at subsets *B*,
where *a* ≠ 0 is the full moment, by descending substitution in the
superset sums. There is exactly one lift per vertex. Each remaining
bit is a Boolean function *g* of these bits. Write *χ*ⱼ for the product
of signs (−1)^bit on a subset *J* of the *k* bits. For |*J*| ≥ 2
test the extra bit times *χ* on the complement of *J*. Its degree
is at most *d*. The alternating weight turns that test into a nonzero
multiple of ∑*gχ*ⱼ. Thus all these coefficients vanish. The sign
products form a basis by orthogonality, so *g* is affine in the bits.
Two nonzero slopes would give a nonzero mixed coefficient in
*g*² − *g* on the cube, impossible. Hence only constants, copies
and complements occur.

For scalar reconstruction subtract unit mass at *N* and balance total
mass at ∅. The bound gives at least 2^*k* − 2 proper queries and
*n* ≥ *k*. Equality forces both endpoints present. They exclude
constants and complements among the lifted bits. Consequently the
atoms split into *k* nonempty groups and the only weights at nontrivial
unions of groups indexed by *B* are

~~~math
v_B=(-1)^{k-|B|+1}.
\tag{2}
~~~

Conversely toggling an unused group cancels each monomial in the full
alternating sum, proving attainment. For *d* ≥ 2 negative weights are
indispensable even away from equality over the reals. Equal singleton
and pair moments forbid positive mass on any set separating the two.
For *d* = 1 the minimum is a complementary pair. The costs for *d* = 2,
3, 4, 5 are 6, 14, 30, 62. If atoms are defined as the distinct
membership patterns themselves, the groups are singletons at equality.

**Uncentered scalar variant.** With *f*(0) ≠ 0 and no offsets, the
constant equation makes the balancing mass at ∅ zero. Thus at least
2^*k* − 1 queries and *k*+1 atoms are necessary, for **both** parities.
Here the sum of the proper coefficients in (2) is 1 + (−1)^*k*,
which is never one. At equality the full vertex excludes complemented
bits and constant zeros. There must be a nonempty group of constant
ones to exclude ∅. Include this group in every query and use (2) on
all proper subsets of the remaining *k* groups, including the empty
subset. This attains the bound and describes all minimizers by the
same projection argument.

For (1) with nonzero target in the menu span, take *d* = deg *F*.
A nonzero target entry of degree *d* forces the same support and
each degree-*d* entry has weights (2) times its target coefficient.
On these *k* groups no nonzero null row in one entry of degree ≥ *d*
can fit, by the support bound after balancing at ∅ alone. Thus higher
entries vanish. Lower entries can add exactly the arrays with zero
nonempty moments through their degrees to the particular solution
(2) times the target. For degree *j* < *d* the freedom per entry has
dimension

~~~math
2^k-2-\sum_{a=1}^j {k\choose a}.
~~~

Indeed testing one representative per selected group suffices and
the columns of sizes 1 through *j* give a triangular minor with
diagonal one. For example on three groups a linear entry can add
the pair 12 minus singles 1 and 2. This distinguishes uniqueness
of the support and leading weights from uniqueness of a whole row.
For several target rows charged by union of supports apply this
description on the common groups from a highest degree target.

## 3. Exact cost on a fixed-total space

Now impose ∑*X*ᵢ = *C* for a fixed real vector. The remaining *n*−1
vectors are free. Let *V* be the additive group of permitted
zero-at-zero polynomials, for example the integer or rational span
of a finite menu. Choose an atom *r*. Prescribe a nonempty set
𝒟 ⊆ *V* excluding zero. Seek a row constant on the entire space
whose polynomial sum over queries containing *r* lies in 𝒟.
At the point with all mass on *r* its value is that sum evaluated
at *C*. Thus a prescribed nonzero numerical value *b* uses
𝒟 = {*Q* ∈ *V* with *Q*(*C*) = *b*}, if nonempty. A marked
coefficient uses the corresponding constraint on *Q*. In general
a mark refers to the chosen root. If an output has its own linear
variable used nowhere else, varying that variable between atoms
forces its mark to be root independent. Section 4 gives a broader
guarantee. No independence of the entries of *C* is assumed.

Define the involution *R* by *RQ*(*x*) = *Q*(*C* − *x*) − *Q*(*C*).
It acts on all centered real polynomials and need not preserve *V*.
Define

~~~math
s=\min_{Q\in\mathcal D,\ P\in V}\deg(P+RQ).
\tag{3}
~~~

**Fixed-total theorem.** Feasibility is equivalent to *n* ≥ *s*+2.
The exact minimum is **2^(*s*+2) − 2**. Every minimum support consists
of all nontrivial unions of *s*+2 groups. Every such partition works.
This includes exact integer normalization and permits arbitrary extra
polynomial outputs at each paid set. The test (3) has no atom variables.
For rational menus and linear target conditions it amounts to cancelling
successive degrees in a pair of polynomials, with coefficient equations
interpreted over the allowed scalars. Deciding relations among unspecified
real constants can still be an arithmetic problem.

*Proof.* Pair each nonempty *T* ⊆ *N* ∖ {*r*} with its complement
in *N*. Write *P*ₜ for the first polynomial and *Q*ₜ for the second,
using zeros for omissions. The residual polynomials are
*H*ₜ = *P*ₜ + *RQ*ₜ. Removing the constant leaves ∑*H*ₜ(*X*(*T*)).
By (1) the conditions are exactly

~~~math
Q_*=\sum_T Q_T\in\mathcal D,\qquad
\deg\sum_{T\supseteq A}H_T<|A|\quad
(\varnothing\ne A\subseteq N\setminus\{r\}).
\tag{4}
~~~

For the upper bound choose a minimizing pair *P*, *Q* and take
*s*+1 disjoint nonempty groups avoiding *r*. They may leave other
atoms with *r*. On each nonempty union of these groups indexed by
*B*, take both polynomials multiplied by (−1)^(|*B*|+1).
The coefficients sum to one and cancel the centered residual of
degree ≤ *s* by finite differences. Both polynomials are nonzero.
Indeed if *P* were zero one could cancel the leading term of *RQ*
by a signed copy of *Q*, strictly lowering its positive degree.

For the converse suppose the cost is at most 2^(*s*+2) − 2.
Every *H*ₜ has degree ≤ *s*. Otherwise extract a nonzero monomial
coefficient at a degree *j* ≥ *s*+1 across the *H*ₜ. Its moments
vanish through *j* by (4), except possibly at the empty set.
Balancing there gives at least 2^(*j*+1) − 1 occupied pairs, too many.

For *s* ≥ 1 form the subgroup

~~~math
M=\{Q\in V:\ \exists P\in V,\ \deg(P+RQ)<s\}.
~~~

For *s* = 0 put *M* = {0}. The classes of *Q*ₜ modulo *M* sum
to a nonzero class by (3), and their nonempty moments through *s*
are zero by (4). Balance at ∅ and use the group support bound.
There are at least 2^(*s*+1) − 1 nonzero classes, forcing
*n*−1 ≥ *s*+1. Each requires **both** queries. Indeed if *P*ₜ = 0,
then deg *Q*ₜ ≤ *s* since reflection preserves degree. A signed
copy cancels its leading part, giving *Q*ₜ ∈ *M* (for *s* = 0 it
is already zero). This proves the cost and rules out any other paid
sets at equality.

For the shape when *s* ≥ 1, the sum of the *H*ₜ has degree exactly
*s* by (3). Extract a degree-*s* coefficient nonzero in this sum.
Balancing at ∅ gives **scalar** equality on 2^(*s*+1) vertices,
avoiding any assumption about torsion in the quotient. The equality
proof in §2 applies with ∅ present. The only extra bits allowed are
copies and constant zeros. These zeros join *r* to form the last
group. For *s* = 0 one complementary pair suffices and is forced. ∎

**All minimum weights.** On those supports (4) is a parametrization
by linear equations. More explicitly use only the *s*+1 groups
outside the root group as indices. Take a minimizing aggregate pair
*P*₍ₐ₎, *Q*₍ₐ₎ and start with its alternating copies as above. Add
arbitrary pairs in *V* with both aggregate sums zero whose residuals
have zero degree-*j* moments for 1 ≤ |*A*| ≤ *j*, at each *j* ≥ 1
(that is, take the homogeneous part of degree *j* before summing).
These give all minimizers, since their aggregates necessarily attain
(3) by the degree bound just proved. In particular the classes of
*Q*ₜ modulo *M* are the alternating copies of the aggregate class
by descending substitution. This description does not require
division in the group.

**Single output on the hyperplane.** For a fixed polynomial *f* of
degree *d* with *f*(*C*) ≠ 0 and no other entries, exact value recovery
forces the root aggregate to be *f*. Thus

~~~math
s=\deg\big(f(C-x)-f(C)-(-1)^d f(x)\big).
~~~

Indeed only the indicated multiple of *f* cancels the leading part.
At equality each pair has this same ratio of coefficients because
its residual has degree ≤ *s* < *d*. The complementary side has
coefficient (−1)^(|*B*|+1) since the subgroup *M* is zero in this
case. Thus cost and weights depend on the reflection at the actual
total. Failure to drop below *d*−1 gives precisely (2). In particular,
for homogeneous *f* with *f*(*C*) ≠ 0, its directional derivative along
*C* takes value *d f*(*C*) at *C*, giving *s* = *d*−1 for *d* ≥ 2.
For *d* = 1 the residual is zero.


## 4. When does every constant row lift?

Take *V* to be a rational vector space of centered polynomials of
bounded degree. Write *W*ⱼ for the space of degree-*j* homogeneous
parts of entries of degree at most *j*. Denote the derivative along
*C* by ∂_C. For each *q* ∈ *V* of degree *j* ≥ 2 let *h*, *g*
be its parts of degrees *j*, *j*−1, allowing *g* = 0.

**Criterion.** For every number of atoms and every rational row
constant on ∑*X*ᵢ = *C*, there is a formal identity with a polynomial
in the total alone if and only if every such *q* satisfies

~~~math
2g+\partial_C h\notin W_{j-1}.
\tag{5}
~~~

Membership uses **rational** combinations, even for irrational *C*.
The same universal lifting assertion for integer characters is
equivalent by clearing denominators. For a finite menu (5) tests
injectivity of a linear map on each leading space into the quotient
by the next lower space. Changing a lift changes *g* only by a
member of that lower space.

*Proof.* In *Rq* the two highest parts are (−1)^*j* *h* and
(−1)^(*j*−1)(*g* + ∂_C *h*). Cancelling the first with a signed
copy of *q* leaves (−1)^(*j*−1)(2*g* + ∂_C *h*) at the next degree.
Any other choice cancelling the first differs by an element of
degree ≤ *j*−1. Thus (5) says precisely that no *P* ∈ *V* can
reduce the residual below degree *j*−1.

Assume (5). In (4), for a nonempty *A* of size *a*, the sum of the
*Q*ₜ over *T* containing *A* must have degree at most *a*, since
otherwise the residual would have degree ≥ *a*. Fix any entry of
degree *j* ≥ 2 in a degree-adapted basis, with weights *v*. Thus for
**each** choice of *r* the weight on sets containing *r* and missing
all of *A* sums to zero for 1 ≤ *a* ≤ *j*−1. For one other atom
*i* this says *m*ᵥ({*r*}) = *m*ᵥ({*r*,*i*}) = *m*ᵥ({*i*}).
Expanding the missing-bit products by inclusion–exclusion now gives
the common value on every nonempty subset of size ≤ *j*, inductively
on size. Subtract the resulting formal identities for all such
entries. A remaining linear row is constant precisely when the
linear functional is identical on each atom, by moving arbitrary
mass between two atoms. This proves (1) with target equal to the
root aggregate, independently of the root.

If (5) fails at *j*, choose *P* with deg(*P* + *Rq*) ≤ *j*−2.
The upper construction of §3 with *j*−1 nonroot groups and one root
uses *j* atoms, is constant, and has root aggregate *q*. A formal
identity would have target *q* by concentrating an arbitrary formal
vector at the root. Its degree *j* is impossible on *j* atoms by
§2. This proves necessity even if *q*(*C*) = 0. ∎

**Application to arbitrary triangular tails.** Start with the
[Phase 86 map](../../phase86/Endpoints/README.md#3-three-constructions-on-the-same-labels)
on *x*, *y*, *z* and adjoin any finite number of further levels.

~~~math
F_1=x,\quad F_2=12y+6x^2,\quad
F_3=\frac87(z+xy+x^3/3),\quad
F_j=a_j x^j+G_j\quad(j\ge4).
~~~

Here *a*ⱼ is nonzero rational, *G*ⱼ is centered rational of degree
< *j*, and can include a fresh linear variable plus arbitrary
lower-degree interactions. The total of *x* is *L* = ln 2, the other
totals can be arbitrary. At every degree *j* ≥ 2 the derivative of
a nonzero leading form *a x*ʲ has coefficient *jaL* at *x*^(*j*−1).
Irrationality alone gives (5), since both *g* and the lower space
have rational coefficients. This uses the same arithmetic input as
[Phase 86 §5](../../phase86/Endpoints/README.md#5-exceptional-rows-polynomial-versus-additive-e2).
For instance irrationality follows from transcendence of the exponential
at a nonzero algebraic argument, as in the
[Hermite–Lindemann formalization, p. 23](https://isa-afp.org/browser_info/current/AFP/Hermite_Lindemann/outline.pdf#page=23).

Consequently every exceptional row is exactly a formal combination
of totals. Exposure of a nonzero coefficient at level *d* costs
2^(*d*+1) − 2 if *n* ≥ *d*+1, and is impossible otherwise. Higher
levels with nonzero total coefficients cost more. Even if they have
zero total coefficients, they cannot occur at equality. The complete
weight description is §2, allowing arbitrary lower target coefficients
for exposure and restricting to integers for characters. A menu with
two independent leading forms *x*ʲ and *y*ʲ at one degree also passes
at that level if both corresponding totals are irrational and the
menu is rational, since the two derivative monomials are distinct.
No joint independence is needed.

## 5. Changes of model and sharp controls

**Triangular counterexamples with a genuine mark.** Take total *x* = 2
and for *j* = 4, 5 use fresh variables *z*ⱼ and outputs

~~~math
B_j=z_j+(x-1)^j-(-1)^j .
~~~

Keep the first three levels as above. Each fresh variable appears
only in its own output. Its coefficient is root independent on every
constant row. For *B*₅, a complementary pair sums to the total
output, so (3) gives *s* = 0. For *B*₄, *RB*₄ − *B*₄ = −2*z*₄
gives *s* ≤ 1. A zero residual with unit mark would require equal
marks in *P* and *Q* by *z*₄. Comparing degree five first forces
equal coefficients of *B*₅. Their residual cancels identically,
leaving twice the quartic term, impossible. Thus *s* = 1 and the
minimum is six. Here the alternating copies use opposite quartic marks
on the two sides of each pair. They need not give a formal quartic
identity. These examples can also keep the original first three
**totals** by using a separate coordinate of total 2 in place of *x*
in the last two outputs, appended before the two fresh variables.
They then leave the pure logarithm leading-form hypothesis.

**Exact lattice effect.** With scalar total 1, menu *x*² and 3*x*,
mark the coefficient of *x*² in the root aggregate as one. A pair
over the rationals uses *Q* = *x*² and *P* = −*x*² + 2*x*.
Over the integers the missing linear coefficient requires
3(*a*−*b*) = 2. Thus *s* = 1 by taking *P* = −*x*² and the exact
integer cost is six. Here the mark depends on the chosen root.
A fixed numerical target alone is a different constraint.

**Additive allocation.** In the original coordinates the map
(*x*, 12*y* + 6*Lx*, (8/7)(*z* + *Ly* + *L*²*x*/3)) is linear for
fixed *L*. One complementary pair recovers all three totals, and
no single proper query can produce a nonzero constant since its input
varies freely. Adding that menu changes the cost of obtaining the
numerical endpoints even when one retains the triangular menu.
A nonzero mark in a formal row says nothing about numerical
independence of endpoint values.

**Restricted query sizes.** For scalar formal recovery with *n* > *d*
allow only |*S*| ≤ *b* < *n*. If *b* < *d* a degree-*d* moment is
missing. The unrestricted optimum is attainable exactly for
*b* ≥ *n* − ⌊*n*/(*d*+1)⌋ by §2, since the largest proper union
omits a smallest group and balanced groups optimize its size.
At *b* = *d* there is a unique solution. Every allowed set is used,
with weight for size *i* given by

~~~math
\sum_{a=i}^d(-1)^{a-i}{n-i\choose a-i}
=(-1)^{d-i}{n-i-1\choose d-i}.
~~~

Indeed invert the upper subset sums by alternating signs (each
strict interval cancels), then apply Pascal's identity. All weights
are nonzero and the cost is ∑ from *i* = 1 to *d* of binom(*n*,*i*).
For five atoms and degree two this costs 15 in place of six.

**Actual values.** For the specific packet sources and histories of
[Mixed §§2 and 6](../../phase86/Mixed/README.md), the image of the
atom hyperplanes is the attainable space by
[Endpoints §1](../../phase86/Endpoints/README.md#1-definitions-and-quantifiers).
For a polynomial row and proposed value in the permitted fixed field,
the Phase 86 vanishing theorem therefore turns equality at the
realized point into equality on that space, almost surely under its
law and separately on EqualRate86, under the stated source and field
hypotheses. This uses that theorem, not linear algebra alone. It
does not identify coefficients of numerically equal totals, cover
arbitrary new sources, or prove normality of any unchanged endpoint.

## 6. Comparisons and verification

* [Ghorbani, Kamali, Khosrovshahi and Krotov, Lemmas 2–4](https://arxiv.org/pdf/1810.02296#page=5)
  relate binary unitrades to Reed–Muller codes and give the minimum
  trade volume and disjoint-factor shape. Over the binary field the
  moment matrix is the evaluation matrix of degree ≤ *d*. Its
  orthogonal complement consists of degrees ≤ *n*−*d*−1 for *d* < *n*,
  by summing products with a missing bit and counting dimensions.
  Reduction modulo two can lose information about signs and weights.
  See also [Krotov, Proposition 1](https://arxiv.org/pdf/1811.00015#page=6)
  on splitting affine supports into trades.
* [Valyuzhenich, Theorems 1 and 2](https://arxiv.org/pdf/2303.10995#page=9)
  already covers the real signed support problem. Here the allowed
  Walsh levels run from *d*+1 to *n*. The minimum products have
  *d*+1 disjoint alternating blocks and fixed residual bits up to
  cube isometries. Our projection proof supplies a direct route to
  the two distinguished endpoints. No priority is claimed for this
  cube classification.
* [Thomas, Theorem 1](https://arxiv.org/pdf/1309.1275#page=2)
  recovers symmetric multilinear forms by finite differences on
  the diagonal. The alternating reconstruction uses vanishing
  one order later. The added questions here concern optimal supports,
  affine constancy with a common menu, and which constant rows lift.
  The support induction and the first three triangular thresholds
  are prior project results.

**Finite certificate.** From this directory run both commands below
and compare stdout byte for byte with [expected.txt](expected.txt).

~~~sh
python3 -I -B checker.py
python3 -I -B -O checker.py
~~~

[checker.py](checker.py) uses integer elimination with exact rational
rank. For degrees 1–5 it checks all insufficient atom counts,
full column rank and alternating identities at the threshold. It
enumerates all supports through the minimum on four atoms in degrees
1 and 2 and compares winners with independently generated partitions.
It checks three size caps. Separately it expands actual polynomials
after eliminating the last atom, taking *L* = √2 as an irrational
control with all other totals zero, scaling the third entry by 21/8
and using *z*ⱼ + *x*ʲ for levels four and five. It splits coefficients
in the basis 1, √2 and checks full-family ranks against (1) with
one free common moment per level, plus deletion of one singleton.
Appending the root mark increases rank exactly when some constant
row has nonzero mark. The centered examples use total 2, searching
by increasing size through all minimizing families on two and three
atoms or exhausting them if impossible. The residue check covers all pairs modulo three since
$3(a-b)-2\equiv1\pmod3$ for every integer pair. Compare the LF
fixture from Git when reproducing the hashes. These finite tests establish only their stated
instances. Cross-model review is not independent human peer review.

**First open step.** Determine the minimum for intermediate size caps,
starting with degree two and cap three as the atom count grows.
Here the pair equations allow signed weighted triangle covers with
additional singleton constraints. The unrestricted proof gives
neither their optimum nor all of their extremizers. Separately, a
numerical minimum for an unchanged endpoint among mixed triangular
total rows requires ruling out cheaper equal values, beyond formal
exposure.
