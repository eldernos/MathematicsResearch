# Sources, dependency audit and scope

**Self-review at the Phase 93 dispatch base**
2729126 (full pin in [Replay](Replay.md)). No outside contact or
fresh primary-text inspection in this package. The citations below
report local records and identify checks still needed. No priority
claim. Cross-model review is not independent human peer review.

## The alternative external decay route

**External input, published peer-reviewed paper.** Mosquera and Shmerkin,
*Ann. Acad. Sci. Fenn. Math.* **43** (2018), 823–834,
[Theorem 3.1 and Corollary 3.3 as identified by the dispatch](https://www.acadsci.fi/mathematica/Vol43/vol43pp0823-0834.pdf#page=8).
The [dispatch](../../../docs/phase93-dispatch.md) and
[Phase 27, §5](../../phase27/reciprocal-stoneham-and-algebras.md)
supply the lead. The latter already uses the two inverse examples as
external deductions. They should be treated as standard consequences.

Here is the **precise sufficient specialization to check** against that
article, with stronger domain and sign hypotheses imposed on our side.
Take the non-atomic homogeneous self-similar probability with maps
$u\mapsto u/3$ and $u\mapsto(u+2)/3$, both weights $1/2$, on the real
line, supported in $[0,1]$. For real $F\in C^2(\mathbb R)$ with
$0<c\le F''\le D$ on the line, its image probability has
$|\widehat{F_*\mu}(\xi)|\le A|\xi|^{-\sigma}$ for $|\xi|\ge1$
and some $A<\infty,\sigma>0$. Only the restriction to $[0,1]$
matters. The two first-generation pieces are disjoint and the fixed
points distinct. If a power bound on interval masses is needed, at
$3^{-n-1}<r\le3^{-n}$ an interval of length $r$ meets at most two
level-$n$ pieces, so has mass at most $4r^{\log 2/\log 3}$.

For a local composite $h$ with strictly signed curvature on a closed
cylinder $J_w$, first form $H(v)=h(u_w+3^{-|w|}v)$ on $[0,1]$.
Its first and second derivatives acquire factors $3^{-|w|}$ and
$3^{-2|w|}$ respectively. If curvature is negative replace $H$ by
$-H$. This reflects the output, conjugating the Fourier transform at
real frequencies and preserving magnitude. Extend the resulting function
to each exterior half-line by its second-order Taylor polynomial at the
adjacent endpoint. Values and the first two derivatives match, and the
extended curvature stays between the positive minimum and maximum on
the compact interval. This handles the square root (reflect) and the
reciprocal (keep the sign) without evaluating either at a singularity.
If increasing orientation on the support is desired one may first
reverse the input $v\mapsto1-v$ since complementing the bits preserves
the measure and the sign of curvature. Normalized cylinder restrictions
are exactly these rescaled copies by independence. Unnormalized ones
have the additional mass factor $2^{-|w|}$. No summation of uniform
decay constants over infinitely many cylinders is assumed.

**Citation check still open.** This verifies the mathematical reduction,
not the article's exact wording. The theorem/corollary division, precise
printed domain, sign conventions, general class of measures, quantitative
formula and effectivity of its implicit constant have not been verified
from the original here. Do not infer ineffectivity from that omission.
The route via the quoted publication is conditional on that source
check. [Decay](Decay.md) proves this entire required specialization
directly, including computable constants, and proves the needed
Davenport–Erdős–LeVeque type implication without quoting their general
criterion. No such unchecked clause is a premise of C1–C3.

## Other precedents

* The classical rational arithmetic belongs to the Wall tradition
  (D. D. Wall, *Normal Numbers*, Berkeley thesis, 1949). See the
  [Phase 82 source table](../../phase82/Priority/README.md) for the
  historical citation through J. E. Maxfield and the unverified thesis
  locator. It distinguishes Maxfield's 1952 paper on Pillai's theorem
  from *Normal k-tuples* (1953) on the joint notion. We make no claim
  about which precise rational-affine converse first appears where.
  The requested Aistleitner–Bugeaud attribution is **unverified**.
  No matching joint theorem or locator was established from the local
  record. The separate discrepancy and Liouville precedents in
  [Phase 18](../../phase18/reviews/classical-sources.md) do not supply it.
* G. Rauzy's fixed-base deterministic-translation criterion (1975
  announcement, 1976 article) and C. Manai,
  [*On Normality Preserving Operations*, arXiv:2609.24665v1](https://arxiv.org/html/2609.24665v1),
  Theorems 1.1–1.4, are recorded in the
  [Phase 82](../../phase82/Priority/README.md) and
  [Phase 83](../../phase83/Priority/README.md) audits. Their reported
  broader classification for locally $C^2$ maps on an open interval
  allows constant normal values or nonzero rational slope and a
  completely deterministic translation in the relevant base, in
  every base for the absolute version. Here complete determinism refers
  to entropy zero for every invariant empirical limit of the digit
  orbit. The rational-function universal conclusion is already implied
  by that classification on pole-free intervals. This is context
  from a versioned preprint, with subsequent publication status
  unverified. We do not extend the result to all differentiable maps.
* The same Phase 82 audit records V. Becher and M. G. Madritsch,
  [Acta Arith. 203 (2022), Theorem 1](https://doi.org/10.4064/aa210813-28-1),
  on a computable pair $x,1/x$ both absolutely normal and
  continued-fraction normal. It also records a **still unverified**
  Faruk Temur lead on computable nonnormal reciprocals. Consult that
  audit for related nonlinear measure results of Hochman–Shmerkin
  and Baker–Banaji. No claim of first reciprocal separation, first
  computable separation or first nonlinear image theorem is made.

## Checks on the claims

| Obligation | Verdict and evidence |
| --- | --- |
| Rational affine equivalence and inverse examples | Passed in the [paper proof](README.md), including the reverse implication and endpoint caveat |
| Exact algebraic span, quantification over all images and joint projections | Passed by the rational derivative identity and countable covers in the [main proof](README.md) |
| Effective single-map choice | Passed by [explicit decay](Decay.md), computable tails and positive-mass choices in [Selection](Selection.md) |
| Independent prescribed failures | Passed for finite lists by [uniform frequency control](Several.md), including the limit and selection steps |
| Published quotation as a separate route | Conditional on comparison with the cited primary text |
| Finite controls | [Finite certificate](Replay.md) only, with no test of an infinite limit |

The self-review verdict on the internal mathematical statements is
**proved as written** at paper level. The main limitations are finite
lists for the second construction, rational coefficients for the
symbolic classification, no cost guarantee and no external priority
audit here.
