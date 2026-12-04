# The discrepancy atlas: every threshold, every base and the real line. Σ⁰₂- and Π⁰₃-completeness of all conditions on *D*⁺ and *D*⁻, and the sets {*D*<sub>*N*</sub> → *θ*} for every *θ* ∈ [0, 1]

**Assignment `W1-W2-Wildcard-Sonnet` (Phase 46, Campaign IX, Track W, Protected Wildcard #2, `claude-sonnet-5-5`, `high`).** Deliverables: this note and [`scripts/phase46_wildcard_sonnet.py`](../../scripts/phase46_wildcard_sonnet.py) (exact integers and `Fraction` only; an embedded AST audit rejects float and complex literals, true division, `math`/`random` imports, negative literal exponents, `assert` statements and literal-true checks, and the audit is itself tested on nine forbidden snippets; every check goes through a `require(...)` function, so the script behaves identically under `python` and `python -O`; 4,040 exact checks, about 2 s; replay with `python -B scripts/phase46_wildcard_sonnet.py`). No other file is touched: no registry entry, no benchmark status, no Lean file.

**Epistemic status.** Everything below is a `Paper proof`, except where a named `External input` is invoked (Wadge-completeness of the standard sets *Fin* and *P*₃, the Weyl–Wall characterisation of normality, enumeration facts used only in Corollary F) and the `Finite certificate` items listed in §9. **Cross-provider AI review is not independent human peer review**, and nothing here has been reviewed by anyone. Priority against the literature is *not* established. I know of Ki–Linton (1994), Becher–Heiber–Slaman (2014) and Airey–Jackson–Kwietniak–Mance (generic points in subshifts) only from memory and did not re-read them; their stage-and-burst technique is the family this note belongs to, and §8 states what I believe is and is not new. Read every "new" as "not found in the repository (GF-391, GF-392 and the Phase 45 note are the baseline)".

## 0. Why this theme, and what I discarded

Phase 45 (GF-391, GF-392) fixed the exact Borel levels of three discrepancy classes in **base 2** at the **extreme thresholds**: {*D*⁺ < 1} and {*D*⁻ > 0} are Σ⁰₂-complete and the kernel *K*₂ = {*D*<sub>*N*</sub> → 1} is Π⁰₃-complete. Its §8 left four items open: every base *b* ≥ 3, the real line, the intermediate thresholds, and the matching upper-bound-type classes. The natural worry is that the extreme values were special: at 1 the orbit measure is a point mass, at 0 it is Lebesgue, and a threshold in the middle might sit lower in the hierarchy or higher in the difference hierarchy. The answer below is that **no threshold is special**: every condition of the shape *D*⁺ ⋈ *θ*, *D*⁻ ⋈ *θ* and *D*<sub>*N*</sub> → *θ* has the same complete Borel level in every base, on Cantor space and on [0, 1). The proofs are one engine (de Bruijn bursts that pull the discrepancy down, zero bursts that push it up, inserted at stage times into a background of prescribed discrepancy *θ*).

Discarded leads (so that nobody repeats them):

- *Exact discrepancy of further automatic constants.* Thue–Morse, period-doubling, Rudin–Shapiro, Baum–Sweet, Mephisto Waltz and Tribonacci are already in GF-279 and the algorithmic extension of its extremal-endpoint principle. Nothing to add.
- *Uniform recurrence.* A disjunctive sequence is never uniformly recurrent (the orbit closure of a uniformly recurrent point is a minimal subshift and the full shift is not minimal), so "bounded gaps for every word" is empty among disjunctive reals; the quantitative question (how slowly may the maximal gap of length-*ℓ* words grow) is the main-track occurrence theme (Campaign I), not a wildcard.
- *Joint spectrum* {*D*⁻ = *α*, *D*⁺ = *β*} for 0 < *α* < *β* < 1: an upper bound Π⁰₃ is immediate, but I could not make the two-sided pinning work with one burst scheme. Left `Open` (§10).

## 1. Setting and statements

Fix an integer *b* ≥ 2 and the digit alphabet {0, …, *b* − 1}. For a digit sequence *x* = *x*₁*x*₂… the orbit points are *y*<sub>*n*</sub>(*x*) = Σ<sub>*k*≥1</sub> *x*<sub>*n*+*k*</sub> *b*<sup>−*k*</sup> ∈ [0, 1] (*n* ≥ 0). For a finite multiset *P* ⊂ [0, 1] (a point at 1 is never counted by a half-open interval)

```math
D(P) = \sup_{0 \le u < v \le 1} \Bigl| \tfrac{\#(P \cap [u,v))}{|P|} - (v - u) \Bigr|, \qquad D_N(x) = D(\{y_0(x), \dots, y_{N-1}(x)\}),
```

*D*⁺ = limsup *D*<sub>*N*</sub>, *D*⁻ = liminf *D*<sub>*N*</sub>. For a real *x* ∈ [0, 1) the same quantity is defined from the points {*b*<sup>*n*</sup>*x*} (the canonical expansion has no tail of digits *b* − 1). Borel classes are the usual ones; *complete* means Wadge-complete over zero-dimensional Polish sources (Kechris §22). *P*₃ = {*z* ∈ 2<sup>ℕ×ℕ</sup> : every row of *z* has finitely many 1s} is Π⁰₃-complete and *Fin* = {*z* ∈ 2<sup>ℕ</sup> : finitely many 1s} is Σ⁰₂-complete (Kechris §23.A, `External input`).

**Theorem A (upper bounds, every *b* and every *θ*).** Every *D*<sub>*N*</sub> is continuous on digit space. For every *θ* ∈ [0, 1]:

- {*D*⁺ < *θ*} and {*D*⁻ > *θ*} are Σ⁰₂; {*D*⁺ ≥ *θ*} and {*D*⁻ ≤ *θ*} are Π⁰₂;
- {*D*⁺ ≤ *θ*}, {*D*⁻ ≥ *θ*}, {*D*⁺ = *θ*}, {*D*⁻ = *θ*}, {*D*<sub>*N*</sub> → *θ*} and {lim *D*<sub>*N*</sub> exists} are Π⁰₃; their complements are Σ⁰₃.

**Theorem B (Σ⁰₂ atlas).** For every *b* ≥ 2: (a) for every *θ* ∈ (0, 1], {*D*⁺ < *θ*} is Σ⁰₂-complete; (b) for every *θ* ∈ [0, 1), {*D*⁻ > *θ*} is Σ⁰₂-complete. Their complements {*D*⁺ ≥ *θ*} and {*D*⁻ ≤ *θ*} are Π⁰₂-complete (in particular {*D*⁺ = 1} and {*D*⁻ = 0} are Π⁰₂-complete, hence strictly simpler than the Π⁰₃ sets below).

**Theorem C (Π⁰₃ atlas).** For every *b* ≥ 2 there are continuous maps *g*<sup>↑</sup><sub>*θ*</sub> (*θ* ∈ [0, 1)) and *g*<sup>↓</sup><sub>*θ*</sub> (*θ* ∈ (0, 1]) from 2<sup>ℕ×ℕ</sup> into digit space, with images that are not eventually constant, such that for *z* ∈ 2<sup>ℕ×ℕ</sup>

```math
z \in P_3 \implies D_N\bigl(g_\theta(z)\bigr) \to \theta,
```

and, if some row *m* (counted from 1) of *z* has infinitely many 1s,

```math
D^+\bigl(g^{\uparrow}_\theta(z)\bigr) \ge \theta + 2^{-m-1}(1-\theta) \ \text{ and } \ D^- \le \theta, \qquad D^-\bigl(g^{\downarrow}_\theta(z)\bigr) \le \theta\,(1 - 2^{-m-2}) \ \text{ and } \ D^+ \ge \theta.
```

Consequently, for every *b* ≥ 2 the following sets are **Π⁰₃-complete** (and their complements Σ⁰₃-complete):

| set | *θ* range | reduction |
|---|---|---|
| {*D*<sub>*N*</sub> → *θ*} | 0 ≤ *θ* ≤ 1 | *g*<sup>↑</sup> for *θ* < 1, *g*<sup>↓</sup> for *θ* > 0 |
| {*D*⁺ ≤ *θ*} and {*D*⁺ = *θ*} | 0 ≤ *θ* < 1 | *g*<sup>↑</sup> |
| {*D*⁻ ≥ *θ*} and {*D*⁻ = *θ*} | 0 < *θ* ≤ 1 | *g*<sup>↓</sup> |
| {lim *D*<sub>*N*</sub> exists} | | *g*<sup>↑</sup><sub>1/2</sub> |

The case *θ* = 0 says that the set of *b*-normal numbers, which equals {*D*<sub>*N*</sub> → 0} by Weyl–Wall, is Π⁰₃-complete (Ki–Linton's theorem, reproved here with an explicit reduction). The case *θ* = 1 is the kernel *K*<sub>*b*</sub> (Phase 45 had *b* = 2). The degenerate ranges are trivial: {*D*⁺ ≤ 1} and {*D*⁻ ≥ 0} are everything, {*D*⁺ < 0} and {*D*⁻ > 1} are empty.

**Theorem D (real line).** For every *b* ≥ 2 and each set *S* in Theorems A–C let *S*<sub>ℝ</sub> ⊂ [0, 1) be the set of reals whose canonical expansion lies in *S* (equivalently, the same condition on the orbit {*b*<sup>*n*</sup>*x*}). Then *S*<sub>ℝ</sub> has the same Borel class as *S*, and it is complete for that class. In particular on [0, 1): {*D*⁺ < *θ*}, {*D*⁻ > *θ*} are Σ⁰₂-complete, and {*D*<sub>*N*</sub> → *θ*} is Π⁰₃-complete for every *θ* ∈ [0, 1]. Here [0, 1) is Polish (a G<sub>δ</sub> in ℝ); the sets {*D*⁺ < *θ*}<sub>ℝ</sub> and {*D*⁻ > *θ*}<sub>ℝ</sub> are F<sub>σ</sub> and not G<sub>δ</sub>; the *b*-adic rationals cause no trouble (§6).

**Corollary E (consequences).** For every *b* ≥ 2:

1. *D*⁺ and *D*⁻, as maps from digit space (or from [0, 1)) to [0, 1], are of Baire class exactly 2: they are Baire class ≤ 2 as limits superior and inferior of continuous maps, and not Baire class 1.
2. The sets *L*<sub>*θ*</sub> = {*D*<sub>*N*</sub> → *θ*}, *θ* ∈ [0, 1], are continuum many pairwise disjoint Π⁰₃-complete sets. No limiting value of the discrepancy is "simpler" to certify than another.
3. No set that is Σ⁰₃ (in particular no c.e., co-c.e. or Δ⁰₂ certificate scheme of the form "∃ stage ∀ later stages ∃ finite witness") agrees with any *L*<sub>*θ*</sub> on the programs that name digit sequences (Corollary F).

**Corollary F (effective form).** Fix *b* ≥ 2. Let 𝒱<sub>*b*</sub> be the (Π⁰₂, undecidable) set of programs that are total with values in {0, …, *b* − 1}, and *x*<sub>*e*</sub> the sequence named by *e* ∈ 𝒱<sub>*b*</sub>; all statements are relative to this promise. For every rational *θ*:

1. *A*<sub>*θ*</sub> = {*e* ∈ 𝒱<sub>*b*</sub> : *D*<sub>*N*</sub>(*x*<sub>*e*</sub>) → *θ*} is the trace on 𝒱<sub>*b*</sub> of a Π⁰₃ set, and there is a total computable *h* with values in 𝒱<sub>*b*</sub> such that {*e* : ℕ∖*W*<sub>*e*</sub> infinite} = *h*<sup>−1</sup>(*A*<sub>*θ*</sub>). Hence no Σ⁰₃ set agrees with *A*<sub>*θ*</sub> on 𝒱<sub>*b*</sub>.
2. For every rational *ρ* ∈ [0, 1) there is no computable *g*(*e*, *s*) with lim<sub>*s*</sub> *g*(*e*, *s*) = *D*⁺(*x*<sub>*e*</sub>) for all *e* ∈ 𝒱<sub>*b*</sub> with *D*⁺(*x*<sub>*e*</sub>) ∈ {*ρ*, 1}; and for every rational *ρ* ∈ (0, 1) none with limit *D*⁻(*x*<sub>*e*</sub>) on {*e* ∈ 𝒱<sub>*b*</sub> : *D*⁻(*x*<sub>*e*</sub>) ∈ {0, *ρ*}}.

## 2. Lemmas

All multisets are finite multisets in [0, 1].

**Lemma 1 (Lipschitz; Phase 45, Lemma 1, base free).** If *P* = (*p*<sub>*i*</sub>) and *P*′ = (*p*′<sub>*i*</sub>) have *N* points each and |*p*<sub>*i*</sub> − *p*′<sub>*i*</sub>| ≤ *δ*, then |*D*(*P*) − *D*(*P*′)| ≤ 2*δ*. Consequently every *D*<sub>*N*</sub> is continuous on digit space (the first *n* + *k* digits fix *y*<sub>*n*</sub> up to *b*<sup>−*k*</sup>).

**Lemma 2 (convexity, cell bound, replacement).**

- (a) If *P* is a disjoint union of *P*₁, …, *P*<sub>*s*</sub>, then *D*(*P*) ≤ Σ<sub>*i*</sub> (|*P*<sub>*i*</sub>|/|*P*|) *D*(*P*<sub>*i*</sub>).
- (b) For every *j* ≥ 1, *D*(*P*) ≥ #{*p* ∈ *P* : *p* < *b*<sup>−*j*</sup>}/|*P*| − *b*<sup>−*j*</sup>.
- (c) (*replacement*) If *Q* ⊆ *P* and *R* = *P*∖*Q* (as multisets), then |*D*(*P*) − *D*(*Q*)| ≤ 2|*R*|/|*Q*|.

*Proof.* (a) For an interval *I*, (#(*P* ∩ *I*)/|*P*| − *λ*(*I*)) = Σ (|*P*<sub>*i*</sub>|/|*P*|)(#(*P*<sub>*i*</sub> ∩ *I*)/|*P*<sub>*i*</sub>| − *λ*(*I*)); take absolute values. (b) Use *I* = [0, *b*<sup>−*j*</sup>). (c) By (a) with the pieces *Q*, *R* (and *D*(*R*) ≤ 1), *D*(*P*) ≤ (|*Q*|/|*P*|)*D*(*Q*) + |*R*|/|*P*| ≤ *D*(*Q*) + |*R*|/|*Q*|. Conversely write *g*<sub>*S*</sub>(*I*) = #(*S* ∩ *I*)/|*S*| − *λ*(*I*); then (|*Q*|/|*P*|) *g*<sub>*Q*</sub> = *g*<sub>*P*</sub> − (|*R*|/|*P*|) *g*<sub>*R*</sub>, so |*g*<sub>*Q*</sub>| ≤ (|*P*|*D*(*P*) + |*R*|)/|*Q*|, and *D*(*Q*) − *D*(*P*) ≤ (|*R*|*D*(*P*) + |*R*|)/|*Q*| ≤ 2|*R*|/|*Q*|. ∎

**Lemma 3 (base-*b* de Bruijn blocks).** Let *w* be a cyclic base-*b* de Bruijn word of order *r* (length *b*<sup>*r*</sup>, every *r*-word exactly once cyclically; it exists for every *b*, *r* by an Euler tour of the de Bruijn graph, uniformly computably), and let *B*<sub>*q*</sub>(*r*) = *w*<sup>*q*</sup>·*w*[0..*r* − 2] (length *q**b*<sup>*r*</sup> + *r* − 1). If *B*<sub>*q*</sub>(*r*) occupies digit positions *P* + 1, …, *P* + |*B*|, then the *M* = *q**b*<sup>*r*</sup> points *y*<sub>*P*</sub>, …, *y*<sub>*P*+*M*−1</sub> satisfy *D* ≤ 2*b*<sup>−*r*</sup>, **whatever follows *B***.

*Proof.* Position *P* + *u* (0 ≤ *u* < *M*) reads the cyclic window of *w* at *u* mod *b*<sup>*r*</sup>, so each of the *b*<sup>*r*</sup> prefixes occurs exactly *q* times. If the continuation is not eventually constantly *b* − 1, no point equals a multiple of *b*<sup>−*r*</sup> from above, so it lies in the half-open level-*r* cell of its prefix; each cell holds *q* of the *M* points, hence has *μ* = *λ* = *b*<sup>−*r*</sup>. An interval [*u*, *v*) is a union of whole cells plus at most two partial cells, each contributing a difference of absolute value at most *b*<sup>−*r*</sup>, so |*μ* − *λ*| ≤ 2*b*<sup>−*r*</sup>. A continuation that is eventually all (*b* − 1) is a limit of continuations of the first kind (change a digit at distance *j*; every point moves by at most *b*<sup>−*j*</sup>), so Lemma 1 gives *D* ≤ 2*b*<sup>−*r*</sup> + 2*b*<sup>−*j*</sup> for all *j*. ∎ (For *b* = 2 this is Phase 45 Lemma 3 with 2<sup>1−*r*</sup>; the script checks the failure of the half-open cell count at an all-(*b* − 1) continuation for *b* = 3 and that the bound survives.)

**Lemma 4 (insertion stability).** Let *x* arise from *β* by inserting finite words ("bursts") at positions of *β*, so that every digit of *x* is either a *background* digit (the background digits of *x*, read in order, are exactly *β*) or a burst digit. Fix *N* and *j* ≥ 1. Let *N*′ be the number of background positions among the first *N*, *B* = *N* − *N*′, and *τ* the number of nonempty bursts whose first digit has index at most *N* + *j*. Call a background position *n* < *N* *matched* if the next *j* digits are all background digits, and let *q* be the number of matched positions. Then *q* ≥ *N*′ − *jτ*, and if *q* ≥ 1

```math
\bigl| D_N(x) - D_{N'}(\beta) \bigr| \le 2\,b^{-j} + \frac{2\,(B + 2 j \tau)}{q}.
```

*Proof.* A background position that is not matched has a burst digit among its next *j* digits, so it lies among the *j* positions before some burst start; this gives *q* ≥ *N*′ − *jτ*. A matched position *n* of *x* is the position *n*′ of *β* (the number of background positions before it), and the next *j* digits agree, so |*y*<sub>*n*</sub>(*x*) − *y*<sub>*n*′</sub>(*β*)| ≤ *b*<sup>−*j*</sup>. Let *A* be the *q* matched points of *x* and *Q*′ the corresponding *q* points of *β*, a sub-multiset of {*y*<sub>0</sub>(*β*), …, *y*<sub>*N*′−1</sub>(*β*)}. Lemma 1 gives |*D*(*A*) − *D*(*Q*′)| ≤ 2*b*<sup>−*j*</sup>. Lemma 2(c) gives |*D*<sub>*N*</sub>(*x*) − *D*(*A*)| ≤ 2(*N* − *q*)/*q* and |*D*<sub>*N*′</sub>(*β*) − *D*(*Q*′)| ≤ 2(*N*′ − *q*)/*q*, with *N* − *q* ≤ *B* + *jτ* and *N*′ − *q* ≤ *jτ*. ∎

**Lemma 5 (backgrounds of prescribed discrepancy).** For each *b* ≥ 2 and *θ* ∈ [0, 1] there is a computable-from-*θ* sequence *β*<sub>*θ*</sub> = *β*<sub>*θ*</sub>(*b*) with infinitely many zeros and infinitely many nonzero digits such that

- (i) *D*<sub>*N*</sub>(*β*<sub>*θ*</sub>) → *θ*;
- (ii) for every fixed *J* ≥ 1, liminf<sub>*N*</sub> #{*n* < *N* : the digits *n* + 1, …, *n* + *J* of *β*<sub>*θ*</sub> are all 0}/*N* ≥ *θ*.

*Construction (*θ* < 1).* Put *ρ* = *θ*/(1 − *θ*), and for *k* = 1, 2, … let *r*<sub>*k*</sub> = *k* + 1, *a*<sub>*k*</sub> = ⌊*ρ* *b*<sup>*r*<sub>*k*</sub></sup>⌋, *w*<sub>*k*</sub> a base-*b* de Bruijn word of order *r*<sub>*k*</sub>, and the *unit*

```math
U_k = 0^{a_k}\; w_k\; w_k[0..r_k-2], \qquad \ell_k = |U_k| = a_k + b^{r_k} + r_k - 1 .
```

Let *L*<sub>0</sub> = 0, *m*<sub>*k*</sub> = max(1, ⌈*k* *L*<sub>*k*−1</sub>/*ℓ*<sub>*k*</sub>⌉), *β*<sub>*θ*</sub> = *V*₁*V*₂⋯ with *V*<sub>*k*</sub> = *U*<sub>*k*</sub><sup>*m*<sub>*k*</sub></sup> and *L*<sub>*k*</sub> = *L*<sub>*k*−1</sub> + *m*<sub>*k*</sub>*ℓ*<sub>*k*</sub>. For *θ* = 1 let *β*₁ = 0 1 0² 1 0³ 1 ⋯ (blocks 0<sup>*k*</sup>1).

*Proof.* **Parameters.** *a*<sub>*k*</sub> ∈ ((*ρ* *b*<sup>*r*</sup> − 1), *ρ* *b*<sup>*r*</sup>] gives 0 ≤ *θ* − *a*<sub>*k*</sub>/*ℓ*<sub>*k*</sub> ≤ *r*<sub>*k*</sub>/*ℓ*<sub>*k*</sub> (since *θℓ*<sub>*k*</sub> − *a*<sub>*k*</sub> lies in [*θ*(*r*<sub>*k*</sub> − 1), *θ*(*r*<sub>*k*</sub> − 1) + 1 − *θ*); checked exactly by the script for every stage up to length 2·10⁵ in seven (*b*, *θ*) cases), so *a*<sub>*k*</sub>/*ℓ*<sub>*k*</sub> → *θ* and (*r*<sub>*k*</sub> − 1)/*ℓ*<sub>*k*</sub> → 0; *L*<sub>*k*</sub> ≥ (*k* + 1)*L*<sub>*k*−1</sub>, so *L*<sub>*k*</sub> ≥ (*k* + 1)!/2 grows factorially, while *ℓ*<sub>*k*</sub> ≤ *b*<sup>*k*+1</sup>/(1 − *θ*) + *k* grows only exponentially; hence *k**ℓ*<sub>*k*</sub>/*L*<sub>*k*−1</sub> → 0.

**Classification of the orbit points.** Take a prefix of length *N* with *L*<sub>*k*−1</sub> ≤ *N* < *L*<sub>*k*</sub>. In a *completed* unit of stage *s* the *b*<sup>*r*<sub>*s*</sub></sup> positions that start the copy of *w*<sub>*s*</sub> read cyclic windows of *w*<sub>*s*</sub> inside the unit (the *r* − 1 appended letters supply the wrap-around), so by Lemma 3 (with *q* = 1) their points have *D* ≤ 2*b*<sup>−*r*<sub>*s*</sub></sup>. The remaining points are of three kinds: the *a*<sub>*s*</sub> zero-run positions, the *r*<sub>*s*</sub> − 1 trailing positions, and the points of the one incomplete unit (at most *ℓ*<sub>*k*</sub> < *N*/*k* of them).

**(i) upper bound.** Put *c*<sub>*N*</sub> = the number of completed units. By Lemma 2(a) (every non-de-Bruijn point gets weight 1)

```math
D_N(\beta_\theta) \le \frac{2\,c_N + N - \sum_{\text{completed } s} b^{r_s}}{N}
= \frac{1}{N}\Bigl(2c_N + \sum_{\text{completed}} (a_s + r_s - 1) + (\text{incomplete part})\Bigr),
```

which the script checks exactly at every stage end and many other *N* (§9). The units of stages ≤ *s*₀ contribute at most *L*<sub>*s*₀</sub>/*N* → 0, and a unit of a later stage contributes *a*<sub>*s*</sub> + *r*<sub>*s*</sub> − 1 ≤ (*θ* + *ε*)*ℓ*<sub>*s*</sub> and 2/*ℓ*<sub>*s*</sub> ≤ *ε*; with the incomplete part this gives limsup *D*<sub>*N*</sub> ≤ *θ*.

**(ii) and the lower bound.** A zero-run position of a completed unit with at least *J* zeros ahead (all but the last *J* of the run) has first digits 0<sup>*J*</sup>, so (Lemma 2(b)) #{*n* < *N* : first *J* digits 0} ≥ Σ<sub>completed</sub> (*a*<sub>*s*</sub> − *J*)<sup>+</sup>, whose ratio to *N* tends to *θ*; this is (ii). Lemma 2(b) then gives liminf *D*<sub>*N*</sub> ≥ *θ* − *b*<sup>−*J*</sup> for every *J*, so *D*<sub>*N*</sub> → *θ*.

*θ* = 1: the prefix of length *N* contains at most √(2*N*) + 2 ones, and each one spoils at most *J* positions, so the count in (ii) is at least *N* − *J*(√(2*N*) + 2) and *D*<sub>*N*</sub> ≥ 1 − *o*(1) − *b*<sup>−*J*</sup>; the upper bound *D*<sub>*N*</sub> ≤ 1 is trivial. For *θ* = 0 the zero runs are empty and *β*₀ is built from de Bruijn units only. ∎

## 3. Proof of Theorem A

By Lemma 1 each set {*D*<sub>*N*</sub> ≤ *c*} and {*D*<sub>*N*</sub> ≥ *c*} is closed and each {*D*<sub>*N*</sub> < *c*}, {*D*<sub>*N*</sub> > *c*} is open (these are preimages under a continuous map). Then

```math
\{D^+ < \theta\} = \bigcup_{i \ge 1} \bigcup_{N_0} \bigcap_{N \ge N_0} \{D_N \le \theta - \tfrac1i\}, \qquad \{D^+ \le \theta\} = \bigcap_{i \ge 1} \bigcup_{N_0} \bigcap_{N \ge N_0} \{D_N \le \theta + \tfrac1i\},
```

and dually {*D*⁻ > *θ*} (∪∪∩ with {*D*<sub>*N*</sub> ≥ *θ* + 1/*i*}) and {*D*⁻ ≥ *θ*} (∩∪∩ with {*D*<sub>*N*</sub> ≥ *θ* − 1/*i*}); the first are Σ⁰₂ and the second Π⁰₃. Further {*D*⁺ ≥ *θ*} = ∩<sub>*i*</sub> ∩<sub>*N*₀</sub> ∪<sub>*N*≥*N*₀</sub> {*D*<sub>*N*</sub> > *θ* − 1/*i*} is Π⁰₂ and {*D*⁻ ≤ *θ*} likewise. {*D*<sub>*N*</sub> → *θ*} = {*D*⁺ ≤ *θ*} ∩ {*D*⁻ ≥ *θ*} is Π⁰₃, {*D*⁺ = *θ*} = {*D*⁺ ≤ *θ*} ∩ {*D*⁺ ≥ *θ*} and {*D*⁻ = *θ*} are Π⁰₃, and {lim *D*<sub>*N*</sub> exists} = ∩<sub>*i*</sub> ∪<sub>*N*₀</sub> ∩<sub>*N*,*N*′≥*N*₀</sub> {|*D*<sub>*N*</sub> − *D*<sub>*N*′</sub>| ≤ 1/*i*} is Π⁰₃. Complements follow. ∎

## 4. Proof of Theorem B

Fix *b* and a threshold. The reductions take *z* ∈ 2<sup>ℕ</sup> to *f*(*z*) = *U*₁*U*₂⋯ with *L*<sub>0</sub> = 0 and *L*<sub>*k*</sub> = |*U*₁⋯*U*<sub>*k*</sub>|:

- if *z*<sub>*k*</sub> = 0, *U*<sub>*k*</sub> is the next two unused digits of a background *β*<sub>*ρ*</sub> (the unused digits are consumed consecutively across stages);
- if *z*<sub>*k*</sub> = 1, *U*<sub>*k*</sub> is a *burst*: type **zero**, 0<sup>*k*(*L*<sub>*k*−1</sub>+2)</sup>; type **de Bruijn**, *B*<sub>*q*</sub>(*k*) with *q* = max(1, ⌈*k* *L*<sub>*k*−1</sub>/*b*<sup>*k*</sup>⌉) (Lemma 3 with *r* = *k*).

Each stage has length at least 2, so *L*<sub>*k*</sub> ≥ 2*k*; *f* is continuous and computable for computable *ρ*, with infinitely many zeros and nonzero digits (the burst-free parts come from *β*<sub>*ρ*</sub>).

*Members (z ∈ Fin).* After the last burst the sequence is a finite prefix of length *s* followed by a tail *β*<sub>*ρ*</sub>[*p* + 1, …) of the background. Its orbit points are *y*<sub>*p*+*i*</sub>(*β*<sub>*ρ*</sub>), *i* ≥ 0. Writing *D*<sub>*p*+*N*−*s*</sub>(*β*<sub>*ρ*</sub>) = *D*(*P*) for *P* ⊃ *Q* = the points *y*<sub>*p*</sub>, …, and applying Lemma 2(c) twice (the first *p* points of *P*, the *s* prefix points added to *Q*) gives |*D*<sub>*N*</sub>(*f*(*z*)) − *D*<sub>*p*+*N*−*s*</sub>(*β*<sub>*ρ*</sub>)| ≤ 2(*p* + *s*)/(*N* − *s*) → 0. By Lemma 5, *D*<sub>*N*</sub>(*f*(*z*)) → *ρ*.

*Non-members, zero type.* For each of the infinitely many *k* with *z*<sub>*k*</sub> = 1, let *L* = *L*<sub>*k*−1</sub> ≥ 2(*k* − 1) ≥ *k* and *N* = *L* + *k*(*L* + 2) = (*k* + 1)*L* + 2*k*. Every *n* with *L* ≤ *n* ≤ *L* + *k*(*L* + 2) − *k* has its next *k* digits inside the zero burst, so *y*<sub>*n*</sub> < *b*<sup>−*k*</sup>. Lemma 2(b) gives

```math
D_N \ge \frac{k(L+2) - k}{N} - b^{-k} = 1 - \frac{L + k}{(k+1)L + 2k} - b^{-k} \ge 1 - \frac{2}{k+1} - b^{-k},
```

so *D*⁺ = 1.

*Non-members, de Bruijn type.* For *z*<sub>*k*</sub> = 1, *L* = *L*<sub>*k*−1</sub>, *N* = *L* + *q* *b*<sup>*k*</sup> with *q* *b*<sup>*k*</sup> ≥ *kL*, so *L*/*N* ≤ 1/(*k* + 1). The first *L* points have *D* ≤ 1; the next *q* *b*<sup>*k*</sup> are the points of Lemma 3 (their windows end inside the block), with *D* ≤ 2*b*<sup>−*k*</sup>. Lemma 2(a): *D*<sub>*N*</sub> ≤ 1/(*k* + 1) + 2*b*<sup>−*k*</sup> → 0, so *D*⁻ = 0.

*Conclusion.* (a) For *θ* ∈ (0, 1] take the zero type and *ρ* = *θ*/2: *z* ∈ *Fin* ⟹ *D*⁺ = *θ*/2 < *θ*, and *z* ∉ *Fin* ⟹ *D*⁺ = 1 ≥ *θ*. (b) For *θ* ∈ [0, 1) take the de Bruijn type and *ρ* = (1 + *θ*)/2: *z* ∈ *Fin* ⟹ *D*⁻ = *ρ* > *θ*, *z* ∉ *Fin* ⟹ *D*⁻ = 0 ≤ *θ*. So *Fin* reduces continuously to the sets, which are Σ⁰₂ by Theorem A; *Fin* is Σ⁰₂-complete. The complements are Π⁰₂-complete. ∎

## 5. Proof of Theorem C

**Construction.** Fix *b* and *θ*, and let *β* = *β*<sub>*θ*</sub>(*b*). Fix the diagonal bijection *t* ↦ (*m*<sub>*t*</sub>, *n*<sub>*t*</sub>) of ℕ≥1 onto ℕ≥1 × ℕ≥1 (the script checks it is injective on 2000 stages and covers 38 diagonals). Given *z*, define stages *t* = 1, 2, … with *L*<sub>0</sub> = 0:

- the *chunk* *C*<sub>*t*</sub>: the next *φ*<sub>*t*</sub> = *t*(*L*<sub>*t*−1</sub> + 1) unused digits of *β* (consecutively across stages); put *P*<sub>*t*</sub> = *L*<sub>*t*−1</sub> + *φ*<sub>*t*</sub> = (*t* + 1)*L*<sub>*t*−1</sub> + *t*;
- if *z*(*m*<sub>*t*</sub>, *n*<sub>*t*</sub>) = 1, a *burst* *B*<sub>*t*</sub> (otherwise empty); with *m* = *m*<sub>*t*</sub>: for **↑** *B*<sub>*t*</sub> = 0<sup>*ζ*<sub>*t*</sub></sup>, *ζ*<sub>*t*</sub> = ⌈*P*<sub>*t*</sub>/(2<sup>*m*+1</sup> − 1)⌉; for **↓** *B*<sub>*t*</sub> = *B*<sub>*q*</sub>(*r*) with *r* = max(2, the largest *r* with *b*<sup>2*r*</sup> ≤ *P*<sub>*t*</sub>) and *q* = ⌈*P*<sub>*t*</sub>/((2<sup>*m*+1</sup> − 1)*b*<sup>*r*</sup>)⌉.

*g*<sup>↑</sup><sub>*θ*</sub>(*z*) and *g*<sup>↓</sup><sub>*θ*</sub>(*z*) are the concatenations. They are continuous (stage *t* depends on finitely many coordinates), computable for computable *θ*, and contain *β*, so they are not eventually constant. Write |*B*<sub>*t*</sub>| for the length of the burst of stage *t* (*ζ*<sub>*t*</sub> for ↑). Then *L*<sub>*t*</sub> ≥ *P*<sub>*t*</sub> ≥ (*t* + 1)*L*<sub>*t*−1</sub> + *t*, so *L*<sub>*t*</sub> ≥ *t*! and *L*<sub>*s*</sub> ≥ 2*L*<sub>*s*−1</sub>, whence Σ<sub>*s*<*t*</sub> *L*<sub>*s*</sub> ≤ 2*L*<sub>*t*−1</sub>. In both types the burst has size ≥ *P*<sub>*t*</sub>/(2<sup>*m*+1</sup> − 1) (for ↓ the de Bruijn part *q**b*<sup>*r*</sup>), so its share of *P*<sub>*t*</sub> + |*B*<sub>*t*</sub>| is at least 2<sup>−*m*−1</sup> up to lower-order terms, and at most *P*<sub>*t*</sub>/(2<sup>*m*+1</sup> − 1) + *b*<sup>*r*</sup> + *r* (using *b*<sup>*r*</sup> ≤ √*P*<sub>*t*</sub>).

**(a) Members: *z* ∈ *P*₃ ⟹ *D*<sub>*N*</sub> → *θ*.** Fix *m*₀. Only finitely many stages fire in rows ≤ *m*₀; choose *t*₀ beyond them, with *P*<sub>*t*</sub> large for *t* ≥ *t*₀. For a burst in row *m* ≥ *m*₀ + 1 at stage *s* ≥ *t*₀, |*B*<sub>*s*</sub>| ≤ 2<sup>−*m*₀</sup>*P*<sub>*s*</sub>. For *N* with *L*<sub>*t*−1</sub> < *N* ≤ *L*<sub>*t*</sub> the burst mass *B*(*N*) among the first *N* digits satisfies *B*(*N*) ≤ *C*₀ + Σ<sub>*t*₀≤*s*<*t*</sub> 2<sup>−*m*₀</sup>*P*<sub>*s*</sub> + 2<sup>−*m*₀</sup>*N* ≤ *C*₀ + 3·2<sup>−*m*₀</sup>*N* (*C*₀ = *L*<sub>*t*₀</sub>; the current stage contributes only if *N* > *P*<sub>*t*</sub>). As *m*₀ is arbitrary, *B*(*N*)/*N* → 0. There are at most *t* + 1 bursts before *N* + *t*, and *t* = *o*(log *N*) because *N* > (*t* − 1)!. Apply Lemma 4 with *j* = *t*: |*D*<sub>*N*</sub>(*g*(*z*)) − *D*<sub>*N*′</sub>(*β*)| ≤ 2*b*<sup>−*t*</sup> + 2(*B*(*N*) + 2*t*(*t* + 1))/*q* → 0 (*q* ≥ *N* − *B*(*N*) − *t*(*t* + 1)), with *N*′ = *N* − *B*(*N*) → ∞, so *D*<sub>*N*</sub>(*g*(*z*)) → *θ* by Lemma 5(i).

**(b) Pre-burst values.** For every stage *t*, Lemma 4 with *N* = *P*<sub>*t*</sub>, *j* = *t* and *B*(*P*<sub>*t*</sub>) ≤ *L*<sub>*t*−1</sub> ≤ *P*<sub>*t*</sub>/(*t* + 1) gives *D*<sub>*P*<sub>*t*</sub></sub>(*g*(*z*)) = *θ* + *o*(1) as *t* → ∞, **for every** *z*. Hence *D*⁻(*g*<sup>↑</sup>) ≤ *θ* and *D*⁺(*g*<sup>↓</sup>) ≥ *θ* for every *z*.

**(c) ↑ non-members.** Let row *m* have infinitely many 1s and take the stages *t* where *z*(*m*<sub>*t*</sub>, *n*<sub>*t*</sub>) = 1 and *m*<sub>*t*</sub> = *m*. Put *N* = *P*<sub>*t*</sub> + *ζ*<sub>*t*</sub> and fix *J*. The zero burst contains at least *ζ*<sub>*t*</sub> − *J* positions whose next *J* digits are zeros. Among the *N*″ = *P*<sub>*t*</sub> − *B*<sub>&lt;*t*</sub> background positions (*B*<sub>&lt;*t*</sub> ≤ *L*<sub>*t*−1</sub>), all but at most *Jτ* (*τ* ≤ *t*) are matched with a position of *β* with the same first *J* digits, and by Lemma 5(ii) at least (*θ* − *ε*)*N*″ of the positions of *β* below *N*″ start with 0<sup>*J*</sup>. Hence, with *φ* = *ζ*<sub>*t*</sub>/*N* ≥ 2<sup>−*m*−1</sup> and Lemma 2(b),

```math
D_N(g^{\uparrow}_\theta(z)) \ \ge\ \frac{(\zeta_t - J) + (\theta-\varepsilon) N'' - J t}{N} - b^{-J}\ \ge\ \theta + \varphi(1-\theta) - b^{-J} - o(1),
```

and since *φ* ↦ *θ* + *φ*(1 − *θ*) increases (*θ* < 1), *D*⁺ ≥ *θ* + 2<sup>−*m*−1</sup>(1 − *θ*) − *b*<sup>−*J*</sup> for every *J*. Let *J* → ∞.

**(d) ↓ non-members.** At the same kind of stage let *N* = *P*<sub>*t*</sub> + |*B*<sub>*t*</sub>|. The points of *x* below *P*<sub>*t*</sub> are exactly those of *D*<sub>*P*<sub>*t*</sub></sub> (b); the next *q* *b*<sup>*r*</sup> points have *D* ≤ 2*b*<sup>−*r*</sup> by Lemma 3 (the windows end inside *B*<sub>*t*</sub>); the last *r* − 1 points get weight 1. With *φ*′ = *q**b*<sup>*r*</sup>/*N* ≥ 2<sup>−*m*−2</sup> for large *t*, Lemma 2(a) gives

```math
D_N \le (1-\varphi')\,(\theta + o(1)) + 2b^{-r} + \tfrac{r}{N} \le \theta(1 - 2^{-m-2}) \quad \text{eventually},
```

because *θ* > 0 and *r* → ∞. So *D*⁻ ≤ *θ*(1 − 2<sup>−*m*−2</sup>).

**Conclusion.** (a) and (c) show that *g*<sup>↑</sup><sub>*θ*</sub> reduces *P*₃ to {*D*<sub>*N*</sub> → *θ*}, {*D*⁺ ≤ *θ*} and {*D*⁺ = *θ*} (members have *D*<sup>±</sup> = *θ*, non-members *D*⁺ > *θ*); with (b), a non-member has *D*⁻ ≤ *θ* < *D*⁺, so it also reduces *P*₃ to {lim *D*<sub>*N*</sub> exists} (*θ* = 1/2). (a), (d) show that *g*<sup>↓</sup><sub>*θ*</sub> reduces *P*₃ to {*D*⁻ ≥ *θ*}, {*D*⁻ = *θ*} and {*D*<sub>*N*</sub> → *θ*}. Theorem A supplies the upper bounds, and *P*₃ is Π⁰₃-complete. ∎

## 6. Proof of Theorem D

Let π : {0, …, *b* − 1}<sup>ω</sup> → [0, 1], π(*x*) = Σ *x*<sub>*k*</sub>*b*<sup>−*k*</sup>, a continuous surjection of a compact space, injective off the countable set of sequences ending in 0<sup>∞</sup> or (*b* − 1)<sup>∞</sup>; let *E* be the *b*-adic rationals in [0, 1) and *C*₀ the sequences with infinitely many digits ≠ 0 and infinitely many digits ≠ *b* − 1. Then π restricted to *C*₀ is a homeomorphism onto [0, 1)∖*E* (digits are locally constant at non-*b*-adic points) and the set [0, 1)∖*E* is G<sub>δ</sub>.

**Both expansions of a *b*-adic rational have *D*<sub>*N*</sub> → 1.** If *x* ends in 0<sup>∞</sup> the orbit points are 0 from some position on, so *D*<sub>*N*</sub> ≥ (*N* − *e*)/*N*, using [0, *ε*); if *x* ends in (*b* − 1)<sup>∞</sup> they equal 1 from some position on, never counted by a half-open interval, so [0, 1) gives *D*<sub>*N*</sub> ≥ 1 − *e*/*N*. (The script checks both for *b* = 2, 3, 4.)

*Σ⁰₂ sets.* {*D*⁺ < *θ*} (*θ* ≤ 1) contains neither expansion of any *b*-adic rational, and {*D*⁻ > *θ*} (*θ* < 1) contains both. In either case the set *S* ⊂ digit space is saturated for π, so *S*<sub>ℝ</sub> = π(*S*) ∩ [0, 1), and π maps each compact piece of the F<sub>σ</sub> set *S* to a compact set: *S*<sub>ℝ</sub> is F<sub>σ</sub>. (A naive count of *D*<sub>*N*</sub> on [0, 1) gives only Σ⁰₃, because each *D*<sub>*N*</sub> is merely right-continuous there; saturation is what saves the level.)

*Π⁰₃ and Σ⁰₃ sets.* *S*<sub>ℝ</sub> = π(*S* ∩ *C*₀) ∪ (*S*<sub>ℝ</sub> ∩ *E*). The first set is a homeomorphic image of a Π⁰₃ (resp. Σ⁰₃) subset of *C*₀, inside the G<sub>δ</sub> subspace [0, 1)∖*E*, hence Π⁰₃ (resp. Σ⁰₃) in [0, 1); the second is countable, hence Σ⁰₂ ⊂ Π⁰₃ and ⊂ Σ⁰₃.

*Hardness.* Every reduction *f*, *g*<sup>↑</sup>, *g*<sup>↓</sup> of Theorems B and C takes values in *C*₀, so π∘*f* is a continuous map into [0, 1) with *z* ∈ source set ⟺ π(*f*(*z*)) ∈ *S*<sub>ℝ</sub>. Complements are handled as before. ∎

## 7. Proof of Corollaries E and F

**Corollary E.** (1) A Baire class 1 map has F<sub>σ</sub> preimages of open sets. {*D*⁺ > *θ*} (*θ* ∈ [0, 1)) is Σ⁰₃-complete (Theorem C, complement of {*D*⁺ ≤ *θ*}), hence not F<sub>σ</sub>; the same for {*D*⁻ < *θ*}, *θ* ∈ (0, 1]. (2) is Theorem C. (3) follows from Corollary F.

**Corollary F.** The maps *f*, *g*<sup>↑</sup>, *g*<sup>↓</sup> are uniformly computable for rational *θ* (the background *β*<sub>*θ*</sub>, the stage lengths, de Bruijn words and bursts are computable) and their outputs are always valid codes. With *W*<sub>*e*,*s*</sub> the stage-*s* approximation of the *e*-th c.e. set, put *z*<sub>*e*</sub>(*m*, *n*) = 1 iff the *m*-th smallest element of ℕ∖*W*<sub>*e*,*n*+1</sub> differs from that of ℕ∖*W*<sub>*e*,*n*</sub>; the rows of *z*<sub>*e*</sub> are all finite exactly when ℕ∖*W*<sub>*e*</sub> is infinite (the *m*-th complement element is bounded exactly when at least *m* elements stay missing forever, and a non-decreasing bounded integer sequence changes finitely often). Then *h*(*e*) = code of *g*<sub>*θ*</sub>(*z*<sub>*e*</sub>) reduces the Π⁰₃-complete set {*e* : ℕ∖*W*<sub>*e*</sub> infinite} to *A*<sub>*θ*</sub>. The Π⁰₃ upper bound on 𝒱<sub>*b*</sub> is Phase 45 §6 (*D*<sub>*N*</sub> of a valid code is a uniformly computable real, so each weak test has a Π⁰₁ extension). A Π⁰₃-complete set is not Σ⁰₃ (hierarchy theorem), which gives (1). For (2) let *h*<sub>1</sub>(*e*) be the code of the Theorem B(a) reduction with *ρ* applied to *z*<sub>*e*</sub> (*z*<sub>*e*</sub>(*k*) = 1 iff *W*<sub>*e*,*k*+1</sub> ≠ *W*<sub>*e*,*k*</sub>), so *D*⁺(*x*<sub>*h*<sub>1</sub>(*e*)</sub>) = *ρ* if *W*<sub>*e*</sub> is finite and 1 otherwise. A computable *g* with lim *g*(*e*, *s*) = *D*⁺ on this family yields the computable guesses [*g*(*h*<sub>1</sub>(*e*), *s*) < (1 + *ρ*)/2], which stabilise to the characteristic function of the Σ⁰₂-complete set *Fin*<sub>ω</sub>; by the limit lemma it would be Δ⁰₂, a contradiction. For *D*⁻ use the de Bruijn type with the values 0 and *ρ* and the cut *ρ*/2. ∎

## 8. Comparison and priority

- **Phase 45 (GF-391, GF-392).** Theorem B at (*b*, *θ*) = (2, 1) for {*D*⁺ < 1} and (2, 0) for {*D*⁻ > 0}, Theorem C at (*b*, *θ*) = (2, 1), and the two-value promise statements (*ρ* = 2/3) are the base-2 extreme cases of what is proved here. The new content is: every base, every intermediate threshold, the Π⁰₃ levels of {*D*⁺ ≤ *θ*} and {*D*⁻ ≥ *θ*} for 0 < *θ* < 1 (at the extremes these are the set of normal numbers, Ki–Linton, and the kernel *K*<sub>*b*</sub>), the real-line theorem with the saturation argument, and the Baire-class consequence.
- **Ki–Linton (1994).** Π⁰₃-completeness of the set of normal numbers (the *θ* = 0 case, via Weyl–Wall) and of the sets of sequences with prescribed densities. My ↑ reduction at *θ* = 0 gives an independent explicit proof for the discrepancy form of normality, and nothing more than a restatement of their theorem there.
- **Becher–Heiber–Slaman; Airey–Jackson–Kwietniak–Mance.** The Borel complexity of normality and of absolute normality, and the complexity of the sets of generic points of a measure in a subshift with specification, are the established precedents; the latter in particular treats convergence of the empirical measure to a prescribed measure. The sets *L*<sub>*θ*</sub> here are different (the condition is on the functional *D*, which is not a continuous function of the empirical measure at atomic limits), and a limit *θ* is realised by many measures; I did not check whether a published statement already implies Theorem C for intermediate *θ*. **I expect the technique is standard and the specific atlas to be new; this is not a literature-checked claim.**
- **Real-line saturation (Theorem D).** I believe versions of "the real-line and digit-space classes agree" are folklore for normality-type sets; the observation here is that for the Σ⁰₂ classes the right argument is saturation of both expansions of *b*-adic rationals (each *D*<sub>*N*</sub> is only right-continuous on [0, 1), and a direct count gives Σ⁰₃).
- **AC-11, GF-49, GF-279, GF-392.** As in the Phase 45 comparison: AC-11 concerns decidability of binary normality on codes under a transcendence promise; GF-49 a Toeplitz Π⁰₃ set and a Kleene-recursion statement; GF-279 exact limiting values. Corollary F (2) is a limit-computability statement for the discrepancy values themselves, now for every rational *ρ* and every base.

## 9. Scope, evidence labels and what the script verifies

| Statement | Label |
|---|---|
| Lemmas 1–5, Theorems A–D, Corollaries E, F | `Paper proof` |
| Wadge-completeness of *Fin*, *P*₃; completeness of *Fin*<sub>ω</sub> and of {*e* : ℕ∖*W*<sub>*e*</sub> infinite}; limit lemma; Weyl–Wall | `External input` |
| Finite instances of the lemmas, backgrounds and reductions (below) | `Finite certificate` |
| Joint spectrum {*D*⁻ = *α*, *D*⁺ = *β*}; exact level of cross-base differences; irrational (non-computable) *θ* in Corollary F | `Open` |

`scripts/phase46_wildcard_sonnet.py` verifies, exactly. The *S*-digit truncation *a*<sub>*n*</sub>/*b*<sup>*S*</sup> (*b*<sup>*S*</sup> ≥ 2⁴⁰) satisfies 0 ≤ *y*<sub>*n*</sub> − *a*<sub>*n*</sub>/*b*<sup>*S*</sup> ≤ *b*<sup>−*S*</sup>. All lemmas are statements about arbitrary multisets, so chain inequalities are checked on the exact discrepancy of the truncated multiset; statements about the true *D*<sub>*N*</sub> would use the enclosure of Lemma 1 (width 2*b*<sup>−*S*</sup>), and no relaxation is ever applied.

1. **L1** the optimised *O*(*N* log *N*) extremal routine equals the quadratic rational reference exactly (80 random multisets, *b* = 2–5, ties included) and the reference equals a brute-force grid supremum (60 configurations);
2. **L2** the 2*δ* Lipschitz bound (150 random perturbations in bases 2–5) and Lemma 2: the replacement bound |*D*(*P*) − *D*(*Q*)| ≤ 2|*R*|/|*Q*|, convexity, and the weighted convexity (200 random splits);
3. **L3** de Bruijn words of order 1–11 (*b* = 2), 1–6 (*b* = 3), 1–5 (*b* = 4), 1–4 (*b* = 5), each *r*-word exactly once; for (*b*, *r*, *q*) in a grid, each level-*r* cell holds exactly *q* block points and *D* ≤ 2*b*<sup>−*r*</sup>; the all-(*b* − 1) continuation for *b* = 3, *r* = 2 breaks the half-open cell count while the bound survives;
4. **IS** Lemma 4 on 120 random insertion patterns (bases 2–4, 1–3 bursts of length ≤ 25, random *j*): the matched count *q* ≥ *N*′ − *jτ* and the bound |*D*<sub>*N*</sub>(*x*) − *D*<sub>*N*′</sub>(*β*)| ≤ 2*b*<sup>−*j*</sup> + 2(*B* + 2*jτ*)/*q* hold exactly (an earlier version with *τ* counting bursts starting before *N* instead of before *N* + *j* failed on trial 24; this is why the definition reads *N* + *j*);
5. **BP/BT** the background parameters (0 ≤ *θ* − *a*<sub>*k*</sub>/*ℓ*<sub>*k*</sub> ≤ *r*<sub>*k*</sub>/*ℓ*<sub>*k*</sub>, *L*<sub>*k*</sub> ≥ (*k* + 1)*L*<sub>*k*−1</sub>, *ℓ*<sub>*k*</sub> ≥ *b*<sup>*k*+1</sup>) in seven (*b*, *θ*) cases up to length 200000, and at every stage end, every stage end minus one and ×1.4 of it, up to *N* ≈ 6·10⁴, for (*b*, *θ*) = (2, 1/2), (2, 1/3), (3, 1/3), (4, 3/4), (5, 0), plus *θ* = 1 in bases 2 and 3: the upper chain (2*c*<sub>*N*</sub> + *N* − Σ *b*<sup>*r*</sup>)/*N* ≥ *D*<sub>*N*</sub>, the deep-zero count ≥ Σ(*a*<sub>*s*</sub> − *J*)<sup>+</sup>, and *D*<sub>*N*</sub> ≥ deep-zero/*N* − *b*<sup>−*J*</sup>. At the largest *N* the exact values are, for example, *D*<sub>*N*</sub> = 0.5119 with chain bracket [0.4812, 0.5210] for (2, 1/2) at *N* = 40633 and 0.7500 in [0.7032, 0.7503] for (4, 3/4) at *N* = 58717;
6. **RU/RD** the two Π⁰₃ reductions as finite instances with the firing pairs (1, 3), (2, 2), (1, 4) at stages 4, 5, 7 (rows 1, 2, 1), (*b*, *θ*) = (2, 1/2) up to stage 7 (*N* = 81908 and 83661 at the last burst ends), and stages 4 and 5 for (3, 1/3) ↑, (2, 0) ↑, (4, 3/4) ↓ and (3, 1) ↓: the burst fraction bound; the insertion-stability instance at *N* = *P*<sub>*t*</sub> against *β*; for ↑ the deep-zero count ≥ (*ζ*<sub>*t*</sub> − *J*) + *Z*<sub>*β*</sub> − *Jτ* and the chain lower bound at the burst end; for ↓ the exact block bound *D* ≤ 2*b*<sup>−*r*</sup> and the convexity chain (*P*/*N*)*D*<sub>*P*</sub> + (*q**b*<sup>*r*</sup>/*N*)·2*b*<sup>−*r*</sup> + (*r* − 1)/*N*. At (2, 1/2), stage 7: *D*<sub>*P*<sub>7</sub></sub> = 0.5102 before the zero burst and *D*<sub>*N*</sub> = 0.6316 after it (the idealised value *θ* + *φ*(1 − *θ*) = 0.6250), and for the de Bruijn burst 0.5088 before and 0.3823 after (certified chain bound 0.3851);
7. **RS** the Σ⁰₂ reductions with *β*<sub>*ρ*</sub> backgrounds in six (*b*, *ρ*, type) cases: the zero-type bound *D*<sub>*N*</sub> ≥ 1 − 2/(*k* + 1) − *b*<sup>−*k*</sup>, the de Bruijn-type bound *D*<sub>*N*</sub> ≤ 1/(*k* + 1) + 2*b*<sup>−*k*</sup>, *q**b*<sup>*r*</sup> ≥ *kL*, and the *Fin* side: the orbit points after the finite prefix are exactly orbit points of *β*<sub>*ρ*</sub> and the two replacement bounds hold;
8. **RL** *b*-adic rationals in bases 2, 3, 4: both expansions have *D*<sub>*N*</sub> ≥ 1 − *e*/*N* (to truncation accuracy);
9. **AT** the atlas ledger: the ranges of ↑ ([0, 1)) and ↓ ((0, 1]) cover [0, 1], and the tail thresholds *ρ* = *θ*/2 and (1 + *θ*)/2 of Theorem B lie strictly on the required side.

These are consistency certificates for finite blocks. They do not replace the asymptotic proofs and do not test the regime *r*<sub>*t*</sub> → ∞, whose block lengths are astronomical. The embedded AST audit and an independent scan find no float or complex literals, true division, negative literal powers, `assert` statements or literal-true checks.

## 10. Negative findings and limits

- **No consequence for named constants.** Nothing here decides a discrepancy bound or the normality of π, ln 2 or any benchmark. These are statements about the *complexity of recognition procedures*, not about any single constant; no registry benchmark status changes.
- **Joint spectrum.** {*D*⁻ = *α*, *D*⁺ = *β*} with 0 < *α* < *β* < 1 is Π⁰₃ by Theorem A; I did not show hardness. The natural attempt needs a background whose discrepancy oscillates between *α* and *β* with the two pins independent of the burst, and my backgrounds are convergent by design.
- **Cross-base differences.** For multiplicatively independent *b*, *c* the set "*D*<sub>*N*</sub> → *θ* in base *b* but not in base *c*" is an intersection of a Π⁰₃ and a Σ⁰₃ set; I expect it to be complete for the difference class (the territory of Airey–Jackson–Mance), but the reductions here do not control two bases at once.
- **Irrational and non-computable thresholds.** Theorems A–D hold for every real *θ* (the reductions are continuous, and they only use a ⌊*ρ* *b*<sup>*r*</sup>⌋ at each stage). Corollary F as stated needs rational *θ* (or computable *θ* with computable-from-*θ* parameters; I did not check the bookkeeping for a computable real given by an approximation scheme).
- **Which classes of reals.** Hardness inside natural sub-families (Champernowne-type concatenation constants, lacunary series, automatic sequences) is not addressed; an automatic or Champernowne-type member of {*D*<sub>*N*</sub> → *θ*} is a single number, not a Wadge-reduction image.
- **Non-uniformity of the quantitative constants.** The gap 2<sup>−*m*−1</sup>(1 − *θ*) and 2<sup>−*m*−2</sup>*θ* are artefacts of the burst fraction and are not claimed sharp.

## 11. Suggested registry entry and Lean recommendations (for the coordinator; not written)

- **Registry.** Family `GF` (or `AC`, limitations). Title: *The discrepancy atlas: every threshold, every base and the real line. Σ⁰₂-completeness of {D⁺ < θ} and {D⁻ > θ}, Π⁰₃-completeness of {D⁺ ≤ θ}, {D⁻ ≥ θ} and {D_N → θ} for all θ ∈ [0, 1], D⁺ and D⁻ exactly Baire class 2, and non-limit-computability at every rational threshold.* Evidence: `Paper proof` with `External input` (Kechris §23.A, Soare, limit lemma, Weyl–Wall) and `Finite certificate` (the script). Related: GF-391, GF-392. Authorises zero benchmark status changes. The statement should say explicitly that *θ* = 0 recovers Ki–Linton and *θ* = 1, *b* = 2 is GF-391.
- **Lean (optional, in order of value).** (1) The finite combinatorics: Lemma 2(a)–(c) (convexity, cell bound, replacement) and Lemma 4 (insertion stability) are statements about `List ℚ` / `Multiset ℚ` with an explicit `D`, and need only `Finset.sum` and counting; this is where a kernel check adds the most (the *N* + *j* index in Lemma 4 was wrong in my first draft and was caught by the script). (2) Theorem A in the form "the set {*x* | ∀ *i*, ∃ *N*₀, ∀ *N* ≥ *N*₀, *D* *N* *x* ≤ *θ* + 1/(*i* + 1)} is a countable intersection of countable unions of closed sets" from `Continuous (D N)`. (3) The *reduction correctness* statements (member ⟹ *D*<sub>*N*</sub> → *θ*, non-member ⟹ quantitative gap) with *P*₃ defined arithmetically as `∀ m, ∀ᶠ n in atTop, z m n = false`; Wadge-completeness of *P*₃ is not in Mathlib and should stay an `External input` hypothesis. (4) The existence of base-*b* de Bruijn words is the only missing combinatorial ingredient (an Euler tour on a directed graph; Mathlib has undirected Eulerian walks only); it can be taken as a hypothesis `(w : ZMod (b ^ r) → Fin b)` with the window-bijection property until a construction is formalised.

**Cross-provider AI review is not independent human peer review.** Nothing here has been checked by a human specialist, and the descriptive-set-theoretic statements (Theorems C and D, in particular the saturation step) should be read by one before any publication use.
