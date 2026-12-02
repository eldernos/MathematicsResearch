# Bounded inverse search for logarithms and π

Phase 38, Wave I, tracks B3–B6, C3–C6 and F1–F2. Base commit
780f4fb. Cross-provider AI review is not independent human peer review.

**Paper proof.** Every rational first-order base-16 eight-slot representation
of π is the BBP vector plus a rational multiple of one explicit zero vector.
Even with a rational constant term, at least two of the four odd residue
classes modulo 8 retain every sufficiently large prime in their native top
band. Exactly two coefficient vectors attain the minimum, and they retain
complementary classes. A separate entropy bound applies to the actual
infinite remainders of the jointly normal ray decompositions.

## 1. Exact search through positive rational logarithms

**Paper proof.** Let \(V_P(a)=(v_p(a))_{p\in P}\), where \(P\) contains
the prime support of all positive rational arguments. For rational \(q_i\),

$$
\ln a=\sum_i q_i\ln a_i
\quad\Longleftrightarrow\quad
V_P(a)=\sum_i q_i V_P(a_i).
$$

Clear denominators, exponentiate, and apply unique factorization in the
positive rationals. A rational additive constant must be zero by
Hermite–Lindemann, since its exponential would have an algebraic positive
integer power. Products, powers and reciprocals of rational atoms follow
the same rule.

Write \(\mathcal H_H=\{a/b:\ |a|\le H,\ 1\le b\le H,\ a,b\in\mathbb Z\}\).
Take finitely many atoms, for example \(1\pm b^{-k}\) at fixed radix \(b\)
and \(1\le k\le r\). To find all solutions of height at most \(H\) and
support at most \(m\), row-reduce over \(\mathbb Q\). Enumerate up to
\(m\) nonzero entries in free columns from \(\mathcal H_H\), solve for
the pivot entries, then enforce height and support on the full vector.
In the forward direction the target supplies \(V_P(a)\). In the reverse
direction the product of the powered atoms, after clearing coefficient
denominators, supplies the exact signature. An output support
\(P_0\subseteq P\) is imposed by zero coordinates outside \(P_0\), so atoms
carrying outside primes can cancel. Modular tests after clearing
denominators can reject candidates, with the rational system deciding
acceptance. Taylor's \(-\ln(1-z)=\sum_{n\ge1}z^n/n\) at \(z=\mp b^{-k}\)
provides the series rewrite in both directions.

**Finite certificate.** At \(b=2,r=4,H=2,m=3\) the respective counts
for \(\ln2,\ln3,\ln5,\ln10,\ln11\) are \(13,9,3,0,0\). The coordinate
at 11 alone excludes the last target. The minimum height for \(\ln10\)
at \(m\le3\) is 3, attained by \(3\ln2+\ln(5/4)\), where
\(\ln2=-\ln(1-1/2)\). The replay compares the linear system against
direct rational products with integer exponents for every candidate.

**Paper proof.** For an unbounded cyclotomic exclusion take only the
plus family \(A_j=1+2^{-2^j}=\Phi_{2^{j+1}}(2)/2^{2^j}\), \(j\ge0\).
Its odd numerators \(F_j=2^{2^j}+1\) are pairwise coprime because
\(F_j=2+\prod_{i<j}F_i\). In a finite signed log combination with
target support contained in \(\{2,3,5\}\), every term at \(j\ge2\)
must vanish by taking the valuation at a prime of \(F_j\).
The exponents at 3 and 5 then determine the exponent at 2.
Thus \(\lambda_2\ln2+\lambda_3\ln3+\lambda_5\ln5\) with rational
\(\lambda_i\) lies in the rational-affine class exactly when
\(\lambda_2+\lambda_3+2\lambda_5=0\). This excludes all four target
logarithms at arbitrary height and summand count. The class comprises
logs of these evaluated rational factors. The minus factor \(1-1/2\)
removes the constraint.

## 2. Complete first-order search at the hexadecimal clock

**Paper proof.** Define the value of a rational slot vector \(a\) by

$$
C_s(a)=\sum_{n\ge0}16^{-n}\sum_{j=1}^{8}\frac{a_j}{(8n+j)^s}.
$$

Put \(\theta=\arctan(1/2)\), \(\psi=\arctan(1/\sqrt2)\),
\(t=1/\sqrt2\), \(z=(1+i)/2\) and
\(O(w)=\operatorname{Li}_1(w)-\operatorname{Li}_1(w^2)/2\).
The following eight values have coefficient vectors forming a basis of
\(\mathbb Q^8\) in \(C_1\).

1. \(\operatorname{Li}_1(1/2)=\ln2\).
2. \(\operatorname{Li}_1(-1/2)=\ln2-\ln3\).
3. \(\Re\operatorname{Li}_1(i/2)=\ln2-\tfrac12\ln5\).
4. \(\Im\operatorname{Li}_1(i/2)=\theta\).
5. \(\Re O(z)=\tfrac14\ln5\).
6. \(\Im O(z)=\tfrac14\pi-\tfrac12\theta\).
7. \(O(t)/t=\sqrt2\ln(1+\sqrt2)\).
8. \(\Im O(it)/t=\sqrt2\,\psi\).

For the first four vectors use the appropriate real or imaginary parts
of \(2w^k\) at slots \(j=2k\), \(1\le k\le4\). For the next two take the
real and imaginary parts of \(z^j\) at odd \(j\). The last two have odd
entries \(2^{-(j-1)/2}\) and \((-1)^{(j-1)/2}2^{-(j-1)/2}\).
All other entries are zero. These formulas group powers with
\(z^8=t^8=(it)^8=1/16\) and \((\pm1/2)^4=(i/2)^4=1/16\).
Evaluation uses \(\operatorname{Li}_1(w)=-\log(1-w)\) on the open disk
with the principal branch and \(z^2=i/2\). The first four span the even
slots by the sign and real/imaginary filters modulo 4. On odd slots
multiply row \(j\) by \(2^{(j-1)/2}\). Up to a factor \(1/2\) on the
Gaussian columns, the columns are
\((+,-,-,+),(+,+,-,-),(+,+,+,+),(+,-,+,-)\), hence independent.

The seven values \(\ln2,\ln3,\ln5,\theta,\pi,\sqrt2\ln(1+\sqrt2),
\sqrt2\psi\) are rationally independent together with 1. First show
rational independence of the four real logs of \(2,3,5,1+\sqrt2\)
and the three imaginary logs \(2i\theta,i\pi,2i\psi\). The real and
imaginary parts of a rational relation separate. For the real relation
clear denominators, exponentiate and take the absolute field norm in
\(\mathbb Q(\sqrt2)\). The unit has absolute norm 1, so unique
factorization forces the rational-prime exponents to vanish. The
unit exponent then vanishes. For the imaginary relation exponentiation
gives a product of powers of \((2+i)/(2-i)\), \(-1\), and
\((\sqrt2+i)/(\sqrt2-i)\) equal to 1. Conjugation
\(\sqrt2\mapsto-\sqrt2\) fixing \(i\) inverts the last ratio and fixes
the first two. Divide the conjugate relation from the original. The
last ratio has trace \(2/3\), and therefore cannot be a root of unity
since its sum with its inverse would be an algebraic integer. Its
exponent vanishes. The first ratio has the same obstruction with trace
\(6/5\). The remaining linear relation in \(i\pi\) has zero coefficient.
Baker's theorem gives independence of 1 and the seven logs over the
algebraic numbers and allows the indicated algebraic rescalings.
[Baker's linear independence theorem](https://doi.org/10.1112/S0025579300003971)

Consequently the value map \(C_1:\mathbb Q^8\to\mathbb R\) has kernel
\(\mathbb Q K\) with \(K=(-8,8,4,8,2,2,-1,0)\), the vector of
\(8\operatorname{Li}_1(1/2)-8\Re\operatorname{Li}_1(i/2)-16\Re O(z)\).
Let \(A=(4,0,0,-2,-1,-1,0,0)\). The vector of
\(4\Im\operatorname{Li}_1(z)=\pi\) is \(A+K/4\).
This recovers the BBP value and its known zero identity. Completeness
holds for the entire rational clock, including rational offsets.
The same map gives complete fibers for the four logs and \(\theta\)
by the first four basis vectors. In particular, the even-slot
subspace contains all four logs and \(\theta\) and excludes π.
[Bailey, Borwein and Plouffe, formulas (1.2) and (1.5)](https://doi.org/10.1090/S0025-5718-97-00856-9)

**Finite certificate.** At \(H=8,m=7\), the complete counts for
\(0,\ln2,\ln3,\ln5,\ln10,\theta,\pi\) are \(25,2,17,17,2,15,15\).
The script checks the eight basis decompositions by row reduction and
independently intersects each affine line with the box by using its
first slot to recover the line parameter.

## 3. Prime cancellation and the other π clocks

**Paper proof.** Allow an arbitrary finite order bound \(S\) on the same
clock, with rational coefficients \(a_{j,s}\). Let \(4N<p\le8N\) be
prime and coprime to the coefficient denominators. In the first \(N\)
rows exactly one denominator site is divisible by \(p\), namely
\(8k+j=p\). If \(s_*=\max\{s:a_{j,s}\ne0\}\), the \(p\)-valuation of the
prefix is \(-s_*\) for all sufficiently large such primes. Multiply by
\(p^{s_*}\) and reduce modulo \(p\). The residue is \(16^{-k}a_{j,s_*}\).
An empty slot gives a \(p\)-integral prefix. Fixed rational offsets,
nonzero rational scaling and radix shifts preserve the depth for large
\(p\). This classifies the top-band pole depth for specified mixed orders.

The odd entries of \(A+hK\), in order \(1,3,5,7\), are
\((4-8h,4h,-1+2h,-h)\). At \(h=0\) classes \(1,5\) survive.
At \(h=1/2\) classes \(3,7\) survive and the vector is
\((0,4,2,2,0,0,-1/2,0)\). Every other \(h\) retains all four classes.
By the prime number theorem in progressions modulo 8, every retained
class contributes \(N+o(N)\) to the log of the odd denominator
in this band. The minimum is \(2N+o(N)\). In particular every
order-one rational representation of π in this clock violates the
fixed-prime support condition on native prefixes. Optimizing over
the entire exact fiber includes adding any rational zero identity
to the SY-08 BBP coefficient array.

More generally take any nonzero rational slot array of positive
orders on period \(L\), with nonzero rational radix weight. Let
\(j_0\) be its least nonzero slot and \(s_0\) its highest order there.
For \(p\equiv1\bmod L\) in \((LN/(j_0+1),LN/j_0]\), the only
active site divisible by \(p\) is \(j_0p\). All earlier multiples
are in zero slots and \(p^2>LN\) eventually. The order-\(s_0\)
term survives for large primes away from the coefficient and weight
support. The liminf of the log of the reduced denominator per row
is at least \(s_0 L/(\varphi(L)j_0(j_0+1))\). This gives a
fixed-support obstruction for all nonzero arrays in this class
independently of their values.

**Paper proof.** The Gaussian products
\((2+i)(3+i)=5+5i\), \((2+i)^2(7-i)=25+25i\) and
\((5+i)^4(239-i)\in(1+i)\mathbb R_{>0}\) give, respectively,
\(\pi/4=\theta+\arctan(1/3)=2\theta-\arctan(1/7)
=4\arctan(1/5)-\arctan(1/239)\).
The bounds \(u-u^3/3<\arctan u<u\) put the angles in
\((0,1)\subset(0,\pi/2)\), fixing the branch.

For Bellard's weight \(-1/1024\), use the imaginary powers of
\((1+i)/8\) in four slots and \(i/2\) in ten slots to obtain
\(\arctan(1/7)\) and \(\arctan(1/2)\). With respective multipliers
\(-256\) and \(512\), add \(128\arctan(1/32)\) to the four-slot
vector and subtract it from the ten-slot vector. This shared series
has coefficient 8 at \(4n+2\) and coefficient 20 at \(10n+5\).
The resulting combined rows divided by 64 are Bellard's formula.
This explicitly cancels a contribution across two denominator
strides on the same signed clock.
[Bellard's original derivation](https://bellard.org/pi/pi_bin/pi_bin.html)

**Finite certificate.** The replay checks the Gaussian vectors,
the angle inequalities and 2,196 unique-site congruences for orders
1–3 on three fixed slot arrays.

## 4. Higher polylogarithms and formal equality

**Paper proof.** Averaging over the \(h\)-th roots of unity retains
indices divisible by \(h\). On \(\operatorname{Li}_s(w)\) the result
is \(h^{-s}\operatorname{Li}_s(w^h)\). The powers \(2^{-1},2^{-2},
2^{-3},2^{-6}\) thus share a base-64 clock with period 6 in the
unfiltered index. The BBP ladder for \(\pi^2\) has coefficients
\((36,-36,-12,6)\) in these four dilogarithms. Subtracting six
times the ladder for \(\ln^2 2\), whose coefficients are
\((4,-6,-2,1)\), gives \(\pi^2-6\ln^2 2=12\operatorname{Li}_2(1/2)\).
The hexadecimal formula also gives \(\pi^2=C_2(-2K)\). The
order-one zero vector becomes a nonzero value at order two.
Adding a first-order zero identity leaves the order-two poles
at the active odd slots of this particular second-order formula.
[BBP, formulas (2.3)–(2.7) and the following hexadecimal ladder](https://doi.org/10.1090/S0025-5718-97-00856-9)

The two cubic ladder vectors \((36,-18,-4,1)\) and \((-24,18,4,-1)\)
in the same four arguments evaluate to
\(\tfrac{35}{2}\zeta(3)-\pi^2\ln2\) and \(2\ln^3 2-7\zeta(3)\).
They generate the third published vector with weights 2 and 5.
Their sum leaves \(12\operatorname{Li}_3(1/2)\). The two product
coordinates \(\pi^2\ln2,\ln^3 2\) have rank 2 in this two-generator
certificate space, so simultaneous formal cancellation forces both
weights to vanish. Substituting the quadratic ladder yields

$$
\zeta(3)=\frac87\left(L_3+L_1 L_2+\frac13L_1^3\right),
\qquad L_s=\operatorname{Li}_s(1/2).
$$

This is a polynomial synthesis on the hexadecimal clock.
For each \(L_s\), group the four terms from \(4n+1\) through
\(4n+4\) and embed them at even slots with a numerator multiplier
\(2^s\). No joint normality input for these products is used.
[BBP, formulas (2.8)–(2.10)](https://doi.org/10.1090/S0025-5718-97-00856-9)

Broadhurst already gives a pure order-three clock for \(672\zeta(3)\)
with period 24, weight \(1/4096\) and integer numerators at slots
1 through 23. GF-50 uses this formula. The coefficient of each
reduced residue class modulo 24 is a signed power of 2.
The unique-site argument gives pole depth 3 at every sufficiently
large \(p\) in \((12N,24N]\) for this representation. The replay
checks those coefficient units and compares an enclosure from the
published formula with an Apéry enclosure. Regrouping three
hexadecimal rows gives this same clock for the order-one and
order-two arrays, with slot \(j+8v\) receiving
coefficient \(16^{-v}a_j\) for \(0\le v<3\).
[Broadhurst's pure cubic ladder](https://arxiv.org/abs/math/9803067) ·
[Repository treatment of its cubic poles](../phase26/arithmetic-hankel-determinants.md)

**Paper proof.** A separate finite equality test decides formal
identities. Use atoms \(T^u\sum_{n\ge0}\rho^nT^n/(Ln+j)^s\) with
fixed nonzero rational \(\rho\), \(0\le u\le d\), \(1\le s\le S\)
and slots \(j\) in a subset \(J\) of \(\{1,\ldots,L\}\).
For \(n\ge d\), divide the coefficient at \(T^n\) by \(\rho^n\).
Then a common denominator has degree \(D=(d+1)|J|S\),
and the resulting numerator has degree at most \(D-1\).
The poles are outside \(n\ge d\). Comparing the \(d\) initial
coefficients and \(D\) further coefficients thus decides equality,
including polynomial-multiplied finite sums of the generating
functions. Even and odd row indices yield two new clocks with
weight \(\rho^2\), their slots translated by 0 and \(L\) and their
numerators multiplied by 1 and \(\rho\). The two formal pieces
reassemble as \(F_0(T^2)+TF_1(T^2)\). One can preserve the parity
lanes or compare the regrouped block sequences. A finite depth
\(r\) gives at most \(2^r\) lanes.

**Finite certificate.** Start at \(L=8,\rho=1/16\) with slots
1 and 8, orders 1–3 and depth \(r=2\). The dictionary at period
32 and weight \(16^{-4}\) contains the lifted union and each
of its two original parity subsets for every original slot and
order and the shifts \(u=0,1\). The target is the unshifted lifted
union at slot 1, order 1. At \(H=1,m=2\), a 49-coefficient
comparison finds exactly two vectors, the union and the sum of
its two parity subsets. The replay checks the rank of the separate
parity columns and finds a nonzero first formal coefficient for
\(K\). Its zero value from §2 witnesses the difference between
formal equality and specialized equality.

**Open.** The formal test leaves open exact value equality for
arbitrary higher-order hexadecimal arrays at specialization.
In particular the search does not decide whether \(\zeta(3)\) has
a pure order-three representation with eight slots and weight \(1/16\).

## 5. Sparse-template exclusion and reverse search

**Paper proof.** At base \(b\ge2\) and clock \(c\ge2\), consider a
finite tuple of series whose insertion sites are \(uc^n\) for
positive integers \(u\), allowing fixed integer offsets. At index
\(n\) require bounded coefficients with denominators dividing
\(D_0E^n\) for fixed positive integers \(D_0,E\). For example
\(T_u=\sum_{n\ge1}c^{-n}b^{-uc^n}\) is a Stoneham number in
radix \(b^u\), normal in base \(b\) when \(\gcd(b,c)=1\).
Reduce duplicate clocks \(u c^\mathbb Z\) to phases
\(1\le x_1<\cdots<x_k<c\). Let \(G\) be the maximum cyclic
ratio \(x_{i+1}/x_i\) with \(x_{k+1}=cx_1\).
If \(X\) is an irrational value of a rational polynomial of
total degree \(d\ge1\) in these series, then

$$
\mu(X)\ \ge\ G/d .
$$

Truncate all coordinates at the earlier site \(U\) of repeated
maximal gaps, with \(O(1)\) adjustments for the offsets. The
coordinates have a common denominator at most
\(b^U\exp(O(\log U))\), since the last index on each fixed clock
is \(O(\log U)\). The polynomial of these truncations has
denominator at most \(b^{dU}\exp(O(\log U))\). The tail error
is \(O(b^{-GU+O(1)})\) by a geometric tail estimate and a
polynomial Lipschitz bound on the bounded coordinate box.
The reduced denominators tend to infinity because the limit is
irrational. For every \(\nu<G/d\) this proves infinitely many
approximants with error \(<q^{-\nu}\). Effective cancellations
can remove phases. For example \(T_{cu}=cT_u-b^{-cu}\), so
stripping powers of \(c\) and combining proportional atoms
is an exact reverse rewrite.

For a finite union of distinct clocks \(c_i\), including affine
insertion schedules such as \((u_ic_i^n-a_i)/L\) with integral
sites, the count through \(U\) is at most
\(\sum_i(\log U)/\log c_i+O(1)\). If all sufficiently late gap
ratios were less than \(g<\exp((\sum_i1/\log c_i)^{-1})\),
the count would be at least \((\log U)/\log g+O(1)\), a contradiction.
The same truncation argument gives
\(\mu(X)\ge d^{-1}\exp((\sum_i1/\log c_i)^{-1})\).
A sufficient integral test for \(\mu(X)\ge g/d\) with \(m\)
clocks and integer \(g>1\) is \(c_i\ge g^m\) for every \(i\).
This covers finite mixtures of the distinct-prime SY-08 rays.
With a single common clock the cyclic ratios multiply to \(c\),
so \(c\ge(dM)^m\) suffices to exclude targets known to have
\(\mu<M\) using at most \(m\) phases. These tests allow arbitrary
signs and require no normality theorem for the polynomial.

Use the published strict upper cutoffs \(4,6,8,6,6\) for \(\ln2,\ln3,
\pi,\pi^2,\zeta(3)\), respectively. For example \(b=2,c=37\),
phases 1 and 2, and degree at most 2 give \(G=37/2\) and exclude
all five targets. This includes rational affine changes of the
outputs. Finite irrationality exponents for rational logarithms
give the same conclusion for \(\ln5,\ln10\) when \(G/d\) is large
enough for that target. A published bound below 12 applies to
\(\theta\). The cutoffs need only the cited estimates.
[Marcovecchio on \(\ln2\)](https://ricerca.unich.it/handle/11564/648605?mode=complete) ·
[Wu and Wang on \(\ln3\)](https://doi.org/10.1016/j.jnt.2014.03.007) ·
[Zeilberger and Zudilin on π](https://arxiv.org/abs/1912.06345) ·
[Zudilin on \(\pi^2\)](https://arxiv.org/abs/1310.1526) ·
[Rhin and Viola on \(\zeta(3)\)](https://www.math.ru.nl/~zudilin/zw/Rhin-Viola_AA_2001.pdf) ·
[Mahler on rational logarithms](https://ems.press/books/dms/252/4972) ·
[Bashmakova and Salikhov on \(\theta\)](https://www.mathnet.ru/rus/cheb836)

For a reverse search on a superlacunary clock use \(e_n=4n!\) and

$$
Y_{b,p,s}=\sum_{n\ge1}b^{-e_n}p^{-s v_p(n)},\qquad
D_b=\sum_{n\ge1}b^{-e_n}.
$$

Take \(b\in\{2,4\}\), \(p\in\{3,5\}\), \(s\in\{1,2\}\).
SY-17 proves that every nonconstant rational polynomial \(P(Y)\)
is normal, since \(e_n\) is a factorial schedule of multiples of
\(\operatorname{ord}_p(b)\). Its valuation hypothesis follows from
\(v_p(b^{4n!}-1)=v_p(b^4-1)+v_p(n!)\) for the indicated odd primes.
In every fixed aligned block length,
the fraction of nonzero blocks of \(D_b\) tends to zero since the
ones have zero density. Its strong finite-state dimension is zero.
The block entropy comparison in §7 implies that \(P(Y)+qD_b\)
is normal for nonconstant \(P\). Rational multiples of \(D_b\)
have the same two dimensions by rational arithmetic invariance.
If \(P\) is constant and \(q\ne0\) the output is irrational
and nonnormal, since \(D_b\) has infinitely many ones with
unbounded gaps. If \(P\) is constant and \(q=0\) it is rational
and nonnormal. These guarantees use the theorem for the polynomial
of a single generator and a deterministic translation.
[SY-17 and factorial polynomials](../phase18/algebra.md) ·
[Rational invariance of both dimensions](https://arxiv.org/abs/cs/0602032)

Simultaneous truncation after \(n\) terms at any fixed polynomial
degree gives denominator \(b^{O(e_n)}\) and error
\(O(b^{-e_{n+1}})\). Every irrational output is Liouville
because \(e_{n+1}/e_n=n+1\). This excludes the eight irrational
targets with the finite exponents above. The exclusion also holds
for arbitrary finite polynomials in series on this factorial
schedule with uniformly bounded coefficients and coefficient
denominators at most \(E^{O(n)}\) at stage \(n\). Multiplying
all denominators up to stage \(n\) costs only \(O(n^2)\) in
logarithmic height. Normality for other such outputs requires its
own proof.

**Finite certificate.** The geometric pilot checks \(c\in
\{3,5,7,11,17,37\}\), up to two phases from 1–4 before alias
reduction, and degrees 1–2. The 120 schedule/degree boxes give
64, 42, 35, 42 and 42 exclusions against the five strict upper
cutoffs. These totals count the boxes covered by the criterion.

There is a separate complete value comparison on these geometric
boxes, taking \(b\in\{2,4\}\), \(H=1\), total degree at most the
box's degree and at most two nonzero monomials, including the
constant. Each classical Stoneham atom \(T_u\) lies between 0
and \(1/24+2/2^9\) throughout the region. The first contribution
is at most \(1/(3\cdot2^3)\), and the subsequent sites are distinct
integers starting at or beyond 9. Products of degree \(d\) are
bounded by the \(d\)-th power of that common upper bound. Exact
sign-aware intervals separate every candidate from the nine
targets in all 71,712 comparisons. The geometric gap criterion
above covers unrestricted heights in the boxes where it applies.

The factorial reverse search bounds \(P(Y)+qD_b\) by \(d=2,H=2\)
and at most three nonzero coefficients among \(1,Y,Y^2,D_b\).
Four terms and a geometric tail bound suffice for each atom.
For the nine targets, use the positive atanh series at
\((r-1)/(r+1)\) for \(\ln r\), alternating brackets for the
angles and the central-binomial series for \(\zeta(3)\), the
square of the positive π bracket for \(\pi^2\), and the
geometric majorant for \(\operatorname{Li}_2(1/2)\).
The central-binomial alternating terms strictly decrease in
magnitude. All 79,560 candidate–target interval pairs are
strictly separated, including the bounded rational candidates
and the dilogarithm.
[Cohen's account of Apéry's construction](https://www.numdam.org/item/BSMF_1981__109__269_0/)

**Conditional.** The unbounded factorial class excludes
\(\operatorname{Li}_2(1/2)\) if it is irrational with finite
irrationality exponent. The bounded exclusion above is unconditional.
Finite joint normality of the BBP rays supplies no general
closure theorem for products or arbitrary polynomials in those rays.

## 6. Decidability and arithmetic provenance

**Paper proof.** Positive rational logarithms, the first-order
hexadecimal clock and the specified formal coefficient comparison
admit terminating exact equality tests. For two general computable
reals given effective Cauchy codes, unequal values are detected by
dovetailing disjoint enclosures. Equality is co-computably-enumerable
complete even against one fixed normal computable target \(\alpha\).
Given a program \(M\), set

$$
X_M=\alpha+\sum_{n\ge1}b^{-n}{\bf1}_{\{M\text{ first halts at step }n\}}.
$$

The coefficient at \(n\) is decided by finite simulation. There is
at most one pulse, so the error after \(N\) sites is at most
\(b^{-N}\). The sum is either zero or a single radix rational.
Every \(X_M\) is normal in the radix of \(\alpha\) by rational
translation invariance. Equality with \(\alpha\) is equivalent to
nonhalting. The reduction concerns equality under a common normality
promise, whereas BA-02 concerns recognition of normality.

An inverse search certificate passes the arithmetic provenance test
used here if its parameter domain, atom formulas and schedules are
fixed independently of the target's unknown digits, every equality
follows by derivation from those arithmetic definitions, and every
template digit theorem applies directly to its parameters. A verified
tail enclosure provides an independent certificate of inequality
when intervals separate. A digit program \(a_n=\operatorname{digit}_n(x)\)
for the target \(x\), or a weight schedule programmed by reads of the
target's unknown prefixes, fails this test even if those digits are
computable. The halting-pulse family illustrates the need to restrict
atomic evaluation as well as expression size for a uniform algorithm.

## 7. An entropy budget for SY-08 remainders

**Paper proof.** Write \(D(x)=\operatorname{Dim}_{FS,b}(x)\) and
\(d(x)=\dim_{FS,b}(x)\) for the canonical fractional radix expansion.
Suppose \(y_m\) is the sum of the first \(m\) components of a sequence
whose every finite collection is jointly uniform, with nonzero rational
weights allowed. For any real \(x\), put \(z_m=x-y_m\).
Then for every finite set \(I\) of positive indices,

$$
\sum_{m\in I}(1-D(z_m))\le1,\qquad D(z_m)\ge1-d(x).
$$

In particular the deficits sum to at most 1 over the whole sequence
and \(D(z_m)\to1\). These statements take the digit-prefix limit at
each fixed \(m\) before letting \(m\) grow.

View an aligned length-\(\ell\) block as an integer modulo \(b^\ell\).
The block of \(u-v\) is determined by their two blocks and one borrow
bit. Addition uses one carry bit. Thus each output block has empirical
entropy at most the sum of the two marginal block entropies plus
\(\log2\), regardless of dependence. Apply this to \(y_m=x-z_m\)
along a subsequence attaining the lower block entropy of \(x\).
The block entropy of \(y_m\) tends to the uniform maximum.
The aligned-block entropy characterization, with
\(\ell\to\infty\), gives \(1\le d(x)+D(z_m)\).
Applying the inequality for addition in both directions shows that
strong-dimension-zero translations preserve both dimensions.
Lower dimension 1 is equivalent to normality.
[Doty, Lutz and Nandakumar on block entropy and real arithmetic](https://arxiv.org/abs/cs/0602032)

List \(I=\{m_1<\cdots<m_h\}\). The differences
\(y_{m_i}-y_{m_1}\) for \(2\le i\le h\) are jointly uniform.
Every nonzero integer combination has a last participating component
with nonzero coefficient. Weyl's criterion therefore applies in base
\(b\) and in base \(b^\ell\) by scalar normality in power-related
bases. Their tuple of aligned blocks has limiting entropy
\((h-1)\ell\log b\). Those blocks are functions of the \(h\) remainder
blocks and \(h-1\) borrow bits, and hence their entropy is at most the
sum of the \(h\) marginal entropies plus \((h-1)\log2\).
Take prefix limsups, normalize by \(\ell\log b\) and let
\(\ell\to\infty\). It follows that
\(h-1\le\sum_{m\in I}D(z_m)\). The bound is sharp for \(x=y_{m_1}\).
That remainder is zero, and the others are normal finite differences.

In particular this applies to SY-08's BBP rays for π and Taylor rays
for \(\ln2\). It also applies to the residue-preserving rays of
the displayed nonzero pure-order clocks for the four logarithms,
\(\theta\), \(\operatorname{Li}_2(1/2)\), \(\pi^2\) and Broadhurst's
\(\zeta(3)\). For period \(L=8\) or \(24\) choose successively fresh
primes \(p_i\equiv1\bmod L\) larger than all earlier primes and all
initial indices used so far.
Start each ray at the least unused index in an active slot. The
exponents \((r_i p_i^n-a_i)/L\) are integral, the coefficients
are signed rational multiples of \(p_i^{-sn}\), and distinct ray
primes give finite joint uniformity by the SY-08 lemma.
Absolute convergence of the row sum gives the exact total.
Each nonempty finite sum \(y_m\) is normal in its native radix
and therefore in bases 16 and 2.
For every fixed \(\epsilon>0\), at most
\(\lfloor1/\epsilon\rfloor\) of these remainders have strong
dimension at most \(1-\epsilon\).
[SY-08 and the finite compatibility lemma](../phase18/summation.md)

**Paper proof (sketch; mixed-order extension of SY-08; per `R2-Sonnet` F2).** The common period-24 clock gives synchronized finite approximants to the eight-dimensional vector

$$
(\ln2,\ln3,\ln5,\theta,\pi,\operatorname{Li}_2(1/2),\pi^2,\zeta(3)).
$$

Use a single least-unused partition on the union of active slots.
The first five coefficient arrays are independent by §2, the two
order-two arrays are independent because only one has active odd
slots, and the order-three array is nonzero. Lifting preserves
rank because its first eight slots retain the original arrays.
The replay checks rank 8 directly. Let $m_0$ be the finite ray count after which the partition has met every active slot of the lifted arrays (uniform across all combinations). For any nonzero integer combination of the eight coordinates some slot has a nonzero coefficient in some order; on a ray from that slot, for each fixed combination (once $s_*(n_{\max} + v_{p_i}(r)) > v_{p_i}(A)$ so any prime divisibility of the combination coefficient is overcome), the highest nonzero order eventually has the unique deepest $p_i$-pole at the last included index, while lower orders have linearly smaller depth and other rays have bounded $p_i$-denominators. Completing this to a full proof of joint uniformity requires verifying the mixed-order coefficient-growth and real-tail hypotheses of `SmoothOrbit.lean` explicitly; this paragraph is retained as a proof sketch (not promoted as an unconditional joint registry entry), whereas the individual-constant applications above rest directly on SY-08. Including \(\ln10\) as a ninth coordinate imposes \(\ln10=\ln2+\ln5\) on the same truncations, placing their joint orbit law on a proper subtorus. The result concerns fixed finite approximants as the orbit length tends to infinity.

**Conditional.** One strong-dimension-zero remainder would prove
normality of that target by translation. The budget allows at most
one such index per ordering. Existence and the individual dimensions
of these classical remainders are open here. For \(\zeta(3)\)
the application uses Broadhurst's cubic rays directly.

## 8. Relation to the barrier atlas

The BA-01–BA-79 entries and registry families were screened for overlap.
The closest prior results delimit the following contributions.

- BA-03, BA-10, BA-20, BA-43 and BA-65 treat particular prefix rates,
  prime survival, periods or crossing translations. GF-60 already
  relates two kernels using the BBP zero identity. The hexadecimal
  theorem computes the entire first-order value kernel and optimizes
  survival over that kernel. The higher-order bound is for the native
  prefixes of specified slot arrays.
- BA-11 and SY-14 exclude formal identities from finite lacunary
  differential algebras. The value obstruction here applies the
  BA-07/BA-36 approximation method with explicit phase-union gaps,
  exact alias removal, different clocks and polynomial denominator
  inflation.
- BA-08, BA-50–BA-53, BA-58, BA-62 and BA-66 distinguish normality,
  finite observations, regrouping and information. SY-08 gives
  finite joint uniformity. The entropy budget concerns the total
  deficits of the actual nested remainders.
- BA-30, BA-33, BA-41 and BA-79 concern other cyclotomic, reciprocal or
  carry models. The Fermat-factor exclusion concerns the evaluated
  plus family in §1. ST-11, SY-02 and SY-17 give template inputs.
  The reverse search compares bounded polynomial and translated
  values to the targets using those inputs.
- BA-02 gives a digit-oracle normality-recognition obstruction.
  The co-computably-enumerable result here concerns equality inside
  an entirely normal subclass of Cauchy codes.

[Barrier atlas](../../docs/atlas/barriers.toml) ·
[SY registry](../../docs/registry/SY.toml) ·
[ST registry](../../docs/registry/ST.toml)

**Finite certificate.** Run `python3 -B scripts/phase38_search_log_pi_sol.py`.
The script uses exact integers and fractions. The external
transcendence, analytical, Diophantine and normality results, and
the limit arguments in this note, are paper inputs or deductions.
No benchmark status changes follow from this investigation.
