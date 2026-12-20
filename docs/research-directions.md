# Research directions after Phase 80

*Research questions and proposed tests · 20 December 2026*

Can we prove that **one specified digit recurs infinitely often** in a familiar constant in a base of at least three? A first target is the digit 1 in the ternary expansion of ln 2. We would also count a proof for a different named digit, constant or base as progress. A prediction about an unspecified digit has a different meaning. In any infinite digit string over a finite alphabet at least one digit must recur.

The [research frontier](research-frontier.md) records results by phase. This page suggests what to try next. The [benchmark tables](benchmarks/progress.md), [open problems](open-problems.md) and [result registry](results.md) give the current evidence and scope.

The [roadmap for Phases 78–83](research-roadmap.md) pairs the named-digit problem with a second question. **Which arithmetic properties can we recover by changing how a number is represented?** Start with [the same reciprocal-prime blocks in different positions](prime-representations.md). Then compare [multipliers, joint digit tails, algebraic bases and analytic series](representation-geometry.md). A theorem about algebraic degree, independence or the cost of conversion can stand on its own even when the digit question stays open.

**Phase 80 updates ([handoff](../notes/phase80/Results.md)).** Six Phase 80 studies established an all-base zero-density selector for compact zero-box-dimension sets, calibrated selection-cost laws, separated permuted from natural continuing prime reciprocals alongside a conditional full-binary prime-gap deduction, analyzed radical bases and the golden-mean shift, separated endpoint from coefficient asymptotics for π/*e*, and bounded effective Lambert observables (while keeping the recurrence route paused per `GF-592` / `BA-312`):

- *One zero-density selector for every compact zero-box-dimension set ([LS-25](results.md#ls-25), [LS-26](results.md#ls-26), [BA-315](barriers.md#ba-315)):* For every nonempty compact *C* ⊂ ℝ of upper box dimension 0, a single infinite odd-index selector *D* ⊆ 𝒪 \ {1} with *d*<sub>*D*</sub>(*X*) = *o*(*X*) makes *y* − *U*(*D*) uniformly normal in base 3, every power 3<sup>*t*</sup>, and every integer base *b* ≥ 2 (moving-window cut nesting, retained odd bijection, tail bounds, Bernoulli product and net Lipschitz transfer kernel-verified in [Phase80SelectorWindow.lean](../NormalityChecker/Phase80SelectorWindow.lean)). Effectively, diagonalization produces a compact *C* with no computable selector, while an effective sequence of small rational 3<sup>−4*N*</sup>-covers yields a computable all-base selector.
- *Selection costs and thin-layout barriers ([LS-27](results.md#ls-27), [BA-315](barriers.md#ba-315)):* For `{0}` and every *y* ∈ ℚ + 𝒵, Korobov (1990) and Bailey–Crandall (2002) give *D* = {5<sup>*f*(*i*)</sup>} below every unbounded budget β(*X*) (superseding Phase 79 §5.1 / §7(2)). Exact 3<sup>−4*N*</sup>-net entropies feed Package A to give all-base zero-density costs Θ(*X*(ln ln *X*)<sup>θ</sup>/ln *X*) for *C*<sub>γ</sub> and Θ(*X* ln *L*/√*L*), Θ(*X*(ln *L*)²/*L*), Θ(*X*(ln *L*)<sup>3/4</sup>/*L*) for Ψ, against A-route floors ω(*X*/ln *X*) and ω(*X*/*L*), circular-union dimension ≥ ln 2/(2 ln 3), carry-over thin grouping, and a universal ≫ *N*/log* *N* thin-layout entropy floor.
- *Permuted prime order and the full binary gap ([GF-595](results.md#gf-595), [GF-596](results.md#gf-596), [BA-316](barriers.md#ba-316)):* Continuing reciprocal-prime sums *U*<sub>*b*</sub>(σ) are almost surely absolutely normal under both full and ⌊√*k*⌋-restricted intra-class permutations (finite denominator, tail, arc-span, falling-factorial and multinomial bounds kernel-verified in [Phase80PrimeOrder.lean](../NormalityChecker/Phase80PrimeOrder.lean)), while natural prime order *U*<sub>*b*</sub><sup>nat</sup> remains **open** (strictly separated, with decoupled slot-by-slot offset obstruction). For full-length binary *T*<sub>2</sub>, the exact uncovered-site gap-excess identity (`monotone_intervals_uncovered_card_eq`) isolates the 1/log 2 threshold (BLZ falls short by > 0.297336294; bounded record-gap clusters and single primorial progressions give density 0), and **conditionally** on unrefereed preprint Ding–Li–Zhang (`arXiv:2612.11137v2`, Theorem 1.4) yields δ<sub>2</sub><sup>uncov</sup> ≥ *c*<sub>DLZ</sub> > 0, base-2 nonnormality of *T*<sub>2</sub>, and nonvacuous conditional transfer on (*P*<sub>2</sub>, *R*<sub>2</sub>) (no simple nonnormality of *T*<sub>2</sub>, no benchmark change).
- *Matched-height radical bases and golden-mean shift ([GF-597](results.md#gf-597), [GF-598](results.md#gf-598), [BA-317](barriers.md#ba-317)):* Radical bases (*p*/*q*)<sup>1/*k*</sup> have counting exponent 2, positive ℓ-th powers never form Farey neighbours, Liouville witnesses separate μ(*x*²) = ∞ from μ<sub>sq</sub>(*x*²) ≤ 3, and reflection distinguishes working base *A* − β from approximant family *A* − (*p*/*q*)<sup>1/2</sup>. For β = φ, exact Parry cylinder masses φ<sup>3−*n*−ε<sub>1</sub>−ε<sub>*n*</sub></sup>/(φ + 2) and non-commutation refute naive `GF-589`, leaving restricted separation G1 (1/(3*Q*²) off ℚ(√5)), G2 (1/(9*Q*⁴) non-terminating), and G3 (1/(4*Q*) a.e.).
- *Analytic deformations for π/e ([GF-599](results.md#gf-599), [BA-318](barriers.md#ba-318)):* Along the rational Wallis–exponential Cauchy product 2(*B*<sub>*t*,*s*</sub>*F*)(1) = π/*e*, coefficient ratios *c*<sub>*n*</sub>/*a*<sub>*n*</sub> → *B*(2) (sharp exponent 1/2) and *n*(*c*<sub>*n*</sub>/*a*<sub>*n*</sub> − *B*(2)) → *B*′(2) (sharp exponent 3/2) vary with (*t*, *s*), reduced denominators exceed *A*<sup>*n*</sup> off *O*(1) exceptions per dyadic interval, and infinite monodromy excludes the family from E/G and Fischler–Rivoal Definition 4 classes without assuming algebraic independence of π and *e*.
- *Effective Lambert observables and strided CC-69 transfer ([CC-72](results.md#cc-72), [BA-319](barriers.md#ba-319)):* Complete 7-source error ledgers show aligned fiber η-BL and circle *W*<sub>1</sub> clear Δ<sub>∗</sub> = 0.00159613 conditionally on a quantitative convergence rate, while universal empirical word-TV (`empirical_wordTV_ge_one_sub`, *N* ≥ 1.169 × 10<sup>48</sup>), *W*<sub>1</sub> quantization (*N* > 2.574 × 10<sup>47</sup>), coarse-modulus 3<sup>*s*</sup> aliasing (*s* ≤ 98), and *c*-bit collapse pairs block naive finite thresholds. [Phase80LambertObservables.lean](../NormalityChecker/Phase80LambertObservables.lean) closes base-2<sup>ℓ</sup> simple nonnormality for `CC-69` via strided super-block transfer (`strided_overlapping_of_offsetMass`) after `(00011110)^∞` refutes overlapping `CC-71` when ℓ ∤ *k*.

**Phase 79 updates ([handoff](../notes/phase79/Results.md)).** Five Phase 79 studies resolved `Q79`, isolated the Lambert aligned-word premise in Lean, coupled the reciprocal-prime sum to its discarded tails, audited algebraic-base near misses, and applied the two-phase recurrence stop rule:

- *Recurrence route paused ([GF-592](results.md#gf-592), [BA-312](barriers.md#ba-312)):* On the shifted Pell score *T*<sub>ℓ</sub> at *i* = *j* − 3, adjacent misses exceed 1/400, eventual omission of digit 2 forces block means ≥ 3 + 33/64 (with a nine-trit finite form), and exact-grid update errors < 1/(12*q*) restore the genuine tail. Yet neither Phase 78 nor Phase 79 earned an unconditional arbitrarily late success on a genuine Pell, logarithm or Padé coordinate, while changed-start controls preserve the update with opposite signs. Under the roadmap stop rule, the recurrence route is **paused** at Phase 79 close unless a new arithmetic input couples *u* = 3<sup>*j*−3</sup>*p* mod *q* jointly to *q*′ = *p* + *q*.
- *Q79 refuted and digit-mass criterion ([LS-23](results.md#ls-23), [LS-24](results.md#ls-24), [BA-313](barriers.md#ba-313)):* Both the universal admissible image *C* = {*U*(*D*)} (asymmetric Cantor set) and a fixed terminating rapid-decay binary subsum set *C*<sub>γ</sub> (0 < γ<sub>*k*+1</sub> < 3<sup>−2*k*</sup> γ<sub>*k*</sub>, upper box dimension 0) refute `Q79`, and any selector serving *C*<sub>γ</sub> even for simple normality requires *d*<sub>*D*</sub>(*X*) > log<sub>3</sub>(log<sub>2</sub>(*X*)/4) − *j*<sub>0</sub>(*D*). Conversely, a single LS-12 selector at {0} makes *y* − *U*(*D*) normal in every base 3<sup>*t*</sup> uniformly for every *y* ∈ ℚ + 𝒵, including all *C*<sub>γ</sub> with cumulative digit mass *M*(*X*) = *o*(*X*) (kernel-verified finite core in [Phase79GridRuns.lean](../NormalityChecker/Phase79GridRuns.lean)). `Q79` for the LS-22 residual image Ψ, optimal cost at {0}, and the all-thin partition target remain open.
- *Discarded prime tails ([GF-593](results.md#gf-593)):* On trimmed uncovered intervals of *T*<sub>*b*</sub>, if either member of (*P*<sub>*b*</sub>, *R*<sub>*b*</sub>) is base-*b* normal then every weak limit of the other dominates δ<sub>*b*</sub> λ, every fixed word *w* of length *L* has lower frequency ≥ δ<sub>*b*</sub> *b*<sup>−*L*</sup>, and *D*<sup>+</sup> ≤ 1 − δ<sub>*b*</sub> (non-vacuous for all *b* ≥ 3); shortening binary blocks to ⌊α log<sub>2</sub> *p*⌋ (0 < α < log 2) yields the same symmetric conditional transfer on (*P*<sub>2</sub>, *R*<sub>2,α</sub>) with *R*<sub>2,α</sub> − *R*<sub>2</sub> ≥ 1/512 witnessed at *p* = 5 (kernel-verified finite core in [Phase79TailsTransfer.lean](../NormalityChecker/Phase79TailsTransfer.lean)). Prime permutations and full-binary uncovered density move to Phase 80.
- *Lambert transfer interface ([CC-71](results.md#cc-71), [BA-314](barriers.md#ba-314)):* [Phase79LambertTransfer.lean](../NormalityChecker/Phase79LambertTransfer.lean) kernel-verifies the exact complete-block identity, incomplete-block and one-start bounds, and overlapping binary word convergence from the explicit cellwise premise `AlignedLaw` (and finite per-offset marginals `OffsetMass`) with no axioms beyond the standard three. Ringer `2612.01141v1` stays unrefereed (matching-base classification is **Corollary 3.13**). Qualitative convergence yields no computable sampling onset, and the formal 1/1000 joint TV target on modulus 3<sup>99</sup> forces *M* ≥ 0.999·3<sup>99</sup>; Phase 80 needs a coarser statistic.
- *Algebraic bases first study ([GF-594](results.md#gf-594), [BA-314](barriers.md#ba-314)):* Establishes the exact greedy β-expansion zero-run window max(√*x*, *x* − 1) < β < *x*, sharp reflection height factor *K*(*d*, *A*), classical Koksma translation 1 + *w*<sub>*d*</sub><sup>*,ℝ</sup>(*x*), local finiteness of real quadratic units, log-height cost 2 for rational translates of √2, and failure of GF-589's integer mod-1 separation at β = *x* = φ (with rational *u*/*v* replacement).

**Phase 78 updates ([handoff](../notes/phase78/Results.md)).** Four Phase 78 studies sharpened the boundary across these tracks:

- *Recurrence & Pell controls ([GF-588](results.md#gf-588), [BA-310](barriers.md#ba-310)):* One grid sequence simultaneously matches uniform parity marginals, every fixed GF-573 projection law, two-coefficient GF-574 separation, *o*(*j*) prefixes, exact reduced denominators and Controls §1 congruences while avoiding the offset-0 middle event (breaking consecutive updates); by contrast, a single common tape with short prefixes and two-offset avoidance contradicts a uniform even-row marginal. On the genuine positive sign of GF-576 at *i* = *j* − 3, growing intervals with limiting mean at most 3 suffice for recurrence of digit 2 in √2. No unconditional late success was earned in Phase 78; the two-phase recurrence stop-rule decision is due at the close of Phase 79.
- *Thin logarithm partitions ([LS-21](results.md#ls-21), [LS-22](results.md#ls-22), [BA-311](barriers.md#ba-311)):* Binary steering refutes every LS-16 (posted Theorem 3) and LS-19 single-repair partition in base 729 at *x* = 0, while a growing-gap thin repair escapes all fixed steering hypotheses and a continuous random-weight model proves no universal refutation can use only zero-density births, the three steering size inequalities and fixed listed translations. Phase 79 handoff (`Q79`): for a fixed compact set *C* ⊂ ℝ of upper box dimension zero (first concrete case: *C* = {∑ *s*<sub>*k*</sub> γ<sub>*k*</sub>} with γ<sub>*k*+1</sub> ≤ 3<sup>−2*k*</sup> γ<sub>*k*</sub>), does one *D* ⊆ 𝒪 with *d*<sub>*D*</sub>(*X*) ≤ log* *X* make *y* − *U*(*D*) normal in base 3 for every *y* ∈ *C*?
- *Exceptional multipliers ([GF-589](results.md#gf-589)):* The uniform translated-interval bound *E*<sub>*F*</sub>(*I*, *x*) ≤ min(*M*, *A*<sub>*F*</sub>(*k*)) (*b*<sup>*k*</sup> ≥ (*b* + 1)*M*, kernel-verified in [Phase78Multipliers.lean](../NormalityChecker/Phase78Multipliers.lean)) with sharp single-digit exponent log<sub>*b*</sub>(*b* − 1) and automaton growth bound is ready for reuse on nearby algebraic bases in Phase 79.
- *Reciprocal-prime placements ([GF-590](results.md#gf-590), [GF-591](results.md#gf-591)):* Holding the *k*<sub>*b*</sub>(*p*)-digit reciprocal blocks fixed, concatenation *C*<sub>*b*</sub><sup>rec</sup> is normal in every base *b* ≥ 2 (with an exponential-collision converse), while logarithm-shifted placement *T*<sub>*b*</sub> has *D*⁻(*T*<sub>*b*</sub>; *b*) ≥ max(0, 1 − 1/log *b*), settling simple nonnormality for every *b* ≥ 4 and full nonnormality for every *b* ≥ 3 (leaving simple ternary and binary normality open) and isolating the discarded-tail remainder *R*<sub>*b*</sub> = *P*<sub>*b*</sub> − *T*<sub>*b*</sub> for Phase 79.

## 1. Test the original logarithm

Two related preprints show how much can be done by selecting terms of a logarithm series. See [normal subsums](https://www.alphaxiv.org/abs/2612.normal-subsums-logarithm) and [normal partitions](https://www.alphaxiv.org/abs/2612.normal-partitions-logarithm). For the original sum we need a way to keep track of the dependence between the parts.

Here is a proposed test that uses every cut of the series. Let *n* start at zero. Set *H*₀ = 0 and compute the rational numbers

```math
H_n = 3H_{n-1} + \frac{1-(-1)^n}{2n} \qquad (n\ge 1).
```

Writing *x* = ln 2, the series for *x*/2 gives

```math
0 < 3^n x/2 - H_n \le \frac{3}{8(n+1)}.
```

Indeed, the terms of *x*/2 are 1/(*m* 3ᵐ) for positive odd *m*. After multiplication by 3ⁿ the omitted geometric weights sum to at most 3/8, and every omitted denominator is at least *n* + 1.

**Open arithmetic task.** Show that the fractional part of *Hₙ* visits each of the intervals [1/8, 3/8] and [5/8, 7/8] infinitely often. The two sets of visits can occur at different scales.

The reason for these intervals is elementary. The parity of ⌊3ⁿ*x*⌋ tells us which half of the unit interval contains the fractional part of 3ⁿ*x*/2. This parity changes precisely when the next ternary digit of *x* is 1. Each late visit by the rational head certifies the corresponding half, since its tail is too small to cross a boundary. Conversely, before a parity change the exact half-scale fractional part belongs to [1/6, 1/3) or [2/3, 5/6), with the two directions alternating. For *n* ≥ 8 the tail is at most 1/24. Thus infinitely many changes would give infinitely many visits to both proposed intervals. This is an equivalent formulation. The hard step is proving the visits.

Try to bound the signed difference between the two kinds of visits while retaining the initial value and every intervening summand. Test the proof on a sequence whose early digits agree with the original and whose later digits deliberately omit 1. Identify the exact arithmetic equality that fails for that sequence. A bound valid for both sequences cannot settle the question.

## 2. Keep several routes to a named digit open

| Input | Next experiment | Information that must survive |
|---|---|---|
| √2 | Apply the two [signed Pell tests](../notes/phase72/Quadratic.md) separately. Try to prove one sign first. | The initialized numerator, both adjacent denominators and the same absolute exponent of 3 |
| φ and √5 | Use 2φ = 1 + √5 at the same ternary positions. A proof that 1 recurs in √5 would force both 0 and 2 to recur in φ. | The orientation of each crossing of the half point, as in [GF-586](results.md#gf-586), with the doubling count in [GF-569](results.md#gf-569) |
| √3 and other algebraic inputs | Try the [signed block estimate](../NormalityChecker/Phase72Sine.lean) on the genuine orbit. Check the exact hypotheses of the [arithmetic remainder](../notes/phase72/Defect.md) separately. | Polynomial degree, integral coefficients, digit sign and choice of root |
| *e* | Look for an unbounded family of successes of one fixed rational-approximation test. Try retaining the preceding denominator in the residue calculation. | The same multiplier and starting phase at every success |
| π | Compare two exact series at identical digit positions. Seek a bound on the actual numerator over the available short interval. | A period averaged over other starting residues need not describe the required start |

For a quick check of the φ implication, write *z* = φ. A 1 in the doubled expansion occurs precisely when the fractional parts of 3ⁿ*z* and 3ⁿ⁺¹*z* are on opposite sides of 1/2. Upward and downward crossings alternate. The next trit of *z* is 0 for the former and 2 for the latter. Subtracting the integer 1 from 2φ leaves its fractional digits unchanged.

## 3. Quantify the approach to normality

The [first-order study of the decimal of the primes](https://www.alphaxiv.org/abs/2612.copeland-erdos-discrepancy) suggests a different question about a number already known to be normal. Even when all words of a given length approach the same frequency, can their counts eventually settle into a strict order?

Start with the 100 two-digit words in the decimal formed by concatenating the primes. Count overlapping occurrences, including pairs that span prime boundaries. Compare two experiments.

- Stop at the last prime below each power of ten. Determine whether two different pairs can remain tied to every order of a proposed expansion.
- Allow arbitrary prefixes. Determine which words approach 1% from one side and which cross 1% infinitely often.

For longer words, test a weighted count before enumerating every word. Counting appearances of a digit as the first member of a pair and subtracting its appearances as the second leaves only boundary terms. Any general test for persistent differences has to admit this cancellation. Compare integer concatenation in GF-564 with prime concatenation to isolate the role of the last digit and the next leading digit.

## 4. Separate the degrees of normality

- **Lambert series.** Seek the first word length at which uniformity fails. Test overlapping and aligned positions separately. Distinguish the probability calculation from the external theorem required to identify a particular arithmetic series with that law. Credit the arithmetic transfer to [Stefan Ringer](https://hexagonmath.org/pdf/2612.01141v1) where used.
- **Stoneham numbers and products.** Ask whether a given word has positive lower frequency along all prefixes. Matching its expected frequency on a subsequence gives a weaker conclusion. Retain the starting residue when changing base.
- **Sparse expansions and repetitions.** Use the [general repetition theorem](../reviews/phase67/R/General.lean) alongside a ternary expansion with 1s at powers of two and zeros elsewhere. Determine which repetition estimates can hold even while the digit 2 is permanently absent. Require any proposed recurrence argument to distinguish that example.
- **Alternative representations.** Test sparse selections in ln 3, arctangent series and polylogarithms. Record whether the selected terms belong to the original series, to one part of a grouped formula, or to a different representation with an added constant.

## 5. How to decide what to pursue

Use the [arithmetic search engine](engine/README.md) to compare the input, base, multiplier, starting positions, allowed errors and quantifiers of two results. A promising combination must work on the same arithmetic object. Two proofs that each supply infinitely many acceptable cutoffs may supply disjoint sets of cutoffs.

For each candidate record the strongest conclusion it really gives. A prescribed digit recurring, a lower count, bounded waiting times, a positive lower frequency, a limiting frequency, uniformity for a fixed word length and full normality are distinct claims. Record nonnormality, discrepancy estimates and rigorous limitations in their own right, following the [four research objectives](research-objectives.md).

Give priority to a result on an unchanged benchmark, a reusable proof that reaches several benchmarks, or a counterexample that eliminates an entire proposed method. A useful negative result identifies what the unsuccessful argument overlooked and gives the next investigator a specific test.

<!-- BEGIN OPEN PROBLEMS -->
## Open problems tracked by the project

Generated from [docs/benchmarks/open-problems.toml](benchmarks/open-problems.toml) ([format](benchmarks/OP-SCHEMA.md)). *Project status* records what this repository has established; it never changes because of a finite computation, a conditional theorem or a cross-model review. Earlier discussion is kept in the [Phase 46 snapshot](open-problems.md).

### EOP-01 · Ternary normality of the binary Stoneham number

**Project status:** Open · **Evidence of internal progress:** Paper proof · **Constants:** [BC-49](constants/bc-49.md)

Let α₂,₃ be the Stoneham number, the sum over j ≥ 1 of 1/(3ʲ · 2^(3ʲ)). Is α₂,₃ normal in base 3?

- **Open.** Normality or nonnormality of α₂,₃ in base 3, including simple normality and the strict ternary discrepancy bounds, and in every base outside the known classes. The known classes are: normality in every power of 2 (Stoneham 1973, Bailey and Crandall 2002, with normality preserved along positive radix powers), and nonnormality in base 6, in every power of 6, and in bases such as 12, 24 and 48 (Bailey and Borwein 2012, Example 1 and Theorem 2).
- **Progress here.** ST-10 proves that the number of ternary words of each length in α₂,₃ grows faster than linearly in the length, by a p-adic Subspace Theorem separation estimate. This is a complexity lower bound, not normality. W1-O1 Section 1 adds exact constraints on the same ternary orbit: an exact tail decomposition, a one-term lookahead formula and an equivalent short-orbit problem, none of which decides normality. BC-49 supports binary normality. BF-01 is the direct family, while BF-02 and BA-41 concern parameter-two polynomials and a reciprocal obstruction, respectively. GF-363 gives the exact specialized ternary carry. GF-364 reduces the fixed-word laws to a stitched rational orbit and strict upper discrepancy to two pair frequencies. Both positive lower bounds are open for this ternary orbit.
- **Results:** [ST-08](results.md#st-08) · [ST-10](results.md#st-10) · [GF-363](results.md#gf-363) · [GF-364](results.md#gf-364) · [GF-416](results.md#gf-416) · [GF-417](results.md#gf-417)
- **Barriers:** [BA-41](barriers.md#ba-41) · [BA-168](barriers.md#ba-168) · [BA-192](barriers.md#ba-192)

### EOP-02 · Radix classification of Stoneham numbers

**Project status:** Partially resolved · **Evidence of internal progress:** Kernel-verified · **Constants:** [BC-49](constants/bc-49.md) · [BC-50](constants/bc-50.md)

For coprime integers b and c, both at least 2, let α_{b,c} be the sum over n ≥ 1 of 1/(c^n · b^(c^n)). Determine the set of integer bases B ≥ 2 in which α_{b,c} is normal.

- **Resolved.** Bailey and Crandall 2002: normality in every positive power of b. Bailey and Borwein 2012, Theorem 2: nonnormality in every base B = b^p · c^q · r with p, q, r positive, neither b nor c dividing r and B < b^(cp), in particular B = bc, and in the bases obtained from these by positive radix powers. Both hold for all coprime b and c.
- **Open.** Normality or nonnormality in every base B outside these classes, and a complete description of the set of bases in which α_{b,c} is normal.
- **Progress here.** ST-08 and ST-11 are kernel-verified normality theorems for Stoneham numbers in their construction radix over the stated parameter ranges, and ST-13 covers odd prime-power degrees at parameter two. ST-17 is a kernel-verified nonnormality theorem for polynomial images of α_{b,c} in alternate radices of the form b^a · c, with b and c not necessarily coprime, so the repository does classify some bases other than b and bc for suitable polynomial images. ST-10 is a written ternary complexity bound for α₂,₃. BC-50, BF-03, BA-49 and the product-orbits manuscript concern products and do not settle the single-generator catalogue. GF-365 gives strict upper discrepancy with a power-saving error term for the stated selected windows and radices, including α(3,5) in base 6 and α(2,3) in base 5·2ᵖ for every p ≥ 2. GF-396 distinguishes full-clearance qualitative conclusions from partial uniform components. GF-388 concerns polynomial images at degrees retained in the construction radix. These results leave normality in the displayed incomplete-clearance radices open.
- **Results:** [ST-08](results.md#st-08) · [ST-10](results.md#st-10) · [ST-11](results.md#st-11) · [ST-13](results.md#st-13) · [ST-17](results.md#st-17) · [GF-365](results.md#gf-365) · [GF-388](results.md#gf-388) · [GF-396](results.md#gf-396) · [GF-413](results.md#gf-413) · [GF-414](results.md#gf-414) · [GF-415](results.md#gf-415) · [GF-418](results.md#gf-418)
- **Barriers:** [BA-41](barriers.md#ba-41) · [BA-49](barriers.md#ba-49) · [BA-169](barriers.md#ba-169) · [BA-190](barriers.md#ba-190) · [BA-191](barriers.md#ba-191)

### EOP-03 · Irrationality of the reciprocal factorial-minus-one series

**Project status:** Open · **Evidence of internal progress:** Lean-supported paper proof · **Constants:** [BC-16](constants/bc-16.md)

Is the sum over n ≥ 2 of 1/(n! − 1) irrational?

- **Open.** Irrationality or rationality of the sum. In the factorial question of EOP-04, take b_1 = 1 and b_n = −1 for n ≥ 2. The sum over n ≥ 1 of 1/(n! + b_n) is then this sum plus the rational term 1/2, so irrationality of this sum is exactly the corresponding instance of EOP-04.
- **Progress here.** No registered result decides irrationality of this series. BC-16, GF-247 and BA-120 concern factorial structure for the series for e, a different series. GF-366 and GF-367 give exact rationality tests and a bounded carry corridor. GF-368 and GF-398 establish other factorial perturbation examples. BA-170 and BA-171 explain the prime-reset and factorial-lattice limits for the literal series. The literal every-index minus-one sum is undecided.
- **Results:** [GF-247](results.md#gf-247) · [GF-366](results.md#gf-366) · [GF-367](results.md#gf-367) · [GF-368](results.md#gf-368) · [GF-374](results.md#gf-374) · [GF-398](results.md#gf-398) · [GF-423](results.md#gf-423)
- **Barriers:** [BA-120](barriers.md#ba-120) · [BA-170](barriers.md#ba-170) · [BA-171](barriers.md#ba-171) · [BA-193](barriers.md#ba-193)

### EOP-04 · Factorials as an irrationality sequence

**Project status:** Partially resolved · **Evidence of internal progress:** Paper proof

Call an increasing sequence (a_n) of positive integers an irrationality sequence if the sum over n ≥ 1 of 1/(a_n + b_n) is irrational for every bounded sequence of integers (b_n) with b_n ≠ 0 and a_n + b_n ≠ 0 at every index n. Is 2^n an irrationality sequence? Is n! an irrationality sequence?

- **Resolved.** Kovač and Tao 2025: the sequence 2^n is not an irrationality sequence, and neither is any increasing sequence of positive integers with bounded ratios a_(n+1)/a_n.
- **Open.** Whether n! is an irrationality sequence under the stated quantifier, with bounded integer shifts b_n ≠ 0 and a_n + b_n ≠ 0 at every index. This includes EOP-03 (b_1 = 1 and b_n = −1 for n ≥ 2) and every other bounded integer perturbation of the factorials, such as b_n = 1, which gives the sum over n ≥ 1 of 1/(n! + 1). Allowing zero shifts is a separate, stronger universal variant.
- **Progress here.** GF-247 and BA-120 concern the series whose summands are 1/(n! · b^n) for n ≥ 1, with sum exp(1/b) − 1, and show that no positive partition of its rows completes the denominators in any radix b. That is a different series and a different obstruction. GF-369 decodes bounded signed factorial perturbations and proves separation. GF-368 gives an algebraically independent subfamily of admissible everywhere-shifted sums. GF-398 treats perturbations that can vanish. The universal assertion for n! remains open.
- **Results:** [GF-247](results.md#gf-247) · [GF-366](results.md#gf-366) · [GF-367](results.md#gf-367) · [GF-368](results.md#gf-368) · [GF-369](results.md#gf-369) · [GF-398](results.md#gf-398) · [GF-424](results.md#gf-424)
- **Barriers:** [BA-120](barriers.md#ba-120) · [BA-172](barriers.md#ba-172) · [BA-194](barriers.md#ba-194)

### EOP-05 · Powers of 2 with only the ternary digits 0 and 1

**Project status:** Open · **Evidence of internal progress:** Finite certificate

Are there only finitely many integers n ≥ 0 such that the base-3 expansion of 2^n uses only the digits 0 and 1? The known examples are n = 0, 2 and 8, giving 1, 4 and 256.

- **Open.** Finiteness of the set of such n, and the stronger conjecture of Erdős that none exists for n > 8. Saye's range is a finite measurement, not a bound for all n.
- **Progress here.** GF-370 proves exact ternary lifting and lag restrictions: there are 2^(k−1) residue classes modulo 2·3^(k−1) surviving depth k. GF-371 exhausts 0 ≤ n ≤ 100000 and finds 0, 2 and 8. BA-173 records why any fixed suffix depth leaves infinitely many candidates. Global finiteness is open.
- **Results:** [GF-370](results.md#gf-370) · [GF-371](results.md#gf-371) · [GF-427](results.md#gf-427)
- **Barriers:** [BA-173](barriers.md#ba-173) · [BA-195](barriers.md#ba-195)

### EOP-06 · Binary normality and digit density of the Erdős–Borwein constant

**Project status:** Resolved in written proof · **Evidence of internal progress:** Paper proof · **Constants:** [BC-37](constants/bc-37.md)

Let E be the Erdős–Borwein constant, the sum over n ≥ 1 of 1/(2^n − 1), which equals the sum of d(n)/2^n with d(n) the number of divisors of n. Is E normal in base 2? Is the density of binary ones in E equal to 1/2?

- **Resolved.** No to both questions by CC-51 and CC-52 using Ringer (2026). The binary one frequency lies in [0.49245421, 0.49245709], so simple normality and hence normality fail.
- **Progress here.** CC-49 predicted a containing interval in a comparison model. Ringer proved the arithmetic transfer. CC-51 and CC-52 record the word probabilities (OB-27) and strict bias (BC-37). GF-57 and GF-127 give the earlier disjunctivity and local frequency results.
- **Results:** [GF-127](results.md#gf-127) · [GF-57](results.md#gf-57) · [CC-21](results.md#cc-21) · [GF-375](results.md#gf-375) · [GF-376](results.md#gf-376) · [GF-378](results.md#gf-378) · [CC-51](results.md#cc-51) · [CC-52](results.md#cc-52)
- **Barriers:** [BA-06](barriers.md#ba-06) · [BA-25](barriers.md#ba-25) · [BA-175](barriers.md#ba-175) · [BA-178](barriers.md#ba-178)

### EOP-07 · Borel's conjecture on irrational algebraic numbers

**Project status:** Internal analogue only · **Evidence of internal progress:** Paper proof · **Constants:** [BC-01](constants/bc-01.md) · [BC-02](constants/bc-02.md) · [BC-03](constants/bc-03.md) · [BC-04](constants/bc-04.md) · [BC-05](constants/bc-05.md)

Is every irrational algebraic real number normal in every integer base b ≥ 2? In particular, is the square root of 2 normal in base 2?

- **Open.** Normality of any single irrational algebraic number over the rationals in any base, including the square root of 2.
- **Progress here.** GF-101 starts from a computably presented ordered real closed field K with a uniformly computable real embedding. It selects a computable x, transcendental over K, with partial quotients in {1, 2}, such that every real element algebraic over K(x) and outside K is absolutely normal. GF-94 considers the real elements algebraic over the rationals extended by x and transcendental over the rationals. Both statements exclude the field they start from, so numbers algebraic over the rationals, including the square root of 2, are not covered; they are algebraic numbers over a transcendental base field, not over the rationals. GF-73 gives kernel-supported Pell–Ostrowski dynamics for quadratic irrationals without deciding their digits. BC-01 to BC-05 and BF-22 identify the algebraic irrationals of the roster; BA-36 and BA-48 record barriers. W1-O1 Section 6 separates Borel's historical decimal question for the square root of 2 from the valid modern base-2 specialization. GF-379 and GF-380 concern digit strings generated from polynomial phases, even when an input coefficient is algebraic. Their exact finite orders concern those generated strings. They give no digit law for the original algebraic input in Borel's conjecture.
- **Results:** [GF-101](results.md#gf-101) · [GF-94](results.md#gf-94) · [GF-73](results.md#gf-73) · [GF-379](results.md#gf-379) · [GF-380](results.md#gf-380) · [GF-428](results.md#gf-428)
- **Barriers:** [BA-48](barriers.md#ba-48) · [BA-36](barriers.md#ba-36) · [BA-206](barriers.md#ba-206)

### EOP-08 · Normality of ln 2

**Project status:** Internal analogue only · **Evidence of internal progress:** Lean-supported paper proof · **Constants:** [BC-09](constants/bc-09.md)

Is the natural logarithm of 2 normal in base 2? Is the density of binary ones in ln 2 equal to 1/2?

- **Open.** Binary simple normality and full normality of ln 2, and the corresponding statements in every other base.
- **Progress here.** GF-216 proves, with Lean support, normality of finite heads of a decomposition of the ln 2 series into infinite rays, including ordered protected-prime heads and the native ternary heads. A head is a finite combination of whole infinite rays, not a finite Taylor truncation with a modified tail, and it is not ln 2 itself. CC-45 supplies logarithmic Lambert identities, and BA-03 and BA-26 record optimal denominator-rate and reset barriers for dyadic logarithm identities. W1-O1 Section 6 explains the missing control when results on restricted heads are transferred to the complete orbit. GF-347 through GF-356 give exact carry and guard reductions, a squared-logarithmic unwrapped lower bound, and sufficient hypotheses for balance or strict upper discrepancy. GF-397 gives results on native components and fixed packets. The full logarithm still requires a mean, transition-density or escape estimate.
- **Results:** [GF-216](results.md#gf-216) · [CC-45](results.md#cc-45) · [GF-347](results.md#gf-347) · [GF-348](results.md#gf-348) · [GF-349](results.md#gf-349) · [GF-350](results.md#gf-350) · [GF-351](results.md#gf-351) · [GF-352](results.md#gf-352) · [GF-353](results.md#gf-353) · [GF-354](results.md#gf-354) · [GF-355](results.md#gf-355) · [GF-356](results.md#gf-356) · [GF-357](results.md#gf-357) · [GF-397](results.md#gf-397) · [GF-399](results.md#gf-399) · [GF-400](results.md#gf-400) · [GF-401](results.md#gf-401) · [GF-402](results.md#gf-402) · [GF-403](results.md#gf-403) · [GF-406](results.md#gf-406) · [GF-419](results.md#gf-419) · [GF-420](results.md#gf-420) · [GF-421](results.md#gf-421) · [GF-429](results.md#gf-429) · [GF-441](results.md#gf-441)
- **Barriers:** [BA-03](barriers.md#ba-03) · [BA-26](barriers.md#ba-26) · [BA-160](barriers.md#ba-160) · [BA-161](barriers.md#ba-161) · [BA-162](barriers.md#ba-162) · [BA-163](barriers.md#ba-163) · [BA-164](barriers.md#ba-164) · [BA-165](barriers.md#ba-165) · [BA-166](barriers.md#ba-166) · [BA-167](barriers.md#ba-167) · [BA-185](barriers.md#ba-185) · [BA-196](barriers.md#ba-196) · [BA-201](barriers.md#ba-201) · [BA-202](barriers.md#ba-202) · [BA-203](barriers.md#ba-203) · [BA-207](barriers.md#ba-207) · [BA-208](barriers.md#ba-208) · [BA-212](barriers.md#ba-212) · [BA-215](barriers.md#ba-215)

### EOP-09 · Normality of π

**Project status:** Open · **Evidence of internal progress:** Finite certificate · **Constants:** [BC-08](constants/bc-08.md)

Is π normal in base 10? Is it normal in base 2? Are its digits in each base equidistributed?

- **Open.** Simple normality and normality of π in every integer base.
- **Progress here.** GF-130 certifies three concrete decimal prefix disagreements between BBP and Machin expansions, with sevens at positions 15986, 24933 and 60483; these crossings are its finite component and are a finite certificate that exhibits a disagreement mechanism. Its separate agreement control concerns comparison phases and not π itself. BA-88 and BA-123 record representation limits for first-order hexadecimal and doubling-block representations. BC-08 and BF-24 identify π and the BBP family, and BF-23 is adjacent logarithm work. W1-O1 Section 6 and the classical-denominators manuscript keep simple and full normality open. No repository result bears on asymptotic digit frequencies of π. GF-361 is the finite joint Machin and BBP certificate for 23 binary fractional places. GF-360 and GF-362 supply the enclosure and transition mechanisms. No asymptotic digit distribution of π follows.
- **Results:** [GF-130](results.md#gf-130) · [GF-360](results.md#gf-360) · [GF-361](results.md#gf-361) · [GF-362](results.md#gf-362) · [GF-403](results.md#gf-403) · [GF-406](results.md#gf-406) · [GF-421](results.md#gf-421) · [GF-441](results.md#gf-441)
- **Barriers:** [BA-88](barriers.md#ba-88) · [BA-123](barriers.md#ba-123) · [BA-167](barriers.md#ba-167) · [BA-185](barriers.md#ba-185) · [BA-203](barriers.md#ba-203) · [BA-208](barriers.md#ba-208) · [BA-212](barriers.md#ba-212) · [BA-215](barriers.md#ba-215)

### EOP-10 · Normality of e

**Project status:** Internal analogue only · **Evidence of internal progress:** Lean-supported paper proof · **Constants:** [BC-16](constants/bc-16.md) · [BC-17](constants/bc-17.md) · [BC-18](constants/bc-18.md)

Is e normal in base 10? Is it normal in base 2? Are its digits in each base equidistributed?

- **Open.** Simple normality and normality of e in every integer base.
- **Progress here.** GF-110 proves that factorial carries preserve Shannon and collision information rates between the rational factorial-stage string and the canonical digit string of e. GF-121 gives logarithmic lower counts of mixed pairs in the actual factorial source and a common-lift obstruction. Neither gives a positive information rate or any digit frequency of e. BC-16, BC-17 and BC-18 name e, 1/e and e², and BA-56, BA-61 and BA-87 record the corresponding carry, lift and denominator limits. W1-O1 distinguishes the factorial source from the perturbed factorial sums. GF-362 identifies the equal Padé and continued-fraction centers in the stated e and reciprocal e schedules. GF-366 and GF-369 use the unshifted exponential tail as a reference for shifted factorial sums. These analogues give no asymptotic radix digit frequency of e.
- **Results:** [GF-110](results.md#gf-110) · [GF-121](results.md#gf-121) · [GF-360](results.md#gf-360) · [GF-362](results.md#gf-362) · [GF-366](results.md#gf-366) · [GF-369](results.md#gf-369) · [GF-403](results.md#gf-403) · [GF-406](results.md#gf-406) · [GF-421](results.md#gf-421)
- **Barriers:** [BA-56](barriers.md#ba-56) · [BA-61](barriers.md#ba-61) · [BA-87](barriers.md#ba-87) · [BA-172](barriers.md#ba-172) · [BA-185](barriers.md#ba-185) · [BA-203](barriers.md#ba-203) · [BA-208](barriers.md#ba-208) · [BA-212](barriers.md#ba-212)

### EOP-11 · Explicit normal numbers with bounded partial quotients

**Project status:** Partially resolved · **Evidence of internal progress:** Paper proof · **Constants:** [BC-01](constants/bc-01.md) · [BC-04](constants/bc-04.md)

Are there normal numbers whose continued fraction partial quotients are bounded? Can one name an explicit normal number of bounded type, in any base?

- **Resolved.** Existence of absolutely normal numbers whose partial quotients take only the values 1 and 2, by non-constructive measure arguments: Kaufman 1980 for bounds at least 3, Queffélec and Ramaré 2003 for the alphabet {1, 2}.
- **Open.** A clearly specified named example or closed formula of bounded type proved normal in some base. If explicit means computable, the repository already supplies such numbers, as its progress below states. Proving one specific quadratic irrational normal would supply a named example, whereas the universal assertion about all quadratic irrationals in EOP-07 is stronger.
- **Progress here.** GF-101 gives a computable cap-two generator: an algorithm that selects a computable x with partial quotients in {1, 2} over a computably presented real closed field and yields a computable field tower. Arbitrary elements of that field need not have continued fractions with partial quotients at most 2. GF-46 gives a computable construction at a larger bound, and GF-126 gives a quantitative joint discrepancy result for eligible tuples in the tower. GF-262, BA-17 and BA-32 give related Fourier decay or barrier evidence. BC-01 and BC-04 are candidate named examples, BF-22 is the direct family and BF-25 is adjacent synthetic work. These are algorithmic selections, not named constants, and the existence part is already in the literature. The Track P priority audit distinguishes a computable relative cap-two generator from a named bounded-type constant and from statements of human priority.
- **Results:** [GF-46](results.md#gf-46) · [GF-101](results.md#gf-101) · [GF-126](results.md#gf-126) · [GF-262](results.md#gf-262) · [GF-436](results.md#gf-436)
- **Barriers:** [BA-17](barriers.md#ba-17) · [BA-32](barriers.md#ba-32)

### EOP-12 · Digit laws of the reciprocal Fermat constant and divisibility-chain Lambert series

**Project status:** Partially resolved · **Evidence of internal progress:** Lean-supported paper proof

Let F be the sum over n ≥ 0 of 1/(2^(2^n) + 1), the reciprocal Fermat constant. Is F normal in base 2? What are its binary digit frequencies and its exact binary discrepancy? The same question for the Lambert sums of 1/(b^(a_j) − 1) over a divisibility chain in radix b, where b ≥ 2, a_1 ≥ 2 and each a_(j+1)/a_j is an integer at least 2.

- **Resolved.** Golomb 1963 (irrationality and the Fermat–Lambert transform) and the Sude release of 2026 (binary disjunctivity and nonnormality of F, public Lean evidence not rerun here). In the repository record: GF-298 gives a written proof that F is simply nonnormal in base 2 with ones frequency approximately 0.46298925356543373 and the exact limiting word laws of the reflected Fermat orbit, and GF-342 gives exact word frequencies and nonnormality in the defining radix b for every strict divisibility chain, at the Lean-supported paper proof level.
- **Open.** The exact binary discrepancy beyond the finite enclosure of GF-343, in closed form and with the locations of its exact extremizers; rationality or irrationality of the ones frequency; and the digit laws of Lambert sums whose support is not a divisibility chain with integer quotients at least 2. Independent confirmation and priority review belong in provenance, not in the mathematical open part.
- **Progress here.** GF-298 is a written proof, GF-342 combines a kernel-verified reflection with a written deduction, and GF-343 is a finite rational enclosure of the limiting discrepancy, near 0.2118066834, justified by a separate written grid and tail bound. BA-152 is a direct barrier, BF-15 is adjacent, and BF-27 describes Mahler partition reciprocals. W1-O1 Section 6 distinguishes these results from the factorial denominators in EOP-03 and EOP-04. GF-384 verifies the greedy reflection and the simple-nonnormality cases b ≥ 3 or first period at least 3. GF-385 adds the written binary first-period-two case, exact word counts and discrepancy convergence. GF-387 replays the 27-digit enclosure. GF-373 is a factorial-period Lambert specialization. The exact extremizers and the other questions in the open part remain. Candidate L v2 is the direct updated draft; the earlier draft remains linked for provenance.
- **Results:** [GF-298](results.md#gf-298) · [GF-342](results.md#gf-342) · [GF-343](results.md#gf-343) · [GF-373](results.md#gf-373) · [GF-384](results.md#gf-384) · [GF-385](results.md#gf-385) · [GF-387](results.md#gf-387) · [GF-426](results.md#gf-426) · [GF-432](results.md#gf-432)
- **Barriers:** [BA-152](barriers.md#ba-152) · [BA-204](barriers.md#ba-204)

### EOP-13 · Mahler's question on algebraic numbers in the middle-thirds Cantor set

**Project status:** Open · **Evidence of internal progress:** Open · **Constants:** [BC-01](constants/bc-01.md)

Let C be the middle-thirds Cantor set, the set of real numbers in [0, 1] that have a base-3 expansion using only the digits 0 and 2. Does C contain an irrational algebraic number? Equivalently: is there an irrational algebraic real number whose base-3 expansion uses only the digits 0 and 2?

- **Open.** Existence or nonexistence of an irrational algebraic number in C.
- **Progress here.** An elementary reduction, written in the Phase 46 W1-P2 note and not registered as a result. If an irrational algebraic number a has only finitely many digits 1 in its base-3 expansion, choose m after the last 1 and put y = 3^m a − ⌊3^m a⌋. Then y is an irrational algebraic number in (0, 1) whose base-3 digits all lie in the set 0 and 2, so y lies in C. Conversely an irrational algebraic element of C has a unique ternary expansion, because only ternary fractions have two, and that expansion has no digit 1. The exceptional endpoints, including 1/3 = 0.1 = 0.0222… and 1 = 0.2222… in base 3, are rational. Both directions keep the premise irrational algebraic. So Mahler's question is the digit-1, base-3 case of EOP-14 with opposite polarity: an affirmative answer to this question gives a counterexample to the universal digit statement of EOP-14. The specialization to a fixed number such as the square root of 2 is narrower. No registered result decides it. BC-01 is a specific algebraic candidate and BF-22 collects the algebraic irrationals of the benchmark. The Phase 45 results for numbers algebraic over a transcendental field do not apply, because every number algebraic over the rationals lies in the starting field.
- **Results:** [GF-410](results.md#gf-410) · [GF-428](results.md#gf-428)
- **Barriers:** [BA-186](barriers.md#ba-186) · [BA-205](barriers.md#ba-205) · [BA-206](barriers.md#ba-206)

### EOP-14 · Weak Borel digit-occurrence problem for algebraic irrationals

**Project status:** Open · **Evidence of internal progress:** Open · **Constants:** [BC-01](constants/bc-01.md) · [BC-02](constants/bc-02.md) · [BC-03](constants/bc-03.md) · [BC-04](constants/bc-04.md) · [BC-05](constants/bc-05.md)

Let b ≥ 3 be an integer base and α an irrational real algebraic number. Does every digit 0, 1, …, b − 1 occur infinitely often in the base-b expansion of α? In particular, does each of the digits 0, 1 and 2 occur infinitely often in the ternary expansion of the square root of 2?

- **Open.** Infinite occurrence of every digit, or of any single prescribed digit, in the base-b expansion of any irrational algebraic number when b ≥ 3, including the square root of 2 in base 3. A counterexample would be an irrational algebraic number whose expansion in some base b ≥ 3 omits a digit from some point on. With EOP-13 this case is the missing-digit case for the digit 1 in base 3.
- **Progress here.** No registered result decides any case. The occurrence benchmark registry records the square root of 2 in bases 2, 3 and 10 with their exact scopes: the binary row rests on irrationality, on Bailey, Borwein, Crandall and Pomerance 2004 for the count and on Ridout 1957 for the waiting time, and the ternary and decimal rows are open. GF-101 and GF-94 concern numbers algebraic over a transcendental field and do not apply to numbers algebraic over the rationals. BA-36 and BA-48 record barriers for the normality problem of EOP-07. The distinction from EOP-07 is strict: the present problem asks for no frequency at all, and an affirmative answer to EOP-13 would be a counterexample to its digit-1, base-3 case.
- **Results:** [GF-94](results.md#gf-94) · [GF-101](results.md#gf-101) · [GF-428](results.md#gf-428)
- **Barriers:** [BA-36](barriers.md#ba-36) · [BA-48](barriers.md#ba-48) · [BA-185](barriers.md#ba-185) · [BA-206](barriers.md#ba-206)

### EOP-15 · Irrationality of the sum of 1/(2^n − 1) over an infinite set of exponents

**Project status:** Partially resolved · **Evidence of internal progress:** Paper proof · **Constants:** [BC-37](constants/bc-37.md)

Let A be an infinite set of positive integers. Is the sum over n in A of 1/(2^n − 1) irrational?

- **Resolved.** Erdős 1948, page 63: irrationality of the sum when A is the set of all positive integers. Erdős, Mathematics Student paper, page 222: the case of pairwise coprime A with convergent sum of 1/n, with the removal of coprimality stated without details. Tao and Teräväinen 2025, version 2, Theorem 1.3: the prime case; the prime-power modification is left to the reader in that preprint, and the live tracker reports it as settled. Borwein 1991 and 1992: fixed rational shifts. For A = a + dn with n ≥ 1, write a = a0 + dm with 0 ≤ a0 < d, take q = 2^d and factor out 2^a0. Starting the progression at a different index changes the sum by a finite rational correction. The 1991 author scan states a single constant shift whose sign in Theorem 4 differs from the one in the statement, and the 1992 paper, Theorem 1, covers fixed rational shifts independently, so either gives a proper-support case. In the repository record, W1-O1 Section 6 gives a written proof of irrationality when A is a strict divisibility chain a_1 < a_2 < … with a_1 ≥ 2 and a_(j+1)/a_j an integer at least 2, using the denominator identity of GF-342. The Tao and Teräväinen result is external input, unrefereed, and is not credited to the repository. Ringer (2026), 9.5(ii), 9.8 and Remark 9.10, gives irrationality if the reciprocals of the nonprimes in A or those of the complement have finite sum. This includes the nonsquares. For all prime indices the sum is normal in base two. Every infinite subset of the positive indices p + s for prime p and a fixed nonzero integer s gives an irrational, binary nonnormal sum. The nonsquare support also gives a binary nonnormal sum. See CC-55.
- **Open.** Irrationality for an arbitrary infinite set A remains open when both reciprocal sums diverge. Divergence is only necessary for rationality.
- **Progress here.** GF-342 gives the reflected prefix and the denominator structure of divisibility-chain Lambert sums, with exact word frequencies in the defining radix. GF-384 and GF-385 give kernel-verified and written simple-nonnormality and word-law results for strict chains, with radix 2 as a special case of b ≥ 2. The irrationality of the chain sums follows from the integrality of the scaled partial sums and a tail bound, a Paper proof with no first-in-literature claim, because chains lie in the reciprocal-summable sparse setting. In detail, the integer 2^(a_k) − 1 clears the entire prefix of the sum, and the strictly positive scaled tail is at most 2/(2^(a_k) + 1) and tends to zero, which contradicts a fixed rational denominator. The Phase 46 R2 review checked this argument. BC-37 is the case of A equal to all positive integers. W1-O1 Section 6 distinguishes the subclass from the factorial denominators of EOP-03 and EOP-04.
- **Results:** [GF-342](results.md#gf-342) · [GF-384](results.md#gf-384) · [GF-385](results.md#gf-385) · [GF-425](results.md#gf-425) · [GF-426](results.md#gf-426) · [CC-55](results.md#cc-55)
- **Barriers:** [BA-204](barriers.md#ba-204)

<!-- END OPEN PROBLEMS -->
