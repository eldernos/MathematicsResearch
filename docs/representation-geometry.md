# Arithmetic structure across representations

[Roadmap for Phases 78–83](research-roadmap.md) · [Reciprocal primes](prime-representations.md)

*Research questions · Open unless linked to existing evidence.* For a fixed real number, distinguish its arithmetic properties, the cost of a particular formula and what a specified observer can recover. For example, an approximation may be accurate to a thousand bits while its certified interval crosses a binary boundary. Record both the error and the longest common digit prefix.

## Exceptional multipliers

**Phase 78.** Fix an irrational *x*, an integer base *b* ≥ 2 and a word length *L*. The probability space is a uniform choice of a multiplier in a finite interval of positive integers. A fixed digit in π itself has a definite recurrence statement.

The [Phase 55 literature note](../notes/phase55/w1-q-allbase-priority-astra.md) points to [Alon and Peres, Corollary 7.2 and the following remark](https://web.math.princeton.edu/~nalon/PDFS/Publications2/Uniform%20dilations.pdf#page=26). Apply the density-one statement in base *b*ᴸ for simultaneous recurrence of every aligned block at that fixed length. [GF-505](results.md#gf-505) instead bounds a witness for one word. Seek a **finite, uniform exceptional count**. Keep *L* fixed before taking the limit. Neither result picks *m* = 1 or one multiplier for all lengths.

For an interval of *M* consecutive multipliers let *E* count those for which all sufficiently late blocks avoid a specified set of forbidden words. Let *A*(*k*) count length-*k* strings containing none of those words. Test the bound

~~~math
E\le A(k),\qquad k=1+\lfloor\log_b((b+1)M)\rfloor.
~~~

1. Prove that arbitrarily late *n* satisfy ‖*q bⁿx*‖ ≥ 1/((*b*+1)*M*) simultaneously for 1 ≤ *q* ≤ *M*. Here ‖·‖ is distance to the nearest integer. Otherwise compare successive rational centers with denominators *q*, *q′*. The separation 1/(*qq′*) should force exact successors modulo one. Check wraparound, strictness and *M* = 1.
2. Beyond the last exception for each of the finitely many eventual avoiders, separate their shifted points and inject them into distinct length-*k* words. Distinguish avoiding every member of a set from missing at least one member. For the latter take a union bound.
3. For one excluded digit target the exponent log base *b* of (*b*−1). Check sharpness for *b* ≥ 3 using the isolated copies of *m* in *m* times the sum of *b*<sup>−*j*!</sup> over *j* ≥ 3, then complement for digit zero. In binary both digits recur for every irrational. For a finite forbidden list use the growth rate of *A* and test whether sharpness survives block boundaries.
4. Only after the uniform estimate, vary *L* with *M* or ask if arithmetic hypotheses improve the exceptional exponent. A rational rescaling such as π/17 simply moves the [GF-490](results.md#gf-490) disjunction. Require an explicit extra property to choose a side.

A separate limitations problem is to test Π⁰₂-completeness of recurrence of a specified digit for uniformly total digit programs. Give a reduction and upper bound with the coding and the canonical-expansion promise stated. Do not infer undecidability for an individual constant. Likewise, test any claim about the power of finite-state methods against its exact allowed predicates and parameters.

## Algebraic bases

**Phase 79.** For *x* > 1 and a sufficiently close base β below *x*, use the greedy representation with a leading 1 in the β position and a zero in the units position. If *L* counts fractional zeros before the first nonzero digit, check

~~~math
L=\left\lceil\frac{-\log(x-\beta)}{\log\beta}\right\rceil-1.
~~~

Test equality at powers of β and exclude β = *x*. For an approximant above *x*, reflect both numbers by *t* ↦ *A* − *t* with one fixed integer *A* > *x* + 1. Use the reflected base in the numerator of the score. At fixed degree, prove that the two heights differ by at most a constant factor in either direction.

Take a limsup along distinct real algebraic approximants of degree at most *d* tending to *x*, as their heights increase. Height is the largest absolute coefficient of the primitive minimal polynomial. The proposed score is the zero-run length times the log of the working base divided by the log of the approximant height. Test its equality to 1 + *w*<sub>*d*</sub>⁎(*x*), where the approximation error in Koksma's definition is bounded by height to the power −1 − *w*. For *d* = 1 this recovers the irrationality exponent of an irrational as a limsup, regardless of how poorly a chosen series approximates it.

Compare [Ooto, introduction, equation (1)](https://arxiv.org/pdf/1611.05719) for algebraic degree and [Poëls, introduction and Theorem 1.1](https://arxiv.org/pdf/2405.08341) for transcendental lower bounds. The expected score for degree *r* algebraic inputs is min(*d*+1, *r*), while transcendental inputs have unbounded scores as *d* grows. Treat this as a proposed translation of existing theory. A finite search cannot establish a plateau or unboundedness.

**Research beyond the translation.** Restrict the bases independently of the target, for example to quadratic units in a fixed field, then bound the loss relative to unrestricted degree two. Compare √2, φ, ∛2, π, *e*, ln 2, a Liouville number and a known normal control. Build a comparison table for computability, irrationality exponent, transcendence and finite-state dimension. For each proposed invariant seek a normal and a nonnormal example with the same value or mark the cell open. Derive a height budget for a long predictable prefix and test whether the insertion-cost argument of [BA-36](barriers.md#ba-36) extends. Charge leading coefficients, shifts, polynomial parameters and any side information. For β-normality specify the transformation, admissible language and invariant measure separately from this zero-run experiment.

## Analytic representations

**Phase 80.** The π/*e* example asks what a coefficient sequence reveals beyond its sum. Begin with rational coefficients

~~~math
a_n=\frac{n!}{(2n+1)!!},\qquad
F(z)=\sum_{n\ge0}a_n z^n,\qquad
c_n=\sum_{j=0}^n\frac{(-1)^j}{j!}a_{n-j}.
~~~

Recover *F*(1) = π/2 by Wallis integrals and prove the Cauchy product at 1. Check the second observable *cₙ*/*aₙ* → exp(−2) from *a*<sub>*n*−1</sub>/*aₙ* = 2 + 1/*n*, with summable majorant 3ʲ/*j*!. Then replace exp(−*z*) by

~~~math
B_t(z)=e^{-z}+t(z-1)(1-e^{-z}),\qquad t\in\mathbb Q.
~~~

Test that all products *BₜF* have the same value π/(2*e*) at 1 while the ratio of the new coefficient to *aₙ* tends to *Bₜ*(2), equal to 1 at *t* = 1. The control challenges the claim that a coefficient limit belongs to the represented value. Ask which restrictions on differential equations or rational transformations would make it invariant. Bound reduced denominators and errors separately. A finite table of bad approximants cannot exclude an infinite subsequence of good ones.

For the G-function and E-function literature begin with [Fischler and Rivoal on E-operators](https://arxiv.org/abs/1406.5995) and [their mixed-value results](https://doi.org/10.1016/j.jnt.2024.02.016). Check arithmetic growth, analytic continuation and exceptional evaluation points before applying a theorem. Compare the near-binary weights for π/2 and √2 against the algebraic identity used in [GF-512](results.md#gf-512). Audit integer shifts of hypergeometric parameters, including singular parameters and rational degeneracies. Keep the exponential in its own class. Require a precise definition and a literature audit before asserting any gap for normality of periods or holonomic values.

Keep the series identities independent of any transcendence input. For π/*e* or the pair (*e*, π), separate the elementary consequence of algebraic independence from the [external statement and its verification](https://math.mit.edu/~drew/schanuel/index.html). Recheck the exact version, scope and project evidence policy at use, as in the [Phase 65 addendum](../notes/phase65/w1-add-schanuel-joint-opus.md). A Lean proof accepting a premise leaves that premise visible.

## Joint tails

**Phase 81.** Let *K* be the accumulation set of the vectors of fractional parts of *bⁿX* for a tuple *X* of *d* reals. Write *Sᵣ* for sums modulo one of *r* points independently chosen from *K*. Test the equivalence

> 1 and the coordinates of *X* are linearly independent over the rationals if and only if, for each fixed ε > 0, the positive integers *m* for which *mS_d* is ε-dense in the torus have natural density one.

Start with two coordinates. [GF-560](results.md#gf-560) gives affine spanning and an algebraically independent sparse control. In that control, test whether all single tails lie on the coordinate axes. Shared positions, fixed offsets and independently selected tails have distinct meanings.

- Test the converse by clearing denominators in a rational relation. Find a single fine resolution that excludes coverage for every multiplier.
- For the forward direction, show that every nonzero integer projection of *K* is infinite. For a finite set of Fourier frequencies, thin sequences in *K* so each projection is constant or injective. Prove that the rational rank of the remaining constant frequencies drops at each choice. Bound the number of sequences by *d*.
- Use mean squares over the **same** multiplier for every sequence. Convolve finite samples, then control all boxes of a finite mesh by trigonometric approximation. Keep the mesh fixed while growing the samples and taking the multiplier limit. Compare the exact hypotheses in [Kelly and Lê](https://arxiv.org/abs/1210.2083).

Apply a successful equivalence to (*x*, *x*², …, *x*ᵈ), then to distinct nonconstant monomials of a tuple. An algebraic relation of degree at most *d* should obstruct coverage at that degree. For a quantitative converse, seek explicit separation from bounded-height relations and a finite observation horizon. Distinguish any finite exclusion from algebraic independence.

For an alternative with synchronized digits, test short lists of forms *ax* + *by* by carry automata, starting with ln 2 and ln 3. Test whether adding *x* + *y* and *x* + 2*y* to the two inputs forces at least three recurring decimal digits in one of the four. Then try π and ln 2. Prove a genuine independence hypothesis for each application. A cycle in a graph of allowed joint patterns need not realize an independent pair. Keep separate the cross-base dimension question for two-digit tails in bases 3 and 10. An intersection bound of dimension zero would still leave individual constants undecided.

## Conversion and the search engine

**Phase 82 and beyond.** Seek a bound relating approximation height to exceptional counts or joint coverage. Compare independent integer bases, powers of the same base, algebraic bases and mixed radices. [GF-110](../notes/phase32/factorial-information.md) compares particular factorial-stage rational blocks with ordinary digits of *e*. A proposed extension to logarithmic, near-binary or product series must bound the frequency of boundaries and the number of possible carry corrections anew. Test structural decompositions *x* = *N* + *R* against [BA-83](barriers.md#ba-83) and [BA-84](barriers.md#ba-84) before transferring a normal law.

For π compare base 4 and 16 at aligned cuts, [Zudilin's base-5 computation](https://arxiv.org/abs/2409.10097v2) with multiplier 11, and a native decimal control log(10/9). Check exact truncation and carry errors. Locate a property of the initialized orbit that changes under the multiplier. Stop if the test still proves only a family disjunction. Compare [GF-536](results.md#gf-536) before extending to simultaneous bases.

Use the [arithmetic engine](engine/README.md) and [proof index](engine/proof/README.md) first to identify existing statements, missing premises and replayable examples. Pilot one common record on paper before implementing adapters.

| Record | Required comparison |
| --- | --- |
| Input and representation | Exact target, independently specified base family, formula, order, costs of parameters and any target-dependent choices |
| Approximation | Reduced numerator and denominator, prime factors, certified error interval, guaranteed bits, denominator bits, common digit prefix and boundary crossings |
| Conversion | Arrival positions, active tails, collisions, memory model, carry range and density of changed sites |
| Output | Base, observable, word length, quantifiers, component or full sum, synchronized cuts, positive and negative controls |
| Evidence | Source version, theorem hypotheses, exact checker and replay data when available, unresolved step and smallest counterexample |

Compare representations at equal certified accuracy and equal description budget. Keep a candidate if it improves a bound, separates controls or exposes a missing hypothesis. A search miss records the domain tested. A finite match suggests a conjecture. Only a proof can promote it to an asymptotic conclusion.
