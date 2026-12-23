# B2–B3 Wide mathematical referee review

**Verdict: ACCEPT.** The mathematical proofs in Wide §§1–4 and the
comparison and limitation arguments in §6 support the stated conclusions.
No mathematical repair is required. I checked §5 for its interfaces with
those arguments, but leave an independent asymptotic bit-count verdict to
the separate bit-cost review.

Reviewed revision: `3e13a6186838e2ee7ac722df06eac82fd4447cf1`.
The `notes/phase86/Selection/Wide` tree is
`415520ea31301d12e24172200c28532ad7339014` at both this revision and
`7f181586f2ccda2386e95fba9bdda1d7b1a36e02`; `git diff` between those
revisions restricted to Wide is empty. The working tree was clean before
this report.

This is a cross-model review of a **paper proof**, not independent human
peer review and not kernel verification. It authorizes no benchmark status
change.

## 1. Statements, simultaneous quantifiers and constants — pass

The existential selector is fixed before the finite input data. After that,
the bounded integer columns may be chosen with knowledge of the whole
stream. This is not an illegitimate quantifier exchange: every admitted
fixed restriction eventually occurs in the shell test family, and the
potential estimate is simultaneous over all restrictions and grid prefixes
present at that shell. The proof also correctly disclaims a common effective
onset for such postselected data.

The algebraic-independence descent uses a least-degree polynomial, a least
actually present radix and a nonzero partial of lower degree. The rational
left inverses turn that partial into a derivative along an actual column
difference. Independence then preserves every nonzero denominator and every
nonzero derivative numerator needed for rational functions. Elimination and
projection do not enlarge the WideFast letter-reordering count. The argument
needs no algorithmic evaluation of identities in the coefficient field.

The constant cases are handled correctly. An all-ones row has zero
difference space and identically zero centered observations, so it supplies
no derivative witness and no normality conclusion. Complementary indicators
have the exact affine relation `x_1+x_2=S_s`; consequently the denominator
`x_1+x_2-S_s` is excluded. These are limitations of the assertion, not
counterexamples to it. The text also correctly refrains from claiming joint
uniformity for characters constant on the affine product, or normality of
an unchanged total.

## 2. Finite algorithms, exposure and completion means — pass

The slot filtration is consistent with the cuts. At `s_n`, every block
starting by the lower cut has been disclosed in full, including a lower
straddler. Thus `Z_l` and the intercept are known exactly when formula (2)
first requires them. Before `s_n`, iterated averaging makes the centered
contribution vanish; after `t_n`, measurability makes its increments vanish.
A partially disclosed lower straddler therefore contributes no premature
change.

Given the fixed past, unfinished blocks remain independent uniform
permutations in the auxiliary law. For a suffix with stacked-column
multiplicities `m_v`, the next-slot recurrence computes the sum over all
distinct actual-label completions, and division by `k!` gives its uniform
mean. The recursion covers a partially used current block and exact unit
factors in unused upper slots. The known intercept and known factors are
kept outside these completion averages.

The selector never factors a raw nonlinear phase. It first exponentiates
the moving-window linearization, with the full lower-cut intercept retained,
and only then applies the product recursion. The determinant-two example for
`e((x+y)^2/4)` correctly shows why the corresponding factorization of a raw
nonlinear phase would be false. The first-block identity and the two width
births are consistent with the schedule.

## 3. Joint test budget and concentration — pass

The ordinary and periodic test counts use the same scale as the potential
argument. WideFast instead enumerates histograms and accepted words, with a
separate allowance for every successful modulus; this avoids silently
charging the rejected full word list. The separate five-block ordinary and
`O(r)`-block periodic exposure bounds are explicit.

For one test-prefix pair, at most `12r^3` starts change at a slot, and each
surrogate increment has modulus at most four. Hence the forecast change is
at most `48r^3`. Conditional averaging over the unused next labels kills
the cross term in the squared potential, and minimization only decreases
it. After at most `N` slots this gives the displayed `C_r`, including grid
interpolation and missed terms. The estimate is deterministic on every
frozen past, simultaneously over the current test-prefix family. No union
bound over completions and no derivative-event conditioning are used.

The explicit budget onset is only a budget onset, as stated. The proposed
alternative schedule and the linear-width obstruction are also correctly
kept separate from the schedules actually proved.

## 4. Product approximation, maximal mesh and sampling — pass

The frozen-gradient approximation retains the exact lower-cut intercept.
Its error account separately pays for the upper tail, endpoint truncation,
the Hessian along the moving segment, faster-radix increments and rational
grid products. Thus the centered surrogate estimate transfers to truncated
and full true phases without replacing nonlinear means by unjustified
product means. The directional gap at the final point survives at the
frozen slope by the displayed hypothesis (4).

The maximal estimate is uniform over moving block intervals and residue
offsets at one shell frequency. After cancellation of equal indices in a
pair-sum relation, a largest remaining signed frequency cannot be balanced
by three strictly smaller frequencies; only pairings remain. This gives the
fourth-moment bound. Dyadic prefix decomposition then controls the maximum
of all interval sums, rather than merely one fixed interval.

The Diophantine mesh handles both large and small logarithmic derivative.
In particular, the fourth-moment covering does not need an extra factor of
the frequency upper endpoint `D_*`: with `C=32p sqrt(L)`, substitution gives

~~~math
\int_{1/(3q)}^{q^2} V(\xi t)^4\,dt
\le \frac{|\xi|q^2+1}{|\xi|}C^4
\le (q^2+1/\delta)C^4.
~~~

Thus the displayed choice of `A`, with the still looser `2/\delta`, is
valid. The upper endpoint `D_*` appears where it is actually needed, in the
Lipschitz and discretization errors. Reset cells, endpoint gaps and an empty
mesh are all charged. Hypothesis (4) and `q^{4L}\le N` absorb the resulting
terms into `C_* sqrt(L)`.

For sampling, the modal combined column and witness are fixed for the whole
shell analysis. Exposing the other positions leaves a uniform subset, and
the single/pair inclusion probabilities give the stated second moment.
Independent block factors and telescoping yield the active-residue residual
and additive sampling errors. The same shell partition supports every
prefix. Taking the periodic `M` to grow with `J_r` is legitimate because
that `M` is included in the simultaneous test family; it repairs the
nondecaying residual of a fixed `M` without changing the true sum.

The field descent then follows as claimed. The effective statement correctly
requires the stratum data, code, derivative separation, denominator cutoff
and, for WideFast, a subclass-onset input. No nonexistent uniform onset over
postselected rows is inferred.

## 5. Bit-cost interfaces — deferred to the dedicated review

The mathematical proof uses exactly the objects whose costs are charged:
enumeration-order forecast tapes, binary cut searches, factorial-recurrence
series, exact rational angle factors and the multiplicity-state completion
tables. I found no mathematical dependency on an uncharged oracle or on a
uniform small-divisor bound. I did not independently referee the final
asymptotic operation and workspace exponents here.

## 6. Comparisons, refinements and limitations — pass

The count comparisons distinguish fixed-label and supremum counts, cold and
streaming time, every-prefix guarantees and separated-stratum rates. The
ordinary `O(w^{-1/2})` and growing-window periodic rates follow from §4;
the finite budget onset is not confused with an effective normality onset
for arbitrary data.

WideFast's condition (1) covers at most `2^16` unrestricted letters,
sixteen arbitrary indicator rows, fixed singleton rows and the stated
ultimately periodic/density-zero cases. For density-zero exceptions, using
`binom(n_z,k_z)` in each residue and multiplying gives the claimed
`binom(w,k)A^k` bound, whose logarithm is `o(w)`. WideFastCode's bounded
simulation supplies the stated polynomial-label subclass without deciding
totality. WideSlow's running maximum and slower test parameter preserve the
same proof scale.

The exclusion example is valid: the accepted fraction for uniform words
over `2^17` letters is summably small, so almost every such sequence
eventually fails the default subclass test. This is an argument-specific
limitation, not an exclusion of arbitrary thin laws. The divergent
reciprocal-sum observation likewise makes no unsupported nonnormality
claim.

## Objections and required repairs

None. In particular, I found no unresolved objection concerning simultaneous
quantifiers, product versus nonlinear means, conditional exposure, the
maximal mesh, the admissible subclass, arbitrary postselection or constant
counterexamples.

## Independent finite replay

Locally and in a fresh temporary directory on Hail, I extracted the Wide
files from the reviewed commit with `git archive`, ran `python3 checker.py`
and compared against `expected_output.txt`. All seven output lines matched,
including the 2,097 accepted histogram pairs, both actual shell-four sum
digests, the 9,690 conditional increments and the determinant-two nonlinear
control.
Hail used Python 3.14.4. The normalized comparison command was
`diff --strip-trailing-cr -u expected_output.txt actual.txt`; it exited zero.
The Hail SHA-256 values were:

- `checker.py`: `fbac27c69615d20cbbbc1bb2e50f7e9344abb1ba0a0c7417c05dde6d7d8dc208`
- `expected_output.txt`: `20408c07c588c934c876cfd2baf2b61a3b1b41f7aec31b3fc659bfffb3a78b20`
- fresh output: `d2847d3d0d28c2eb5bc210e3d204bfb6d8af71e5ca174a0e368656189bdb8053`

These are finite controls only. They corroborate the implementation
identities but are not evidence for an asymptotic theorem beyond the paper
proof reviewed above.
