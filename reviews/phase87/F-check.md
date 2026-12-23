# Phase 87 F · Independent challenge of proper-union reconstruction

**Accept.** An exact degree *d* ≥ 1 polynomial vanishing at zero still needs **2^(*d*+1) − 2** distinct proper queries, and every minimum support is the set of nontrivial unions of a partition into *d*+1 groups. The same count holds for the Phase 86 triangular outputs and for higher pure-power leading forms, using only irrationality of the total of *x*. On a fixed-total hyperplane the degree can drop: the shifted examples cost 6 at degree four and 2 at degree five. Negative weights remain necessary for *d* ≥ 2. No new digit law follows.

Review base `df25a19b9bf5495e5684eb766ed42c0abd13fd7c`, tree `c772c86368b0fd638b86408f51f7eb9ca1b67334`. The reconstruction blobs at that pin, at integrated `ae1dfc4af37d8b60a07ec2a5d40c6e1e3547ea4e`, and at the sibling classification `e155caf3775af19505c36b7718bda4eaf050e337` are identical: subtree `edac3cab3b0ce8616ee05f5f007f9efcd5ee0abd`. I read [the note](../../notes/phase87/Reconstruction/README.md), [the checker](../../notes/phase87/Reconstruction/checker.py), [Phase 86 Endpoints §5](../../notes/phase86/Endpoints/README.md), [the E recheck](../phase86/E-recheck-1.md) and dispatch F. **Paper proof.** Finite checks establish only their stated instances. Cross-model review is not independent human peer review.

## Formal criterion and arbitrary menus

Let *f* have exact degree *d* ≥ 1 and *f*(0) = 0. After specializing *X*ᵢ = *t*ᵢ *u* along a direction *u* at which the degree-*d* homogeneous part of *f* is nonzero, a degree-*d* monomial supported on exactly *A* exists precisely when 1 ≤ |*A*| ≤ *d*. Its coefficient isolates the Boolean moment *m*ᵥ(*A*). Conversely every monomial in the expansion of *f*(∑*X*ᵢ) uses a nonempty set of at most *d* atoms, so the moment conditions through degree *d* are also sufficient. The same direction test at each homogeneous degree gives the menu form

~~~math
\deg\Bigl(\sum_{S\supseteq A} P_S - F\Bigr) < |A|.
~~~

A degree-adapted basis then yields one moment condition per entry through its own degree. Independent leading forms such as *x*ᵈ and *y*ᵈ can share one minimum support. A scalar combination that cancels a leading form, as with *x*³+*y* and *x*³, can drop degree. The hypotheses are sharp: a nonzero constant needs the extra mass equation ∑*v*ₛ = 1; products of answers recover any polynomial from one complementary pair; in characteristic *p* the *p*th power is additive; equal atoms recover a scaled total from one singleton.

The Phase 86 support induction already gives 2^(*d*+1) vertices for a nonzero weight annihilating squarefree moments through *d*, including abelian-group values. I re-derived the equality shape in characteristic zero. At support 2^(*d*+1) a witnessing set of *d*+1 bits has nonzero full moment, the projected weight is the alternating parity weight, and each fibre has size one. For a remaining bit *g*, the test of *g* against a Walsh character of order at least two has degree at most *d*, so those Walsh coefficients vanish. The identity *g*² = *g* then forbids two nonzero slopes. The two endpoints exclude constants and complements, so the remaining bits copy the witnessing bits. Inclusion–exclusion on *d*+1 groups attains the bound, with weights (−1)^(*d*+1−|*B*|+1). For *d* ≥ 2, equal singleton and pair moments forbid nonnegative mass on any set that separates two atoms. For *d* = 1 a complementary pair is already minimal and may be positive.

The uncentered count 2^(*d*+1) − 1 is the same support bound without a balancing mass at the empty vertex. The displayed construction, adjoining one constant-ones group, attained it for *d* = 1, 2, 3 in an independent expansion.

## Fixed totals, integer lattices and lifting

On ∑*X*ᵢ = *C* the pair residual *H*ₜ = *P*ₜ + *R Q*ₜ reduces constancy to the moment conditions (4) of the note. The scalar

~~~math
s=\min_{Q\in\mathcal D,\ P\in V}\deg(P+RQ)
~~~

is independent of the atoms. The upper construction on *s*+1 non-root groups uses 2^(*s*+2) − 2 queries. For the matching lower bound, a residual of degree *j* ≥ *s*+1 produces a balanced scalar annihilator through degree *j*, hence at least 2^(*j*+1) occupied pairs. The classes of *Q*ₜ modulo the cancellable subspace *M* then give at least 2^(*s*+1) − 1 nonzero pairs after balancing, and each pair needs both queries. Equality reduces to the uncentered cube classification, with constant-zero bits joining the root group.

For a single output of degree *d* with *f*(*C*) ≠ 0 one has *s* = deg(*f*(*C*−*x*) − *f*(*C*) − (−1)ᵈ *f*(*x*)). Homogeneous *f* with *f*(*C*) ≠ 0 keeps *s* = *d*−1 for *d* ≥ 2, and the linear residual vanishes. I checked the univariate residuals of *x*ᵈ at total 2 for *d* ≤ 6. The lattice example is genuine: with menu *x*² and 3*x*, a rational pair can mark the root quadratic coefficient, while 3(*a*−*b*) = 2 is impossible in integers because the left side is divisible by 3.

The lifting criterion 2*g* + ∂_C *h* ∉ *W*_{*j*−1} is the exact obstruction to lowering deg(*P* + *R q*) below *j*−1. For a pure leading form *a x*ʲ the derivative contributes *j a L x*^{j−1}. Rational lower terms cannot cancel that monomial when *L* is irrational. The same holds for two independent leading forms *x*ʲ and *y*ʲ. The shifted output *B*₄ = *z*₄ + (*x*−1)⁴ − 1 cancels 2*g* + ∂_C *h* at total *x* = 2, so the criterion fails and the cost drops. *B*₅ is recovered by one complementary pair. These marks are formal coefficients of fresh variables; they do not identify numerically equal totals.

I checked [Hermite–Lindemann, corollary `transcendental-Ln`](https://isa-afp.org/browser_info/current/AFP/Hermite_Lindemann/outline.pdf) in the AFP outline: the logarithm of an algebraic number other than 0 or 1 is transcendental, hence ln 2 is irrational. That is the only arithmetic input used for the triangular costs.

## Counts, equality cases and restricted queries

The formal costs for *d* = 1, 2, 3, 4, 5 are 2, 6, 14, 30, 62. Insufficient atom counts *n* ≤ *d* leave the target outside the span of the proper queries. At *n* = *d*+1 the moment matrix of the 2^(*d*+1) − 2 proper queries has full rank, so the signed row is unique. On four atoms the minimum supports for *d* = 1 and *d* = 2 are exactly the partitions into 2 and 3 groups: 7 and 6 winners. On five atoms and degree two, no support of size less than 6 works, while a 3-partition attains 6.

On the original triangular hyperplane with an irrational total of *x*, independent expansion recovered the submitted ranks 1, 7, 25, 71, 181 and the deletion failures. Exhaustive search gave costs 2, 6 and 14 for degrees 1, 2 and 3. For degrees 4 and 5, four and five atoms remain impossible, five and six atoms admit the full family, and inclusion–exclusion attains 30 and 62; deleting one inclusion–exclusion query fails at the threshold.

The low-cost counterexamples survived an independent search. With total *x* = 2, *B*₄ is impossible on two atoms and costs 6 on three and four atoms; the four-atom minimizers are exactly the six partitions into three groups. *B*₅ costs 2, with 1, 3 and 7 complementary-pair minimizers on two, three and four atoms. Size caps *b* = *d* have the stated unique weights and costs 15, 41 and 98 for (*n*,*d*) = (5,2), (6,3), (7,4). The first open case remains an intermediate cap, beginning with degree two and cap three.

## Prior art

[Ghorbani–Kamali–Khosrovshahi–Krotov, Lemmas 2–4](https://arxiv.org/pdf/1810.02296) identify binary unitrades with Reed–Muller codes and give the minimum trade volume and disjoint-factor shape. [Krotov, Proposition 1](https://arxiv.org/pdf/1811.00015) splits an affine support into a trade precisely when it is a translate of a span of disjoint blocks. [Valyuzhenich, Theorems 1 and 2](https://arxiv.org/pdf/2303.10995) already classify real functions of minimum support in a consecutive Walsh range; the reconstruction weights occupy levels *d*+1 through *n*. [Thomas, Theorem 1](https://arxiv.org/pdf/1309.1275) recovers a symmetric multilinear form by finite differences on the diagonal. The note correctly treats the cube classification as known combinatorics and claims only the reconstruction application, the fixed-total minimization and the lifting test. The all-degree support induction and the thresholds 2, 6, 14 remain Phase 86 results.

## Finite certificate and Hail replay

LF SHA-256 of the pinned blobs, in order `README.md`, `checker.py`, `expected.txt`, is

~~~text
55dcc28479ba839544c765b5996ef16caac6c048ce0fe09518e6fbc8f0890be7
1a2d6bf1895ab964733305d8308eb1ad6ec0e590e1c0919ce4c8c47b44ad644e
e41ece5818648f18d5909830b27228c8fe380d24406ba18a7eca194e31b7b061
~~~

The checker raises `ValueError` on failure, so optimization does not disable the tests. It uses integer elimination over **Q**. I compared those ranks with independent rational Gaussian elimination at the formal thresholds. A Windows working tree may store CRLF copies; the replay used the git blobs.

~~~sh
pin=df25a19b9bf5495e5684eb766ed42c0abd13fd7c
d=$(mktemp -d)
for f in README.md checker.py expected.txt; do git show "$pin:notes/phase87/Reconstruction/$f" > "$d/$f"; done
cd "$d" && sha256sum README.md checker.py expected.txt
python3 -I -B checker.py > normal && cmp normal expected.txt
python3 -I -B -O checker.py > optimized && cmp optimized expected.txt
~~~

**Hail replay passed.** Linux 7.0.0-43-generic, Python 3.14.4. After transferring the exact git bytes, both commands exited 0 and both outputs matched `expected.txt` byte for byte. Independent ordinary and optimized runs reproduced inclusion–exclusion through degree 6, formal ranks through *n* = *d*+2, the four-atom extremizers, the uncentered constructions, the size-cap weights, the negative-weight obstruction on three atoms, the original hyperplane costs 2, 6, 14, 30 and 62 in the ranges above, and the low-cost counts 6 and 2.

## Practical fixes

None of these changes the theorems.

- **P1 · lattice certificate.** The note says that a residue check tests the integer obstruction. Lines 172–173 of `checker.py` only test *a*, *b* ∈ {0,1,2}. Replace that sample by the congruence 3(*a*−*b*)−2 ≡ 1 (mod 3), or else weaken the sentence to a finite sample.
- **P2 · replay bytes.** Compare `expected.txt` with the LF git blob. A CRLF working-tree copy differs at the first newline and is not a mathematical failure.

The submitted checker does not itself search the original degree-four and degree-five hyperplane minima, the uncentered constructions, or negative weights. Those finite claims were rechecked independently above. The remaining open step is the minimum for intermediate size caps.
