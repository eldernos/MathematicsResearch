# Sharp concentration after multiplying a number of finite normality order

Suppose all length-*L* words occur with limiting frequency *b*⁻ᴸ in base *b*. The least positive integer *m* for which multiplication by *m* can send such a number into the numerical translation kernel *K*<sub>*b*</sub> is **bᴸ − 1**. At that threshold the original number can be computable and disjunctive, have exact overlapping normality order *L*, and have limiting discrepancy exactly 2*b*⁻ᴸ. For an arbitrary multiplier, a rational linear program gives the sharp concentration near each fixed radix phase. Larger multipliers can fail. In base 2 at order 3, multiplication by 7 or 17 can give discrepancy 1, while multiplication by 11 or 13 cannot even give limsup discrepancy 1.

## Setup

Let *b* ≥ 2 and *L* ≥ 1 be integers, and put *B* = *b*ᴸ. Write *Tt* = {*bt*} on the circle ℝ/ℤ, and write ‖*u*‖ for distance to the nearest integer. The frequency *f*<sub>N</sub>(*w*) counts the proportion of the first *N* orbit points of *x* in the half-open radix cylinder *I*<sub>w</sub> of the length-*L* word *w*. The expansion of *x* is canonical, i.e. it has no infinite terminal string of *b* − 1. We say *x* is *L*-normal if *f*<sub>N</sub>(*w*) → 1/*B* for all these words. Define *E*<sub>N</sub> = max<sub>w</sub> (*f*<sub>N</sub>(*w*) − 1/*B*). The discrepancy *D*<sub>N</sub>(*y*; *b*) is the supremum of absolute mass errors over half-open intervals in [0, 1). It also equals the supremum of **surplus** mass over oriented half-open circular arcs, by taking complements. We use *D*⁺ for its limsup and *K*<sub>*b*</sub> for the set where *D*<sub>N</sub> → 1.

Fix a positive integer *m*. Factor *m* = *sd* with gcd(*d*, *b*) = 1 and with every prime factor of *s* dividing *b*. Choose *a* ≥ 0 with *s* dividing *b*ᵃ and put *q* = *b*ᵃ/*s*. A fixed phase is a point τ = *k*/(*b* − 1) with 0 ≤ *k* < *b* − 1. Set σ = {*q*τ}, also a fixed phase. These σ run through all fixed phases as τ varies, since gcd(*q*, *b* − 1) = 1.

For a fixed σ form the *d* grid points *p*<sub>j</sub> = (σ + *j*)/*d*, 0 ≤ *j* < *d*. When σ = 0, keep two copies of the circle point 0, represented by 0 and 1. They have digit labels 0<sup>∞</sup> and (*b* − 1)<sup>∞</sup>, respectively, and are both fixed. Every other point has its usual periodic digit expansion. In fact *T* permutes the grid, acting on *j* by *j* ↦ *bj* + (*b* − 1)σ mod *d*. All nonzero grid points in [0, 1) have denominator coprime to *b*, and lie strictly inside their length-*L* cylinders. Use *C* for a cycle of the permutation with the split endpoints, and *A*<sub>w,C</sub> for the number of its states whose first *L* digits form *w*.

## Theorem 1. An exact concentration bound at a positive radius

**Paper proof.** Define the rational number

```math
M_\sigma=\max\left\{\sum_C |C|t_C:\ t_C\ge0,
                  \ \sum_C A_{w,C}t_C\le1/B\quad\text{for every }w\right\}.
```

Take *H* to be any positive common multiple of the cycle lengths for all σ, and set *r* = 1/(4*qB*(*b* − 1)*b*ᴴ⁻¹). For every real *x*, every fixed phase τ and every *N* ≥ 1,

```math
\frac{\#\{0\le n<N:\ \|mb^n x-\tau\|\le r\}}{N}
\ \le\ M_\sigma\left(1+B E_N+\frac{B(a+(H-1)/2)}{N}\right).
\tag{1}
```

For each τ there is a computable disjunctive *L*-normal *x* such that, for **every** fixed radius 0 < *ρ* ≤ *r*, the proportion on the left with radius *ρ* tends to *M*<sub>σ</sub> along all *N*. This is an exact sharp bound in the small-radius limit and throughout a specified interval of positive radii.

**Upper bound.** Mark the indices counted on the left. Put *u*<sub>n</sub> = {*b*ⁿ*x*}. The identity *d b*ᵃ = *qm* gives ‖*d u*<sub>*n*+*a*</sub> − σ‖ ≤ *qr* at a mark. On the circle, the preimage of this closed ball under multiplication by *d* is exactly the union of the radius-*qr*/*d* balls around the grid points. They are disjoint since *qr* < 1/2. Within the ball around 0, assign the left approach to the state 1 and the right approach, including equality, to the state 0.

For 0 ≤ *h* < *H*, the signed displacement of *u*<sub>*n*+*a*+*h*</sub> from *T*ʰ*p* is the original signed displacement multiplied by *b*ʰ, taken modulo one. Its magnitude is at most 1/(4*Bd*(*b* − 1)). A nonendpoint state has distance at least 1/(*Bd*(*b* − 1)) from every boundary *i*/*B*, by the integer numerator of their difference. At a split endpoint, the displacement stays in its assigned side and first or last cylinder. Thus the length-*L* word at the shifted index agrees with the label of *T*ʰ*p*.

Let *J*<sub>C</sub> count the marks assigned to cycle *C*. Averaging over *h* gives exactly (1/*N*)Σ<sub>C</sub> *J*<sub>C</sub>*A*<sub>w,C</sub>/|*C*| as the marked proportion for word *w* per shifted window, since *H* is a multiple of every |*C*|. Each shifted window uses distinct indices, and its total frequency for *w* is at most *f*<sub>N</sub>(*w*) + (*a* + *h*)/*N*, since shifting can add at most *a* + *h* new indices. It follows that the entries *J*<sub>C</sub>/(*N*|*C*|), divided by the factor in parentheses in (1), are feasible in the program. Its objective proves (1).

**Attainment.** The feasible polytope is compact and rational. Each variable is bounded by 1/*B* since its cycle visits some word, and a maximizer can be chosen at a vertex found by solving independent active rational constraints. Choose rational maximizing weights *t*<sub>C</sub>. Regard each length-*L* word as an edge from its length-(*L* − 1) prefix to its length-(*L* − 1) suffix, with a single empty vertex when *L* = 1. The vector with all edge weights 1/*B* is balanced at every vertex, and so is every column *A*<sub>·,C</sub>, since the successive overlapping words around a periodic string form a closed walk. Consequently the residual edge weights 1/*B* − Σ<sub>C</sub>*A*<sub>w,C</sub>*t*<sub>C</sub> form a nonnegative rational circulation. To decompose it, follow positive edges until a vertex repeats, subtract the smallest weight on the resulting directed cycle from each edge of that cycle, and repeat. Conservation ensures a positive outgoing edge whenever the walk arrives on a positive edge. At least one edge disappears at each subtraction. Each directed cycle spells a periodic digit string by the edge overlaps, including loops when *L* = 1.

The result is a finite list of periodic words *v*<sub>i</sub> with per-position weights *u*<sub>i</sub> ≥ 0. It includes the grid cycles with their weights and the residual cycles from the decomposition. The weights satisfy Σ<sub>i</sub>|*v*<sub>i</sub>|*u*<sub>i</sub> = 1, and the weighted length-*L* word counts sum to 1/*B* in every cylinder. Choose a positive integer *Q* clearing the denominators. At stage *j* ≥ 1 concatenate *jQu*<sub>i</sub> copies of each word in succession in a fixed order. After that packet append the *j*-th nonempty base-*b* word in order of length and then lexicographic order. The packet has exactly *jQ* digits. Its internal run boundaries lose at most (*L* − 1) starts per run in the cyclic length-*L* counts. The first *J* stages have Θ(*J*²) digits, O(*J*) run boundaries, and O(*J* log(*J* + 1)) appended digits. An unfinished next stage has O(*J* + log(*J* + 1)) digits. This proves convergence of the *L*-word frequencies along all prefix lengths. The appended words give disjunctivity, so the expansion is canonical and irrational. All steps are effective.

The grid runs occupy proportion *M*<sub>σ</sub>. At starts with at least *K* digits left in one such run, *u*<sub>n</sub> is within *b*⁻ᴷ on the circle of the corresponding state *p*, including either endpoint. Each grid state satisfies {*m p*} = {*s σ*} = {*b*ᵃτ} = τ. For any fixed 0 < *ρ* ≤ *r*, choose *K* with *m b*⁻ᴷ ≤ *ρ*. Only O(*KJ*) starts in the grid runs through stage *J* violate this length requirement. Thus the liminf is at least *M*<sub>σ</sub>, and (1) gives the matching limsup. ∎

## Theorem 2. Exact criterion for maximal discrepancy

**Paper proof.** The following statements are equivalent for a given (*b*, *L*, *m*).

1. Some *L*-normal *x* satisfies *D*⁺(*mx*; *b*) = 1.
2. Some computable disjunctive *L*-normal *x* has *mx* ∈ *K*<sub>*b*</sub>.
3. For some σ, the grid program has *M*<sub>σ</sub> = 1. Equivalently, the equalities Σ<sub>C</sub>*A*<sub>w,C</sub>*t*<sub>C</sub> = 1/*B* are feasible with *t*<sub>C</sub> ≥ 0.

More precisely, every *L*-normal *x* satisfies

```math
D^+(mx;b)\le\max\{1-r/2,\ \max_\sigma M_\sigma\}.
\tag{2}
```

**Proof.** A circular arc of length greater than *r*/2 has surplus at most 1 − *r*/2. If a shorter arc contains more than ⌈*N*/2⌉ orbit indices, two consecutive indices fall in it. For the first of those points *y*, ‖(*b* − 1)*y*‖ = ‖*Ty* − *y*‖ ≤ *r*/2. Hence *y* is within *r*/(2(*b* − 1)) of a fixed τ, and the whole arc is within *r* of τ by the circle triangle inequality. Equation (1) bounds its mass. Every other short arc has mass at most ⌈*N*/2⌉/*N*. Taking the supremum and then limsup gives (2) since *E*<sub>N</sub> → 0 and 1 − *r*/2 ≥ 1/2. This proves 1 ⇒ 3. Summing the constraints gives the equivalence of the two tests in statement 3.

If *M*<sub>σ</sub> = 1, the witness from Theorem 1 has asymptotically all multiplied points within every fixed positive radius of the associated τ. An arc of length 2*ρ* + *ε* can contain the closed radius-*ρ* ball when 2*ρ* + *ε* < 1, so its limiting surplus is 1 − 2*ρ* − *ε*. Letting the radii decrease yields *D*<sub>N</sub>(*mx*; *b*) → 1. Statement 2 implies statement 1. Multiplication by *m* maps the dense orbit of *x* onto a dense orbit of *mx* because it is continuous and surjective on the circle. ∎

## Theorem 3. Sharp threshold, rigidity and arithmetic exclusions

**Paper proof.** If *d* < *B*, then *M*<sub>0</sub> = (*d* + 1)/*B* and *M*<sub>σ</sub> = *d*/*B* for σ ≠ 0. Thus *d* ≥ *B* − 1 is necessary for Theorem 2. At *m* = *B* − 1 the construction has exact order *L* and *D*<sub>N</sub>(*x*; *b*) → 2/*B*. In fact, whenever *d* = *B* − 1 and *D*<sub>N</sub>(*mx*; *b*) → 1 along a subsequence for an *L*-normal *x*, the length-*K* frequencies of *x* along it converge, for every *K*, to the law assigning mass 1/*B* to each of the *B* labeled states of the split zero grid.

**Proof.** For *d* < *B*, consecutive grid points are spaced at distance 1/*d* > 1/*B* in [0, 1], including the split endpoints when present. The states therefore have distinct labels. Each weight is bounded by 1/*B*, and setting all of them to 1/*B* attains the sum of these bounds. If *d* = *B* − 1, then *d* is coprime to *b*, and only σ = 0 can attain 1. Its labeled states are exactly the periodic repetitions of all length-*L* words, with the largest word labeling the state 1. Indeed the point for a repeated word of integer value *j* is *j*/(*B* − 1). Each of its length-(*L* + 1) words repeats the first digit at the last position, which rules out order *L* + 1 for the constructed witness.

For rigidity, fix *K* and choose a radius 0 < *ρ* ≤ *r* sufficiently small that the radius-*qρ*/*d* ball of every periodic state, with the assigned side at 0, has that state's length-*K* label and length-*L* label. Such a radius exists since the nonendpoint states have denominator coprime to *b* and lie off both finite sets of cylinder boundaries. Along the given subsequence choose arcs with surplus tending to 1. Their lengths tend to zero and their masses tend to 1. The adjacent-hit argument of Theorem 2 puts each such arc in a radius-*ρ* ball about some τ for all sufficiently large indices of the subsequence. The bound (1) rules out σ ≠ 0 there, since that finite set of phases has *M*<sub>σ</sub> < 1. Thus all but *o*(*N*) of the points {*b*ⁿ⁺ᵃ*x*}, 0 ≤ *n* < *N*, lie in the chosen split neighborhoods of the zero grid. Each state is the only one in its length-*L* cylinder. Uniformity of these cylinders and the loss of at most 2*a* indices in shifting the window give mass tending to 1/*B* in each state's neighborhood. Their length-*K* labels prove the assertion.

For the discrepancy, any interval differs from a union of whole length-*L* cylinders in at most two boundary cylinders. In measuring surplus, cover by all touched cylinders, each having limiting mass equal to its length, to get an upper bound 2/*B* + o(1) uniform in intervals. Complementation gives the same bound for deficits. The two endpoint states carry 1/*B* each in the limiting symbolic law just proved. For arbitrarily small ε > 0 the union of [0, ε) and [1 − ε, 1) therefore has limiting lower mass at least 2/*B*, by taking sufficiently long constant endpoint words. Its surplus is at least 2/*B* − 2ε in the limit. This gives convergence to 2/*B* along the subsequence, and along all *N* for the constructed witness. ∎

For σ = 0 write *d* = *vB* + *R*, with 1 ≤ *R* < *B*. The nonzero grid has *v* states in each endpoint cylinder. The interior counts are *v* or *v* + 1, with exactly *R* − 1 of the latter. Indeed the number in cylinder *j* is the number of positive integers *i* < *d* in [*jd*/*B*, (*j* + 1)*d*/*B*). The two endpoint counts follow by reflection or direct counting, the interior bounds follow from the interval length, and the number of larger counts follows by summing to *d* − 1. For *R* = 1 and *v* > 0, give each nonzero state weight 1/(*Bv*) and the endpoints zero weight. For *R* = *B* − 1 give all states including the endpoints weight 1/(*B*(*v* + 1)). This proves that *d* ≡ ±1 mod *B* suffices when *d* ≥ *B* − 1.

In binary at *L* ≥ 2, suppose *d* is an odd prime and 2 has order *d* − 1 modulo *d*. Then σ = 0 is the sole fixed phase and the nonzero grid is a single cycle. If *R* = 1 the cap is 1 by the construction above. If *R* > 1 its common state weight *t* must be at most 1/(*B*(*v* + 1)). At fixed *t* the endpoints maximize the objective by each taking 1/*B* − *vt*. The resulting objective 2/*B* + (*d* − 1 − 2*v*)*t* is increasing in *t*, since *B* ≥ 4 and *R* ≥ 3. Therefore the exact cap is (*d* + 1)/(*B*(*v* + 1)). It is 1 exactly for *R* = *B* − 1 in this case. In particular the caps for *d* = 11 and 13 at *B* = 8 are 3/4 and 7/8. These failures coexist with success at 7 and 17.

## Exact checks and scope

- **Finite certificate.** The [independent verifier](../../scripts/phase46_wildcard_sol.py) builds cycles by rational radix iteration, compares with the modular permutation, solves small packing instances by enumerating active constraints in exact arithmetic, checks residual circulation by explicit cycle extraction, and checks a packet against direct rational orbit counts. The finite cap calculations include split and nonsplit phases, radices 2 through 5, and the nonmonotone multiplier examples. The computations certify their stated finite instances. The limiting results follow from the proofs above.
- Lean formalization candidates are the shifted-window incidence inequality, the rational clearance of the split grid from cylinder boundaries, the cycle decomposition of a rational de Bruijn circulation, and the minimum multiplier theorem. The finite incidence and clearance lemmas can be stated before introducing limit measures or any generic-point construction.
- The finite-order notion is used in Airey, Jackson and Mance's *Descriptive Complexity in Cantor Series*. The repository's finite stationary projections cover general rational-matrix discrepancy approximation. The present argument gives a finite exact cap for a concentration event at an explicit positive radius and a sharp multiplier threshold. A targeted literature search leaves priority provisional. Cross-provider AI review is not independent human peer review. The result concerns the class of *L*-normal numbers and makes no classical-constant benchmark claim. [Airey et al.](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/19EAD3B2B426D3826A6DA9405DFB7D81/S0022481221000773a.pdf/descriptive_complexity_in_cantor_series.pdf) · [OP-04](../../docs/results.md#op-04)

## Dead ends

- Counting input cylinders cut by an image arc can give the small-multiplier obstruction. It cannot exclude 11 at binary order 3, where there are already more grid states than cylinders. The obstruction is the equal weight imposed on an entire multiplicative cycle, some of whose cylinders it visits twice.
- Treating 0 as a single canonical cylinder undercounts the preimage. For example, at *b* = 2, *L* = 1 and *m* = 1 the two approaches to 0 are exactly what permits the sharp value 1 while both digits have mass 1/2.
- A first attempt tracked only uninterrupted strings of near-grid hits and discarded the incomplete cycles at their ends. That loses mass at every interruption and does not give the sharp cap for *M*<sub>σ</sub> < 1. Forward averaging of each marked index uses future indices already in the input word counts and recovers the full cycle without this loss.
