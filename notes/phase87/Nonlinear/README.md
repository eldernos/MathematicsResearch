# Which partition is being tested?

The [arithmetic estimate](Arithmetic.md) applies to **every** history of the
odd logarithm series, including the square of a single class and the mixed
polynomial *x*² + *xy* + *z*. It reduces the problem of normality to
cancellation of uncentered characters with an exact lower value and a
common derivative for the shell. No choice of permutations is made by
that reduction.

## Common schedule

Slot 1 has label 0. In shell *r* ≥ 1 put *N* = 3ʳ,
*K* = max(3, ⌊∛*r*⌋), *w* = ⌊*K*/3⌋ and *t* = *N* mod *w*.
The *N* positive odd slots from *N* to 3*N* − 2 have complete
blocks of width *w*, followed by *t* slots labelled 0 through *t* − 1
in order. The last part starts at *E* = 3*N* − 2*t*.
All slots below 3²¹⁶ have label zero. Label *i* ≥ 1 first occurs
in the first block of shell (3(*i* + 1))³. This follows by solving
*w* ≥ *i* + 1. In particular label 1 first occurs at 3²¹⁶ or
3²¹⁶ + 2. These are statements about positive odd slots.

All four procedures freeze earlier shells, disclose complete permutations
in block order and break ties by the first list of labels in increasing
slot order. For the paper algorithms that list **is** the permutation.
In [Bin](../../../NormalityChecker/Phase86DetBin.lean) the permutation
maps a label to its position. Its inverse supplies both the list and
the order used to break ties. Arithmetic with the same lists does not
imply the minimizers for two different scores agree.

Use a test radix *q*, base *b* ≥ 2 and nonnegative start *n*. Take
*a* = ⌊log_q(*bⁿ*)⌋ by integer power comparisons, including equality.
Keep *N* ≤ *a* < 3*N*. For shift *s* and width parameter *W* set

~~~math
 B=2\left\lfloor\frac{a-s}{2}\right\rfloor,\qquad
 l=B-2W,\qquad u=B+W.
~~~

Retain *l* ≥ *N* and *u* < *E*. Truncate through *u* inclusive.
The truncated natural subtraction in Bin gives the same retained
set since an underflow cannot pass the lower test. For grid lengths
let *A* count retained starts for the test. Each score minimizes
the sum of squared norms of forecasts over test and grid pairs.

## Compatibility table

| Rule and evidence | Observations and centering | Integer clock and grid | Estimate and conclusion |
| --- | --- | --- | --- |
| [Bin](../../phase86/Deterministic/README.md) · Kernel-verified | Exact bins of linear integer rows of height ≤ *K*, bases 2 through *K* + 1. Absorb the frequency in the row. Resample one full pivot with all other blocks fixed, then average centered scores over the whole remaining subtree. | *q* = 3, *s* = *r*, *W* = *K*. Raw endpoints *j*(1 + ⌊*N*/*K*⌋), 0 ≤ *j* ≤ 6*K*. | Bin approximation, finite integer frequency majorant and mesh. A terminating program gives absolute normality of every bounded nonconstant integer row for the odd logarithm series. No polynomial cost bound here. |
| [LS-44](../../phase85/Efficient/README.md) · Paper proof | Projection and regularized rational templates on bounded integer columns, explicit frequencies, centers and rounded complex phases. Subtract the lower conditional mean. | Same cuts as Bin. Retained ranks ⌊*jA*/(32*r*)⌋ for 0 ≤ *j* ≤ 32*r*. | Frozen real frequency with a directional gap, permutation and mesh estimates, algebraic descent. At zero background, polynomial time in the numerical slot and absolute normality for nonconstant rational restrictions over ℚ(ln 2) on the stated affine space, with algebraic independence of its free coordinates. |
| [EqualRate86](../../phase86/Mixed/Selector.md) · Paper proof | First *r* binary descriptions with sources, endpoints, splice, clock and assignments. Includes rational prefactors and positive rational packet orders. Lower conditional centering. | *s* = ⌊log_q(*N*^σ)⌋ at declared order σ, *W* = *MK*, 1 ≤ *M* ≤ *K*. Retained ranks ⌊*jA*/*r*⌋ for 0 ≤ *j* ≤ *r*. | Eliminate identities by residue, use the first surviving order, then freeze and estimate the mesh. [Rational images](../../phase86/Mixed/README.md) over the totals field have cancellation for characters nonconstant on the reduced affine space. Includes the [five-coordinate application](../../phase86/Endpoints/README.md). |
| [Harmonic86](../../phase86/Endpoints/Harmonic.md) · Paper proof | First *r* strings with a branch bit. Branch 0 keeps the previous grammar. Branch 1 adds paired harmonic inputs of degrees 1 and 2. One combined potential with lower conditional centering. | Branch 0 as above. Branch 1 uses *q* = 2, *s* = ⌊log₂(*N* / *H*(*N*)^*d*)⌋ with the harmonic number at *N* and *d* = 1 or 2, even when the shift is negative. Same *W* and rank grid. | Freeze the harmonic polynomial and use its leading surviving degree. The Phase 86 theorem allows linear harmonic terms and gives the seven-coordinate conclusion on this modified stream. |

For the last three rules the lower average fixes every permutation
whose **first** slot is at most *l*. A later block with first slot at
most *u* is sampled in full but read only through *u*. On Bin a later
block other than the pivot stays fixed during resampling. In all cases
the uniform averaging law is auxiliary. A point mass on the selected
leaf would make centered scores vanish identically.

The cost and nonlinear conclusions for LS-44 rely on that algorithm's
own tests and local forecasts. [Phase86EqualRate](../../../NormalityChecker/Phase86EqualRate.lean)
proves finite inequalities on prefactors. It does not verify the
EqualRate86 selector. A harmonic score estimate along Harmonic86 cannot
be inserted into a proof about EqualRate86 without a separate estimate
on the latter history. Cross-model review is not independent human peer review.
