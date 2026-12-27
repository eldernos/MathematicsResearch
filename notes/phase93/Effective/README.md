# Two computable absolutely normal numbers with the same prescribed prefix

**Paper proof.** Give any finite binary prefix and any computable nondecreasing unbounded schedule $f(N)$. Two computable absolutely normal reals with that prefix have the following different behavior, simultaneously for every real $0<\epsilon<1$.

* [Selection, B1](Selection.md) gives a number $x$ for which each range $R$ below has
  $\lim_{N\to\infty}N^{-1}\log R_x(N,\epsilon)=I(\epsilon)$.
  The same is true for every nonconstant rational function of $x$ over the rationals, with computable onsets for rational tolerance and positive rational rate slack. There is also a uniformly computable, algebraically independent sequence with this conclusion for every nonconstant rational expression of finite support.
* [Slow growth, B2](Slow.md) gives a number $z$ for which each range still tends to infinity but is less than $f(N)$ infinitely often, with lower exponential rate zero. A common subsequence works eventually for each fixed tolerance. The exceptional bases can all be powers of two.

Here the rate is the Bernoulli relative entropy minimum

~~~math
 I(\epsilon)=\inf_{0<p<1-\epsilon}
 \left((p+\epsilon)\log\frac{p+\epsilon}{p}
 +(1-p-\epsilon)\log\frac{1-p-\epsilon}{1-p}\right)
 =2\epsilon^2+\frac49\epsilon^4+O(\epsilon^6)
~~~

with the expansion at zero. Use the unique interior stationary point in [A1 section 2](../Frontier/README.md). B1 needs [A1 section 3](../Frontier/README.md) for passage and [A2 sections 2–4](../Resonance/README.md) for failure. B2 needs only the elementary grid-cylinder estimate of A1. The finite calculations below are independent controls. There is no inference from the measurements to either existence proof, and no theorem about the limiting ranges of the unchanged classical constants.

## Conventions

For the same real $y$ in every integer base $b\ge2$, use points $\{b^ny\}$ for $0\le n<N$ with terminating expansions at radix endpoints. The excess of a half-open interval is its sample fraction minus its length. Extreme discrepancy $D_N$ is the supremum of the absolute excess. Star discrepancy $D_N^*$ restricts to initial intervals $[0,t)$. A pass means error **at most** $\epsilon$.

Write $B_y(N,\epsilon)$ for the first failing base minus one in extreme discrepancy, $S_y$ for star, and use infinity if no base fails. These count the largest upper endpoints of passing consecutive ranges starting at two, allowing 1. Write $B_y^*,S_y^*$ for their respective infima over all lengths $M\ge N$ at the same tolerance. Thus the star on a range denotes persistence. The persistent range passes each base through its endpoint forever from that cutoff, by intersection of initial segments. See [A1 §1](../Frontier/README.md) for the equivalent fixed-base characterization of absolute normality.

## Related selections and limitations

**External input for comparison.** [Aistleitner, Becher, Scheerer and Slaman, 2017, Theorem 1](https://www.impan.pl/shop/publication/transaction/download/product/106128) already construct a computable absolutely normal number by nested intervals with eventual discrepancy at most $3433b/\sqrt N$ per base. Taking finite maxima gives persistent passage through any fixed finite list. [Manai, 2025, revised 2026, Theorems 1.1–1.2 and section 3](https://arxiv.org/pdf/2508.09319v4) gives simultaneous computable polynomial-image selections, even with fixed-base iterated-logarithm behavior, and a more general nonsingular-map selection principle. B1 pays for preimages of **both** kinds of finite violations to get an effective exponential range across consecutive bases. Its interval method shares the effective residual-measure principle of earlier Sierpiński-type algorithms.

[Becher and Slaman, Theorem 4](https://arxiv.org/pdf/1311.0333v1) treat arbitrarily slow discrepancy convergence at a fixed base. [Scheerer, Theorem 2.4](https://arxiv.org/pdf/1511.03582v2) analyzes a fixed-base rate in Schmidt's construction. [Lutz and Mayordomo, Theorem 5.5](https://arxiv.org/pdf/1611.05911v4) address near-linear generation cost. Our exhaustive searches have no comparable complexity guarantee. See the [source audit](../Sources/README.md) for scope and versions. No priority claim is made.

[GF-94](../../phase30/arithmetic-applications.md) and the [cap-two field](../../phase33/cap-two.md) impose continued-fraction restrictions. [Phase 89](../../phase89/Results.md) studies persistence under extra arithmetic structure. [LS-82](../../phase90/Field/README.md) and [LS-85](../../phase92/FieldLean/README.md) use specific partitions of a logarithm series. Neither our selection nor its onsets identify those generators. Even exact finite agreement with a generator cannot transfer absolute normality or its rate to another input.

## Exact range calculator, B3

**Finite certificate.** [calculator.py](calculator.py) sorts the points $z_1\le\cdots\le z_N$. For $F(t)$ the excess of $[0,t)$, one-sided bounds are

~~~math
 P=\sup F=\max_i(i/N-z_i),\qquad
 Q=-\inf F=\max_i(z_i-(i-1)/N).
~~~

Indeed $F$ decreases between jumps. The last index in a tie gives the right limit for $P$, the first gives the value at the jump for $Q$. The endpoint values at 0 and 1 are zero. Taking differences $F(v)-F(u)$ gives $D_N=P+Q$ and taking absolute values gives $D_N^*=\max(P,Q)$. Every half-open circular arc and its complementary arc split all observations and have opposite excess, including at a shared cut. Hence maximum positive arc excess in the supremum sense also gives $D_N$.

[oracle.py](oracle.py) instead computes modular powers directly on a common integer scale and tries all directed pairs of observed points. Any nonempty observed arc can be trimmed to its first and last observations, including ties, and the closed span approximated by half-open arcs with arbitrarily small right extension. A singleton span has length zero. For star it counts all points strictly before and through each anchor to test both sides of the jump. No sorting or reduction to a sum of one-sided errors enters its extreme calculation.

For a closed rational input enclosure, the calculator multiplies the preceding fractional interval by the base only after certifying a common floor. Different floors require a finer source enclosure. Sorting the lower and upper endpoints separately bounds every order statistic by monotonicity. The oracle requires separated boxes or identical point masses, and bounds each directed length with the wrap fixed. For each test a lower error bound above tolerance certifies failure, an upper bound at or below tolerance certifies passage. Otherwise refine or stop unresolved. The supplied controls resolve at their stated precision. No general termination claim is made for equality at an unknown real. Censoring concerns the base cap alone.

### Data and sources of enclosures

[verify.py](verify.py) uses lengths 4 through 24, bases 2 through 48 and tolerance $1/4$ for **each** of nine inputs. Both implementations run through the full rectangle, comparing first failures for each length and discrepancy. [figure.json](figure.json) records closed source endpoints and curve bounds as rational strings. In each series, `B` and `S` are instantaneous ranges. Add one for the first bad base. `H_B` and `H_S` are exact suffix minima through $T=24$, hence **upper bounds** on the respective infinite persistent ranges. A null would mean only a lower bound of 48 on the recorded finite quantity, giving no such upper bound on persistence if all suffix entries are censored. All gallery minima resolve. At $N=21$ for $\ln 2$, for example, $B=8$ but the finite minimum is 4.

* The rational is $1/21$. The finite cyclic binary de Bruijn word 00010111 is repeated periodically ($23/255$), checking all eight cyclic triples. The decimal Champernowne input uses the cylinder obtained by writing integers 1 through 50 once in decimal. It stays the same decimal real in every test.
* `B1prefix` is the closed cylinder from the first 192 bits of concatenated ordinary positive binary cubes. Apply B1 inside its interior. Only the prescribed bits enter the calculation. No claim of having executed the asymptotic search is needed.
* `LS85-W0` uses the actual [LS-85 series](../../phase92/FieldLean/README.md). For odd $m\le201$, $r=\lfloor\log_3 m\rfloor\le4$. The [width](../../../NormalityChecker/Phase85Deterministic.lean) is one, so the [view](../../../NormalityChecker/Phase86DetBin.lean) in [the label definition](../../../NormalityChecker/Phase92FieldBudget.lean) gives label zero. Sum $2/(m3^m)$ over these slots, then add at most $1/(202\cdot3^{201})$ by summing even the full geometric tail, as in [the approximation theorem](../../../NormalityChecker/Phase92FieldSpec.lean). Agreement here with $\ln 2$ concerns only the finite tests.
* For $\pi$ intersect the alternating-series bounds from $\pi/4=4\arctan(1/5)-\arctan(1/239)=\arctan(1/2)+\arctan(1/3)$. The tangent addition formula gives 1 for both angles (the quadruple tangent is $120/119$), both in the first quadrant. For $\ln 2$ intersect the odd log series in [B1](Selection.md) with $\sum_{k=1}^{200}2^{-k}/k$ plus a tail between zero and $2^{-200}/201$. For Euler's number intersect positive Taylor bounds with the reciprocal of alternating bounds for $\exp(-1)$. For $\sqrt2$ intersect a scaled integer square-root bracket with $[p/q,2q/p]$ from $p^2-2q^2=-1$. Alternating remainders are bounded by the next term. Each intersection has positive width below $2^{-190}$.
* The analytic reference curve `exp_IN` encloses $\exp(NI(1/4))$. The verifier brackets the derivative zero by 28 certified bisections, uses the convex tangent and value bounds of B1, then the exponential series with geometric remainder and outward rounding. Each curve interval has width at most $2/10^8$. This is an exponential scale, with no finite prediction or inequality for the plotted reals.

### Replay and falsification

From this folder run both commands with standard-library Python. Each checks the two committed files in memory, then emits [expected.txt](expected.txt) byte for byte in LF with empty stderr.

~~~sh
python -I -B verify.py
python -I -B -O verify.py
~~~

An optional transcript path replaces the expected transcript for comparison. A modified byte must fail. Use `--write` only to regenerate both outputs after intentional changes. The verifier also compares both exact discrepancy values on all $k/d$ with $1\le d\le12$, $0\le k<d$, bases 2–8 and lengths 1–8 (4,368 cases with multiplicities). At $1/21$ and tolerance $5/14$ the extreme test at base two passes by equality at length six. Both first bad bases over lengths 5–7 are 2, 4, 2. Capping at three censors length six while the horizon through seven still resolves. Negative controls include reversed and malformed inputs, invalid parameters, a wrap, overlapping boxes, unresolved thresholds, inconsistent or exhausted refinement and changed bytes.

Source pin `eae4c4b7d33afe429986a3058938a4b71b6d93da`, tree `9c55bad643ba9d54ae85bcd951a1a55966b72735`. Resolve the package commit on its branch with `git log -1 --format=%H -- notes/phase93/Effective` at repository root. This package is self-checked. Cross-model review is not independent human peer review.
