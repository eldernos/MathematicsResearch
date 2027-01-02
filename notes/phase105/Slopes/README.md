# Seven progression positions and several outer slopes

**Paper proof with a finite certificate.** Write $K=\mathbb Q(\sqrt7)$,
$\pi_7=\sqrt7$ and let the bar denote the nonidentity automorphism of $K$.
Let $g$ be a nonzero Laurent polynomial over $K$. Set

~~~math
A(Y)=g(Y)\bar g(1/Y)=\sum_k a_kY^k,\qquad M_n=[Y^0]A(Y)^n.
~~~

**If the exponents of g lie in an arithmetic progression of at most seven
positions, some positive odd n has nonzero Mₙ.** Gaps within the progression
are allowed. [GF-748](../../phase104/BranchValues/README.md) covers six
positions. We also prove a [test at arbitrary width](#a-test-at-arbitrary-width)
which can use a single edge among several, even when a later lag is divisible
by seven.

The distinction between local and global is sharp here. The
[compatible lifts of GF-735](../../phase102/TraceSeven/README.md#lifting-through-every-finite-precision)
give integer vectors with **all** odd moments zero modulo any prescribed
$7^k$. One can even append coefficients $7^k,7^k$ in positions five and six
to have actual width six at each precision. Their compatible limit lives
over the completion. The theorem concerns one exact choice over $K$.
The proof uses how the inverse roots move **together** around every branch
value. Neither finite congruences nor tests on fixed finite sets of components
of a real sum supply this information.

## Reduction and finite certificate

Collect equal powers first. Translate and divide out the progression step.
The former leaves $A$ unchanged, and substitution by a nonzero integral
power preserves every constant term. The actual width $w$ is the difference
of the extreme input exponents in these coordinates. For $w>0$ the two
extreme products cannot cancel, so $A$ has poles of order $w$ at zero and
infinity. It suffices to treat $w=6$.

Use the valuation $v(\pi_7)=1$, with $v(0)=+\infty$. Scale $g$ to minimum
coefficient valuation zero. Its nonzero reduction $h$ retains exactly the
minimum-valuation support. Shift the first surviving exponent to zero
in the reduction and normalize its coefficient to one, lifting the scalar
by a unit. Scalars multiply moments by nonzero norm powers. Conjugation
induces the identity on the residue field, so the reduced autocorrelation
is $C=h(Y)h(1/Y)$. The reduced width can be smaller at either end.

The [checker](check.py) takes every $(1,h_1,\ldots,h_6)$ over the field of
seven elements, with right padding and internal zeros allowed. For each
odd order through 17 up to and including the first failure it compares two
exact calculations.

* For the [Cartier procedure of GF-734](../../phase102/TraceSeven/README.md#a-decision-for-each-polynomial),
  put $\Lambda f=\sum_j f_{7j}Y^j$. Read digits from the low end starting
  with $f=1$, replacing $f$ by $\Lambda(fC^r)$ at digit $r$.
  This preserves the desired coefficient with the remaining exponent
  divided down, since $C^7=C(Y^7)$. Take the final constant coefficient.
* Evaluate the ordinary degree-six padded input and its length-seven
  reversal at $2^{192}$. Digit $6n$ in the nth power of their product
  gives the shifted Laurent constant term before reduction. The sum of
  the nonnegative coefficients is at most $37^{34}<2^{192}$, so there
  are no carries between digits.

From 117649 inputs the successive counts are

~~~math
16856,\ 2624,\ 308,\ 308,\ 108,\ 66,\ 28,\ 28,\ 4.
~~~

The four survivors are $(1,2,2,5,1)$, $(1,3,1,4,1)$ and their reversals,
each padded with two zeros. For each, $C=Y^4+Y^{-4}$. This proves all
odd zeros in the residue field by parity of the number of steps of size
four. Equivalently the even span of 1 and the zero odd space are closed
under every digit transition, as checked directly. Stopping at 15 would
also admit $(1,0,0,1,5,2,2)$ whose order-17 residue is 2. No bound of 17
in characteristic zero follows.

## The global constraint

Suppose henceforth that all positive odd moments vanish. In particular
$a_0=0$. We use both the conclusion and the continuation identity of
[GF-747](../../phase104/BranchValues/README.md#branch-values-at-any-width).
The finite branch values of $A$ are stable under negation, without any
simplicity assumption. Recall the stronger identity behind this.

Over the complex numbers base the two covers $A$ and $-A$ at the same
large regular value. Each fiber has $w$ small and $w$ large roots. For
the product $P(t)$ of the small roots of $A(Y)=t$, the residue calculation
gives $-P'(t)/P(t)=\sum_{n\ge0}M_nt^{-n-1}$. Oddness makes $P(-t)/P(t)$
constant. Continue on any loop avoiding the branch sets of both covers and
return out the original ray. A continued small product containing $k$
large roots has order $-1+2k/w$ as a power of $t$. Thus for every joint
monodromy element the numbers of small roots sent to large ones agree.
Call this number the **exchange count**. Both projections are surjective
because extra regular values can be avoided. In particular the equality
holds for every joint conjugate of a branch loop. This does not presume
that the two projections are independent or that negation preserves
ramification partitions.

For valuation comparisons fix one extension to the algebraic numbers,
using the same embedding for all critical points, values and scaling
constants. Equality of algebraic values under a complex embedding persists
there. Work with the logarithmic derivative $YA'(Y)$ away from the two
poles. At the reciprocal end use $Y\,d(A(1/Y))/dY$, with the same
scalings. This changes the sign of the substituted derivative, leaving
its zeros unchanged.

Here is an elementary counting rule used below. After scaling and clearing
negative powers, let an integral polynomial have nonzero reduction. Its
unit roots reducing to a given nonzero residue have total multiplicity
equal to that residue's multiplicity in the reduction. Indeed split into
linear factors, using $Z-z$ at integral roots and $1-Z/z$ otherwise.
The product of the normalized factors reduces to a nonzero polynomial,
so the remaining scalar is a unit. This handles repeated residual roots
as well as loss of degree.

## A test at arbitrary width

The following independent exclusion only needs $a_{-k}=\bar a_k$,
integrality, reduction $Y^4+Y^{-4}$, and $w>4$ with $a_w\ne0$.
Put $r_k=v(a_k)$ and

~~~math
L(q)=\max_k(kq-r_k),\qquad q>0.
~~~

A slope here means a positive $q$ with at least two maximizing lags.
They are the active terms on the corresponding lower edge. All maximizers
are at least four by comparison with $4q$, so $L$ is strictly increasing.
At $v(Y)=-q$ we have $v(A(Y))\ge-L(q)$, with equality at a unique
maximizer. At a tie, the **face polynomial** is the reduction in the unit
variable $Z$ after putting $Y=Z/\rho$ with $v(\rho)=q$ and multiplying
by a scalar of valuation $L(q)$. Changing these choices rescales the
variable and the value by units.

**Edge criterion.** Choose a slope with just the active lags $i<j$.
Put $d=j-i$, $m=\gcd(i,d)$ and $D=d/m$. Assume $7\nmid ijd$.
On every strictly steeper edge require that the face polynomial have
no repeated nonzero root over the algebraic closure of the residue field.
Then all-odd vanishing is impossible if

~~~math
D\equiv1\pmod2,\qquad \frac{i r_j-j r_i}{m}\equiv0\pmod2.
~~~

There is no condition on the earlier faces. In particular the first
edge out of four works for odd $d$ or twice an odd $d$ under the stated
hypotheses. A later binomial needs only length prime to seven for its
nonzero roots to be simple.

**Proof.** Choose $\rho^d=\pi_7^{r_j-r_i}$ and scale by
$\rho^i/\pi_7^{r_i}$. Write $u,v_0$ for the leading residues of $a_i,a_j$
after division by their respective powers of $\pi_7$. The scaled function
and scaled logarithmic derivative reduce to

~~~math
uZ^i+v_0 Z^j,\qquad iuZ^i+jv_0 Z^j.
~~~

The derivative has $d$ simple nonzero roots. At each, the function has
value $(1-i/j)uZ^i\ne0$, so the actual value has valuation $-L(q)$.
On replacing $A(Y)$ by $A(1/Y)$ the two coefficients acquire signs
$(-1)^{r_i},(-1)^{r_j}$ since $\bar\pi_7=-\pi_7$. More generally the
reciprocal face has the same nonzero root multiplicities. Indeed for a
face with endpoints $i,j$ choose a residue $\eta$ with
$\eta^{k-i}=(-1)^{r_k-r_i}$ at all active $k$. Such a choice exists since
for $q=p/e$ in lowest terms the differences $k-i$ are multiples of $e$
and one may take $\eta^e=(-1)^p$. The face changes by a variable scaling
and a nonzero scalar.

No smaller absolute root valuation can give a negative partner, by the
strict increase of $L$ and integrality at units. At larger absolute
valuation a single active term gives equality in the valuation bound.
At a steeper tie a critical root kills the residual logarithmic derivative,
so it cannot kill the face polynomial by the simple-root assumption.
Again the value has strictly **smaller** valuation. For consecutive slopes
$q_1<q_2$ sharing vertex $k$, the change in $-L$ is $-k(q_2-q_1)$.

On the selected edge the leading values on one side form a coset of the
$D$th roots of unity, by taking ith powers of all $d$ roots of one
binomial equation. Across ends the ratio of values is $(-1)^{r_i}R^i$
with $R^d=(-1)^{r_j-r_i}$. Its $D$th power is
$(-1)^{(i r_j-j r_i)/m}$, since changing the sign of the $j r_i$ term
does not change parity. Under the criterion both sides therefore give
the same coset, and odd $D$ excludes negation. This contradicts GF-747.
If $D$ is even or the displayed sign is negative with $D$ odd, the union
instead admits negation at this leading order only.

For a concrete two-slope example take $t=49$, $x=(1-t^2)/(1+t^2)$,
$y=2t/(1+t^2)$ and input

~~~math
(x,2,2,-2,1+\pi_7,\pi_7,0,y).
~~~

Here $x^2+y^2=1$ gives $M_1=0$. The valuations at lags four through seven
are $0,1,4,4$. The slopes are $1,3/2$. Lag seven disappears from the
second residual derivative, but that face has simple nonzero roots, so
the first edge still obstructs cancellation. In contrast one cannot use
the selected-edge formula at lag seven itself. If seven divides the
selected length the two derivative terms, when present, are proportional
to the face and their common zeros need not give nonzero leading values.
The proof makes no general inference for a later face with repeated
nonzero roots.

## Width six at both ends

Return to the reduced autocorrelation from the sieve. The polynomial
$Y^6 YA'(Y)$ has degree twelve, nonzero constant term and reduction
$4Y^2(Y^8-1)$. Its eight unit roots are simple. Four critical points
have values reducing to 2 and four to $-2$. These are counts of points,
even if values coincide. Put $r=v(a_5)$, possibly infinite, and
$s=v(a_6)$, finite. Both are positive. Write $b,c$ for the corresponding
leading residues when present.

* **Two slopes, $2r<s$.** At $q=r,s-r$ use $\rho=\pi_7^q$ and multiply
  by $\pi_7^{4r},\pi_7^{5s-6r}$ respectively. The faces are
  $Z^4(1+bZ)$ and $Z^5(b+cZ)$. The residual logarithmic derivatives
  vanish on units only at $Z=-4/(5b)$ and $Z=-5b/(6c)$ respectively.
  The scaled values are $Z^4/5$ and $bZ^5/6$, with reciprocal ratios
  $1$ and $(-1)^s$. The actual valuations $-4r$ and $6r-5s$ differ.
  The first pair lacks negatives even when the second pair admits them.
* **One strict edge, $2r>s$.** This includes absent lag five and is
  already in GF-748. Use $\rho^2=\pi_7^s$ and multiply by $\rho^4$.
  The face is $Z^4(1+cZ^2)$, the unit equation $4+6cZ^2=0$, the scaled
  value $Z^4/3$. Replacing $c$ by $(-1)^sc$ leaves the fourth powers
  unchanged. All four leading values coincide and are nonzero.
* **Three active terms, $2r=s$.** Use $\rho=\pi_7^r$ and multiply by
  $\rho^4$. In the residue field put $x=bZ$ and $t=c/b^2$. Up to the
  common factor $b^{-4}$ the function is $F_t$ below and its logarithmic
  derivative is $x^4 D_t$. At the other end replace $x$ by $(-1)^r x$.

~~~math
F_t=x^4(1+x+tx^2),\qquad D_t=4+5x+6tx^2.
~~~

In every case the scaled derivative roots account for the remaining
four critical points with multiplicities, two at each end. For the tie
the following data count both roots of $D_t$ with multiplicity.

| t | Discriminant | Sum of values of F | Product |
|---|---|---|---|
| 1 | 6 | 2 | 5 |
| 2 | 1 | 4 | 0 |
| 3 | 3 | 1 | 6 |
| 4 | 5 | 6 | 2 |
| 5 | 0 | 1 | 2 |
| 6 | 2 | 0 | 6 |

One calculation splits the quadratic over the field of 49 elements with
a square root of $-1$. Independently set $S=5/t$, $P=3/t$,
$p_0=2$, $p_1=S$, $p_l=Sp_{l-1}-Pp_{l-2}$. The sum is
$p_4+p_5+tp_6$, the product $P^4(1+S+P+tp_2+tPS+t^2P^2)$.

The first five rows lack a negative for a nonzero value. In row two the
zero value can only rise in valuation, so it cannot match the negative
of 4. In row five both roots reduce to 4 with value 4, by the counting
rule even if simple lifting fails. In row six the roots are $3,-1$ with
values $1,-1$. All twelve critical points are then simple. Every actual
finite critical fiber contains at most four critical points, and each
outer fiber at most two, since its scaled residue occurs once at each end.
Outer values have valuation $-4r$, so no such fiber meets the units.

**Paired residues are insufficient.** The genuine input

~~~math
(1,2+2\pi_7,2+2\pi_7,-2,1,\pi_7,-7)
~~~

has $M_1=0$, $a_5=-14+15\pi_7$, $a_6=-7$, hence row six, yet
$M_3=440874$. The checker compares signed Laurent multiplication with the
sum of norms of the coefficients of $g^3$. The remaining proof excludes
**every** lift in row six, regardless of the higher coefficients.

## The exceptional tie with primitive monodromy

The lag gcd is one since four and five occur. Let $G$ be the transitive
degree-twelve monodromy group of $A$. Inertia at infinity has two cycles
of length six by the pole orders. We use the
[block and intermediate field correspondence](../../phase103/Lifts/README.md#2-the-small-root-invariant)
over the complex numbers. Primitivity means there is no nontrivial
invariant partition.

**Finite graph lemma.** A primitive group with this cycle shape in degree
twelve is doubly transitive. Otherwise there is a nonempty invariant
undirected graph of degree at most five. Indeed if there is more than
one orbit on unordered pairs, take a smallest one. If there is only one
and ordered pairs of distinct points are not transitive, either ordered
orbit gives a tournament, impossible since its outdegree would be $11/2$.

Number the two cycles separately modulo six in the direction of inertia.
Within each, choose a subset of distances 1, 2, 3. Between them choose
a subset of the six offsets. This describes every invariant graph for
that permutation, without quotienting by relabeling. Internal distances
have weights 2, 2, 1. Require equal internal degrees and total degree
from one to five. Color **all** unordered pairs by adjacency and number
of common neighbors. Every nonempty color gives an invariant graph on
the twelve vertices, necessarily connected since otherwise its components
give a nontrivial invariant partition.

The [finite certificate](check.py) finds 7, 25, 63, 120, 168 graphs by
increasing degree. It independently forms the twelve orbits on the 66
pairs and filters all unions by actual vertex degrees. The graph sets
agree. For each graph, neighborhood intersections and reachability give
the same disconnected colors as matrix squaring and component merging.
Of the 383 graphs, 332 themselves are connected but **none** pass the
color test. This proves the lemma.

**Using exchange directly.** In each real permutation space let $u$ be
the indicator of the small set minus half the all-ones vector. For a
permutation $\sigma$ in that action,

~~~math
\langle u,\sigma u\rangle=3-k(\sigma).
~~~

Thus the two lists of translates indexed by the joint group have identical
Gram matrices, applying exchange to each quotient of two elements. Sending
each translate to the correspondingly indexed translate gives an
equivariant isometry of their spans, since the squared norm of every
linear combination is preserved.

Both actions are doubly transitive by the lemma, since changing target
sign gives the same permutation group up to identification of fibers.
The stabilizer of a point of the first action fixes a nonzero vector in
the first span. Indeed average $u$ over that stabilizer, retaining the
chosen component $\pm1/2$. Its image is a nonzero sum-zero vector fixed
on the other side. Hence this stabilizer has a proper orbit of size $l$
there. Translate the orbit by the twelve choices of the first point,
keeping repetitions. By double transitivity on the second side the
number of these indexed sets through an ordered distinct pair is
$l(l-1)/11$. Thus $l=1$ or $11$, giving a fixed point in either case.
The two transitive actions are equivalent by the resulting equivariant
map between sets of equal size.

In the common Galois closure the corresponding stabilizers therefore
give isomorphic rational function fields over the target. The source
change is Möbius and preserves the pole pair. Thus either
$A(aY)=-A(Y)$ or $A(a/Y)=-A(Y)$. The former forces $a^4=a^5=-1$.
The latter gives $a^j=-\bar a_j/a_j$ at both lags, whence $a\in K$
by division. It is a unit whose fourth power reduces to $-1$, impossible
in the field of seven elements. This excludes the primitive case.

## The exceptional tie with blocks

If $G$ is imprimitive, the intermediate field gives $A=B(H)$ with both
degrees greater than one. Two poles of $B$ would each have only one
preimage under $H$, at zero and infinity in some order. Sending those
pole values to zero and infinity makes $H$ a scalar times a signed power,
contradicting the lag gcd. More than two poles are impossible. With a
single pole change the intermediate coordinate to make $B$ polynomial.
Then $H$ is Laurent with both pole orders $6/\deg B$, leaving degrees
two, three and six for $B$.

Every finite critical point of $B$ is simple and has a full set of
distinct preimages by $H$, all critical for $A$. Local degrees multiply,
and all finite critical points of $A$ are simple. For degree two this
would put six critical points in a single fiber, exceeding four.

**Degree three.** Each of the two critical points of $B$ has four
preimages, necessarily units by the outer fiber bound. Subtract the
first critical point from $H$ and scale to make its leading coefficient
one, adjusting $B$ accordingly. Then

~~~math
H(Y)=Y^{-2}\prod_{\nu=1}^4(Y-z_\nu)
~~~

where the $z_\nu$ are those four unit preimages. In particular the
coefficients are algebraic and integral at our place, even though the
initial decomposition was over the complex numbers. The other critical
point $\beta$ of the new $B$ is also integral by evaluating this $H$
at one of its unit preimages. The leading coefficient of $B$ is now
$a_6$. Consequently

~~~math
YA'(Y)=3a_6 H(Y)(H(Y)-\beta)\,YH'(Y)
~~~

reduces identically to zero, contradicting lag four. This uses the two
distinct critical points of a cubic with simple critical points.

**Degree six.** Here $H=pY+q+s_0/Y$ with $ps_0\ne0$, so
$A(\lambda/Y)=A(Y)$ for $\lambda=s_0/p$. At lags four and five,
$\lambda^j=\bar a_j/a_j$. Thus $\lambda\in K$ is a unit and its fourth
power reduces to 1, so its residue is $1$ or $-1$. With
$Y=\sqrt\lambda Z$ and another affine coordinate change write
$A=B(Z+1/Z)$, with the source scaling understood. The two endpoints
$Z=\pm1$ are critical and both values reduce to 2 since
$\lambda^2$ reduces to 1.

The six reciprocal pairs of a generic fiber are blocks, with one small
and one large root per pair near infinity. The projection to permutations
of the pairs is the monodromy of $B$, since extra regular values can
be avoided. This action is primitive. A decomposition of $B$ would give
a polynomial outer factor of degree two or three, already excluded
(a rational decomposition of a polynomial becomes polynomial by moving
the unique intermediate pole to infinity). At an outer critical point
the reciprocal partner is distinct and has the same value. These two
exhaust that fiber's **critical points** by the bound of two. The inertia
there is a product of two transpositions interchanging two blocks,
fixing all other sheets. Its projection is a transposition. A primitive
group containing a transposition is symmetric, since the graph of
conjugate transpositions is connected by primitivity and its edges
generate the symmetric group. Thus the projection is the full $S_6$.

For clarity, each finite inertia is a product of disjoint transpositions,
one per simple critical point in the fiber. Each endpoint contributes a
flip inside one block. Each ordinary reciprocal pair of critical points
contributes an interchange of two blocks by two transpositions. Indeed
$Z+1/Z$ has local degree two only at the endpoints, where $B$ must be
unramified. Elsewhere over a critical point of $B$ its two local branches
give the two transpositions. Distinct intermediate points over the same
value have disjoint local sheets.

The sign of a block-preserving permutation is $(-1)^k$ for exchange
count $k$, since permuting entire pairs in their small/large ordering
is even and every reversed pair contributes one exchange. Hence endpoint
multiplicity modulo two at a value equals that at its negative by joint
exchange. Both endpoint values reduce to 2 while their negatives reduce
to $-2$, so the two endpoints must have the **same actual value**.

The kernel on blocks contains all even sets of pair flips. At the common
endpoint value inertia flips two pairs, possibly also interchanging two
others, since that fiber has at most four critical points. In the second
case multiply by a conjugate of the outer inertia inducing exactly this
interchange on blocks. Such a conjugate exists by $S_6$ and fixes every
other sheet. The two lifts of an interchange either agree or differ by
flipping both interchanged pairs, as each is an involution. We obtain
a kernel element flipping two or four pairs. Its conjugates realize
every subset of that size. Two four-subsets differing by a single
replacement give any desired double flip by multiplication. Double
flips generate the even subgroup.

Now conjugate each branch loop by a uniform element of the **joint**
group. Each projection is uniform. An endpoint flip always exchanges
one small root. A block interchange exchanges either zero or two.
These outcomes are equiprobable, since after fixing the image blocks
we can multiply the conjugator by a kernel flip on one image block and
a third block. This toggles the relative orientation and preserves the
uniform distribution. No independence between interchanges is needed.
Exchange counts add over disjoint supports.

Sum the expected counts over the distinct finite branch values reducing
to 2. The four unit critical points there give two endpoints and one
ordinary reciprocal pair, totaling **three**. At residue $-2$ the four
points give two ordinary pairs, totaling **two**. Negation bijects the
two sets of values by GF-747. Joint exchange equates each expectation
with the one at the negative value, since the second cover is the first
with the target negated and the small roots identify along a large
semicircle. This contradiction finishes the proof.

## Replay and limits

Run both commands here with Python 3.10 or later. Each must exit zero
with empty standard error and match [expected.txt](expected.txt) byte
for byte.

~~~sh
python3 -I -B check.py
python3 -I -B -O check.py
~~~

The two finite enumerations are exhaustive in the indicated domains.
The extra checks cover both reciprocal signs, every tie, the exact cubic
counterexample, even flips and the stated finite range of edge indices.
The general edge criterion and the global argument are paper proofs.
Cross-model review is not independent human peer review.

For targeted negative tests make one change at a time to a copy of the
checker. Each should fail at the indicated comparison in both modes.

| Change | Detecting comparison |
|---|---|
| Reverse two-digit orders before Cartier extraction | Packed value at order 17 for the cutoff example |
| Force the last cross offset absent, or cap only the offset enumeration at degree four | Equality with the edge-orbit enumeration |
| Report no disconnected colors in the neighborhood test | Color test against matrix components |
| Require every tie to lack negation | Row six over the field of 49 elements |
| Require zero cubic moment when the leading values pair | Exact cubic counterexample |
| Omit the reciprocal sign at the second slope | Direct evaluation for odd s |
| Use only the all-zero flip mask | Orientation histogram |

The next width is seven, or eight progression positions. Even with
reduction at lag four, a single edge ending at seven loses its leading
derivative term. Arbitrary gaps among seven terms and arbitrary wider
lifts with only five minimum-valuation terms are also outside the
width theorem. Compare the [all-gaps result for at most four such terms](../../phase101/TraceSeven/README.md).
For the unchanged number √7 this rules out one more family of formal
trace constructions. It gives no new digit statistic. Passing from a
formal constant term to integer powers without extra exponent collisions
and then to a fixed-base discrepancy bound remains a separate arithmetic
problem. Further width calculations alone would leave that gap intact.
