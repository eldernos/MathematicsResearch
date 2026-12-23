# A computable partition with absolutely normal linear combinations

**Kernel-verified.** Bin assigns a natural number λ(*m*) to each positive odd *m*.
For every integer base *b* ≥ 2 and every bounded, nonconstant integer
sequence *c*, the following real is normal in base *b*.

$$
X_c=\sum_{m\ge1,\ m\ {\rm odd}}
    \frac{2c_{\lambda(m)}}{m3^m}.
$$

The Lean program terminates, but its first nontrivial shell is far
beyond a practical run. Every positive odd slot below 3²¹⁶ has label
zero. The first occurrence of label 1 is at 3²¹⁶ or 3²¹⁶ + 2.
The [independent controls](../../../reviews/phase86/A-review.md)
verify this boundary without computing the first large search.

The same λ works simultaneously for every *b* and *c*. In particular *c* need
not be computable. Each label occurs infinitely often. The indicator of
any nonempty proper subset gives an absolutely normal subsum, including
the singleton {0}. **Paper deduction.** The bound on the row gives absolute convergence by
[the Phase 85 majorant](../../../NormalityChecker/Phase85Deterministic.lean),
so grouping by label gives the equivalent expression Σᵢ *cᵢWᵢ*.
Here *Wᵢ* sums the positive terms with label *i*. The precise
[normality predicate](../../../NormalityChecker/Basic.lean) counts
all overlapping occurrences of every fixed digit word, with leading
zeroes allowed.

The [LS-44 paper proof](../../phase85/Efficient/README.md) already proves
this linear conclusion for a more ambitious algorithm. [LS-48](../../phase85/Formal/Deterministic.md)
proved a formal implication for arbitrary labels under a uniform
uncentered prefix hypothesis. The new step is to exhibit a terminating
Lean program and prove that hypothesis for its output, including the
conditional mean. The [almost-sure theorem](../../phase85/Formal/README.md)
plays no role. The nonlinear LS-44 selector and Bin can make different
choices. There is no equality claim.

## What the program computes

The namespace is `NormalityChecker.Phase86Det`. The source files below
are in dependency order and belong to NormalityLogSeries.

* [Tree](../../../NormalityChecker/Phase86DetTree.lean) defines rational
  uniform averages and forecasts on a full finite tree.
* [Bin](../../../NormalityChecker/Phase86DetBin.lean) defines the schedule,
  observations and the infinite function `labels`.
* [Energy](../../../NormalityChecker/Phase86DetEnergy.lean) proves the
  disclosure bound and [Grid](../../../NormalityChecker/Phase86DetGrid.lean)
  proves the counting and interpolation estimates.
* [Mesh](../../../NormalityChecker/Phase86DetMesh.lean) and
  [Mean](../../../NormalityChecker/Phase86DetMean.lean) bound the
  uncentered part for the actual weights and clock.
* [Fourier](../../../NormalityChecker/Phase86DetFourier.lean) and
  [Normal](../../../NormalityChecker/Phase86DetNormal.lean) assemble
  the true truncated characters, every prefix and normality.
* [Controls](../../../NormalityChecker/Phase86DetControls.lean) checks
  the constant row, proper unions and small examples.

Use shell *r* ≥ 0, *N* = 3ʳ, *K* = max(3, ⌊∛*r*⌋), *w* = ⌊*K*/3⌋,
*q* = ⌊*N*/*w*⌋ and *E* = 3*N* − 2(*N* mod *w*).
At *m* = *N* + 2*k*, 0 ≤ *k* < *N*, divide *k* by *w* to obtain
block *j* and position *t*. Each complete block has a permutation
sending labels to positions, so read its inverse at *t*. At *j* = *q*
use label *t*. Shell zero supplies λ(1) = 0. Width one takes the
unique path, including all stages before 216. For any input *m*,
`labels` evaluates through shell ⌊log₃ *m*⌋. Earlier values are
copied exactly. `stable` proves that further iterations preserve them.
Even indices and zero are immaterial. Each sufficiently late first block
contains any given label, as proved in `infinite_label`.

For every *b* from 2 through *K* + 1, every row on the *w* labels with
values in [−*K*,*K*], and every raw endpoint *M* = *jD* for
0 ≤ *j* ≤ 6*K*, take *D* = 1 + ⌊*N*/*K*⌋. Filter 0 ≤ *n* < *M* by
the following tests, using integer logarithms of powers including
equality. Let *s* = ⌊log₃(*bⁿ*)⌋ and *B* = 2⌊(*s*−*r*)/2⌋ on the shell.

$$
N\le s<3N,\qquad N+2K\le B,\qquad u=B+K<E.
$$

These are exactly the LS-48 retained starts at endpoints in its range. The earlier labels
are within the current alphabet by monotonicity. Read the sum through
*u* **inclusive** from the past and current path. Compute the rational
turn *z* = *bⁿXᵤ* and bin ⌊*K*(*z* − ⌊*z*⌋)⌋. This uses floor even
for negative inputs. For every bin *i* let *fₙ* be its indicator.
Take κ = ⌊(*B*−*N*)/2⌋ and designate block

$$
p=\left\lfloor\frac{\kappa+w-K}{w}\right\rfloor.
$$

It lies wholly in (*B*−2*K*,*B*]. The proof `geometry` also gives
its exact reverse interval in the frequency mesh. Define *Yₙ* on full
paths *x* by subtracting the average over replacements of just this
permutation, holding the **other blocks**, including later ones, fixed.

$$
Y_n(x)=f_n(x)-\frac1{w!}\sum_a f_n(x[p\gets a]).
$$

The score for one test is Σₙ *Yₙ*. Reveal complete blocks in increasing
order. Compute each child's forecast by uniform averaging over all
remaining permutations, recomputing the subtracted mean on each leaf.
Minimize the sum of squares of these rational forecasts. Use the first
minimum in lexicographic order of inverse-permutation lists, exactly
the slot order. `pick_spec` proves the tie rule. No real decision
procedure enters the program. This direct implementation explicitly
enumerates completions, up to (*w*!)^(*q*−1) per first child. No
polynomial running time or practical onset follows.

## Proof and constants

**Exposure.** The forecast with *k* hidden blocks averages the *w*!
forecasts with *k*−1 hidden, by the defining recursion. If *p* is
still hidden, commute the finite sums to average over it first. The
average of *Yₙ* is exactly zero, as formalized in `forecast_cancel`.
If the next block starts beyond *u*, changing it does nothing, even
inside the subtracted term. Hence a disclosure at first slot *m* can
change the forecast only if *B*−2*K* < *m* ≤ *B*+*K*. In the lower
straddler all slots stay fixed when we resample *p*. The upper
straddler has a full permutation but the observation reads only its
visible slots. Unlike LS-44 the forecast can still vanish after the
lower cut if the designated permutation has yet to be revealed.

Let α = log₃ *b*. For each affected start one has
*m* + *r* − *K* ≤ ⌊α*n*⌋ < *m* + *r* + 2*K* + 2.
Since α ≥ 1/2, all such starts lie within 8*K* integers of the first,
including repeated ticks. Each forecast lies in [−1,1], so each
summed forecast changes by at most 16*K*. For any test, if the child
values are *zₐ* and their mean is *z*, averaging
*zₐ*² ≤ 2*z zₐ* − *z*² + (16*K*)² adds at most (16*K*)²
to the parent's square. Sum over tests and choose the least energy.
Root forecasts vanish, hence every selected test sum has square at
most *qT*(16*K*)², where

$$
T=K^2(6K+1)(2K+1)^w.
$$

For *K* ≥ 20, `budget` proves *T*(16*K*)²*K*⁴ ≤ 3ʳ directly using
*t* ≤ 3ᵗ, 16 ≤ 3³, *w* ≤ *K* and *K*³ ≤ *r*.
Thus every grid bin has absolute centered count at most *N*/*K*².
The row may change with the shell. In particular any bounded infinite
row restricts to an included test once the height and base fit.

**From bins to characters.** Put *e*(*x*) = exp(2πi*x*).
Use weight *e*(*i*/*K*) for bin *i*. The pointwise error is at most
2π/*K* by integer periodicity and the phase Lipschitz bound.
Centering doubles this to 4π/*K*. There is no further rounding.
The total of the reconstructed centered characters on the grid is
bounded by *K* times the bin estimate, hence *N*/*K*.

**Restoring the mean.** The exact character includes the entire past.
For each full path and each retained start, varying *p* multiplies
the block character by a fixed factor of modulus one. The proof
`change_block` subtracts two inclusive sums and reindexes the terms
that can change by positions in *p*. This proves the factorization
without any assumption of randomness of the realized path.

For a row of height *H* already taking two values on this alphabet,
[finite permutation sampling](../../../NormalityChecker/Phase82ExposureMartingale.lean)
bounds the averaged block character by the error √((2*H*+1)/*w*)
plus the modulus of a single-slot character average at some integer
frequency *d* with 0 < |*d*| ≤ 2*H*. The frequency can depend on the
start. Sum the nonnegative bounds over this fixed frequency set
augmented by 1, to cover the unsafe starts at cost one too. More
precisely, for α*n* ≥ *N* + *r* + 2*K* + 1 in the shell, use

$$
M_d(r,n)=\left|\frac1w\sum_{t=0}^{w-1}
 e\!\left(\frac{2d b^n}{m_t3^{m_t}}\right)\right|,
\qquad m_t=N+2(wp+t).
$$

Set *M*₍d₎ = 1 elsewhere. The sum over frequencies plus the sampling
error is `majorant B H r n`. The identity at real time uses
3<sup>α*n*</sup> = *bⁿ*, even when the tick is repeated. The slot indices
in the [Phase 83 estimate](../../../NormalityChecker/Phase83ShellAssembly.lean)
are the reverse interval beginning at κ + 1 − (*wp* + *w*).
Its right endpoint is at most *K*. We have *K* ≤ 5*w*,
eventually 4*K* ≤ *r*, and for fixed *d*, eventually
|*d*|9ᴷ ≤ √(3ʳ) since 6*K* ≤ *r* and |*d*| ≤ 3ᴷ.
Consequently `majorant_small` gives a shell sum of size *o*(*N*).
The argument is uniform in the path. It never identifies an
auxiliary average with the realized observation.

**Prefixes.** For any raw endpoint 0 ≤ *M* ≤ 6*N* use the preceding
multiple of *D*. This is an included grid point, with fewer than
*D* extra starts regardless of omissions. Use the true unit characters
on that extra interval. There are at most 5*N* shell starts and
*D* ≤ 2*N*/*K*. For *K* ≥ max(20,*b*,*H*) and variation visible
on the alphabet, `all_prefixes` proves

$$
\left|\sum_{n\in T(M)} e(b^n X_{u_n})\right|
\le \sum_{n\ {\rm in\ shell}} \mathrm{majorant}(B,H,r,n)
       +\frac{(3+20\pi)N}{K}.
$$

Here *T*(*M*) contains the retained shell starts below *M*.
Every LS-48 endpoint is at most 6*N*. For each fixed nonzero integer
*h*, use the row *h c* of height |*h*|*H*. Its two distinct entries
are eventually visible since *w* tends to infinity. The equality
`trunc_eq` uses stability of every index through *u*. This gives
`PrefixSmall` with all its quantifiers, and
`Phase85Deterministic.normal_of_truncated` gives `NormalIn`.

## Controls and limits

* In the toy `tiny_tree`, the omitted start and partial read are stipulated. This checks the tree and tie rule independently of the observation code. Each of two width-two blocks has first label 0 or 1,
  determining its other slot. Raw start 1 is discarded. Start 0
  scores one exactly if both first slots are zero, so the second block
  is unfinished at the observation cut. Resampling block zero gives
  centered values 1/2, 0, −1/2, 0 in path order 00, 01, 10, 11.
  Root forecast zero splits into ±1/4. Both squares are 1/16,
  the first child wins, then the strict minimum selects 01. This is a
  test of the actual tree code, not a numerical run at shell 216.
* `clock_controls` checks equality of powers, negative fractional
  parts, the width transition and the one-slot tail at 216.
  `labels` evaluates to zero at 1, 3 and 7. The separate
  [permutation check](permutations.lean.txt) enumerates both actual
  elements of `P 216`. Equal scores pick slot list [0, 1]. A strict
  penalty for leading zero picks [1, 0]. With past 7 and that path,
  the past, first two slots and one-slot tail read [7, 1, 0, 0].
  This exercises the width-two representation without attempting the
  full shell search.
* A point mass on the selected path would give zero centered scores
  identically. Even the correct resampling gives zero for **every**
  constant row. `constant_control` and `constant_projection` make
  the failure explicit. With all labels included the real is ln 2,
  independently of the path. Its normality remains open. No progress
  on digits of the unchanged logarithm is inferred.
* The grid bound alone loses the entire uncentered mean. Applying
  Phase 85's probability-one statement to a particular computed path
  would also leave an invalid inference. The direct mesh estimate
  avoids both failures. Its proof needs two different coefficients.
* For Bin's stated linear result no implication remains open.
  For the **original** LS-44 construction the first missing Lean
  object is a faithful implementation of the nonlinear rounded
  observations and the resulting label stream `lambda44`. Given
  such an implementation, the outstanding linear implication is
  `∀ b (hb : 2 ≤ b) H c, bounded H c → (∃ i j, c i ≠ c j) →
  ∀ h : ℤ, h ≠ 0 → PrefixSmall (radix b hb) lambda44 c h`.
  Bin's rational histogram potential supplies no comparison theorem
  with that potential. No explicit digit extraction algorithm,
  complexity improvement, nonlinear conclusion or benchmark change
  is claimed here. Cross-model review is not independent human peer review.

## Comparison with LS-44

| Decision | LS-44 | Bin |
| --- | --- | --- |
| Physical schedule | Cube root, zero background | Same |
| Tests | Nonlinear regularized fractions, centers, separate frequencies | Linear integer rows incorporating frequencies, exact bins |
| Center | Conditional mean at the lower disclosure | Resample the designated permutation on the complete path |
| Prefix grid | Retained ranks | Raw multiples of *D* |
| Approximation | Rounded numerical complex observations | Integer bins, phase weights only in the proof |
| Ties | First slot list | First slot list |
| Evaluation | Local enumeration | Complete subtree recursion |

**Paper proof of locality.** The full completion tree can be shortened. Before
the pivot is disclosed, the forecast for a start is zero. Afterwards,
positions above the upper cut outside the last intersected block
have no effect and the corresponding completion counts cancel.
Only blocks starting strictly above the lower cut and at most at
the upper cut can require enumeration. There are at most
⌈3*K*/(2*w*)⌉ ≤ 8 of those, including the pivot. For a fixed
disclosed prefix, the same argument works for the subtracted average,
because replacing the pivot changes no other permutation. This
explains the connection to the locality in LS-44. The Lean program
does not implement this optimization. It would require a proof of
score equality at every child to replace the recursion while
preserving the stream.

## Evidence and replay

**Kernel-verified** for the new modules on Hail, Lean 4.36.0.
The [audit transcript](Audit.md) gives the exact theorem types,
arguments, axiom reports, executable outputs and replay results.
The executable examples are finite checks. Normality follows from
the proofs. This is a module audit, with phase-wide build, registry
and statement index handled separately by the coordinator.

Base `17e083832c2c20e5dfa7fa2a28b810eeb9a65f41`, tree
`d2fc5f89bde019bede0769082a802c6ec604016c`. The dispatch follows
receipt `5dc8861ffd65d96256ae3cc0ebbdc63cdee04a5f`. The isolated
build copy was at `b31fefe010ab5ae6dcbc1cef7b39563f664639c3`,
with a clean source tree and the identical `NormalityChecker` tree
`f968fa5989b468039d08d55f3ede4b34757e7819`. The intervening diff
contains only documentation and the verification receipt. The verified
source and replay script are pinned at
`7d8b93a846db1b4971132586c6882c56ce922562`.

With the Phase 85 dependencies already built and the nine sources
in place, run from the isolated checkout root on Hail.

```bash
export PATH="$HOME/.elan/bin:$PATH"
bash notes/phase86/Deterministic/replay.sh
lake env lean -j2 -DwarningAsError=true --stdin < notes/phase86/Deterministic/permutations.lean.txt
```

The [script](replay.sh) compiles each source with fatal warnings,
runs the [audit](audit.lean.txt) over all declarations including
generated names, and invokes the kernel checker serially with
explicit module names. The only permitted dependencies are
`propext`, `Classical.choice` and `Quot.sound`.
