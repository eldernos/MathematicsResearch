# Bad ternary triples, a graph inequality and criteria for recurrence

For a real number *x* write the ordinary fractional ternary expansion with trits *t*₁, *t*₂, … ∈ {0, 1, 2}, so that *t*ⱼ = ⌊3ʲ*x*⌋ − 3⌊3ʲ⁻¹*x*⌋. This note proves, for every real *x* of the form *x*² = *a x* + *b* with integers *a*, *b*, a square-root lower bound for the number of ternary triples outside a five-word list, a universal local inequality that charges every such triple a price of 7, and sufficient conditions for a given trit to occur infinitely often. **No specified recurring digit of any constant follows.** Every criterion below is an implication whose upper-estimate hypothesis is open for √2, φ and every other named root. No benchmark status changes.

## Results at a glance

*Good triples* are the five words 002, 022, 220, 200 and 111. For *N* ≥ 0 let *D*<sub>*N*</sub>(*x*) count the starts *i* with 1 ≤ *i* ≤ *N* − 2 such that *t*ᵢ*t*ᵢ₊₁*t*ᵢ₊₂ is not good, and let *C*₁(*N*) count the trits equal to 1 among *t*₁, …, *t*<sub>*N*</sub>. Put

```math
\Phi_N(x)=\sum_{j=0}^{N-1}\bigl(128\cos(2\pi 3^j x)-52\cos(4\pi 3^j x)-45\bigr).
```

| | Statement | Evidence |
|---|---|---|
| **Theorem 1** | *D*<sub>*N*</sub>(*x*) ≥ *τ*(5*x*, *N* − 2) for every real *x*, where *τ*(*y*, *n*) counts non-1 trits among the first *n* trits of *y* | Kernel-verified |
| **Theorem 2** | If *x*² = *a x* + *b* with integers *a*, *b*, then √*N* ≤ *D*<sub>*N*</sub> + *L*<sub>*x*</sub> for an explicit constant *L*<sub>*x*</sub>; hence liminf *D*<sub>*N*</sub>/√*N* ≥ 1 | Kernel-verified, from [GF-568](../phase70/README.md) |
| **Theorem 3** | If *k D*<sub>*N*</sub>(*x*) − *B* ≤ Φ<sub>*N*</sub>(*x*) + 225 *C*₁(*N*) for all real *x* and all *N*, then *k* ≤ 7 | Kernel-verified |
| **Theorem 4** | Φ<sub>*N*</sub>(*x*) + 225 *C*₁(*N*) ≥ 7 *D*<sub>*N*</sub>(*x*) − 175 for all real *x* and all *N* | Lean-supported paper proof: the implication from a finite rational table is kernel-verified, and the table is a Finite certificate checked outside Lean |
| **Theorem 5** | Recurrence criteria for *x*² = *a x* + *b*, with the strict upper-estimate hypotheses stated explicitly | Kernel-verified implications; Conditional on the stated hypotheses, and for the middle digit on the finite table of Theorem 4 |
| **Theorem 6** | Improved cutoff (7/180)·√(585561/500000) in the criterion of Theorem 5 | Paper proof, External input (the β₂ certificate of [GF-496](../phase55/w2-hail-engine-sol.md)), Conditional |

The Lean modules are [Phase73Transfer](../../NormalityChecker/Phase73Transfer.lean), [Phase73Sharp](../../NormalityChecker/Phase73Sharp.lean), [Phase73Graph](../../NormalityChecker/Phase73Graph.lean), [Phase73Cells](../../NormalityChecker/Phase73Cells.lean), [Phase73Finite](../../NormalityChecker/Phase73Finite.lean), [Phase73Recurrence](../../NormalityChecker/Phase73Recurrence.lean) and [Phase73Results](../../NormalityChecker/Phase73Results.lean). The finite table is [graph_certificate.json](graph_certificate.json) and its checker is [graph_check.py](graph_check.py).

**What "Kernel-verified implication" means here.** Lean proves *if* a finite list of rational comparisons holds, *then* Theorem 4. The statement of that list is the Lean proposition `FiniteChecks h`. Lean does **not** contain a proof that the specific table in this directory satisfies `FiniteChecks`. That fact is established by exact integer arithmetic in [graph_check.py](graph_check.py), a Finite certificate. Theorems 4 and 5 are therefore "Lean-supported paper proofs" with respect to the concrete table, and the finite check should be read as part of their proof.

## 1. Conventions

Let *g*ⱼ = ⌊3ʲ*x*⌋. Then *g*ⱼ₊₁ = 3*g*ⱼ + *t*ⱼ₊₁ and, iterating,

```math
g_{j+2}=9g_j+3t_{j+1}+t_{j+2}.
```

All counts of words are over overlapping occurrences lying wholly inside the stated prefix. Floors are used throughout, so a terminating expansion is read with its infinite tail of zeros. Everything holds for every real *x*, including rationals, negative numbers and integers, unless a quadratic equation is assumed.

## 2. The fivefold transfer (Theorem 1)

**Lemma 1.1.** If *t*ⱼ₊₁ and *t*ⱼ₊₂ have the same parity, then 2⌊5·3ʲ*x*⌋ = *g*ⱼ + *g*ⱼ₊₂.

*Proof.* By the displayed identity *g*ⱼ + *g*ⱼ₊₂ = 10*g*ⱼ + 3*t*ⱼ₊₁ + *t*ⱼ₊₂, which is even exactly when 3*t*ⱼ₊₁ + *t*ⱼ₊₂ is, that is when the two trits have the same parity. Put *u* = 3ʲ*x* and *v* = 9*u*. The integers ⌊*u*⌋ and ⌊*v*⌋ have even sum 2*k*. Both fractional parts lie in [0, 1), so (*u* + *v*)/2 lies in [*k*, *k* + 1) and ⌊(*u* + *v*)/2⌋ = *k*. Since (*u* + *v*)/2 = 5·3ʲ*x*, the claim follows. ∎

**Theorem 1.** For every real *x* and every *N* ≥ 0, *D*<sub>*N*</sub>(*x*) ≥ *τ*(5*x*, max(0, *N* − 2)).

*Proof.* Suppose the three trits (*t*ⱼ₊₁, *t*ⱼ₊₂, *t*ⱼ₊₃) form a good word. In each of the five good words the first two trits have equal parity, the last two have equal parity, and the outer trits sum to 2. Apply Lemma 1.1 at *j* and at *j* + 1:

```math
2\lfloor 5\cdot 3^{j}x\rfloor=g_j+g_{j+2},\qquad
2\lfloor 5\cdot 3^{j+1}x\rfloor=g_{j+1}+g_{j+3}.
```

The trit of 5*x* at place *j* + 1 is ⌊5·3ʲ⁺¹*x*⌋ − 3⌊5·3ʲ*x*⌋, which equals

```math
\tfrac12\bigl[(g_{j+1}-3g_j)+(g_{j+3}-3g_{j+2})\bigr]=\tfrac12(t_{j+1}+t_{j+3})=1 .
```

So every good start of *x* gives a middle trit of 5*x*. Contrapositively, each place *i* ≤ *N* − 2 at which 5*x* has a trit different from 1 is a bad start of *x*, and distinct places give distinct starts. ∎

The Lean statement is `NormalityChecker.Phase73Transfer.transfer`, with the floor identity as `mean_floor`, `pair_lift` and `good_middle`. No irrationality is needed.

## 3. A square-root count for quadratic roots (Theorem 2)

Assume *x*² = *a x* + *b* with integers *a*, *b*. Then *y* = 5*x* satisfies *y*² = (5*a*)*y* + 25*b*. The odd-carry bound [GF-568](../phase70/README.md) (`NormalityChecker.Phase70Odd.odd_bound`) says, for such a *y* and *n* ≥ 0,

```math
4n\le 4\tau^2+4\bigl(1+|2\lfloor y\rfloor+1|+|5a|\bigr)\tau+5+|4y-10a|,\qquad \tau=\tau(y,n).
```

Take *n* = max(0, *N* − 2). The right side is increasing in τ, and τ(5*x*, *n*) ≤ *D*<sub>*N*</sub> by Theorem 1. Put *A* = 1 + |2⌊5*x*⌋ + 1| + 5|*a*| and *B* = 13 + |20*x* − 10*a*|. Since *N* ≤ *n* + 2,

```math
N\le D_N^2+A\,D_N+B/4\le\bigl(D_N+A+\sqrt B\bigr)^2 .
```

**Theorem 2.** With *L*<sub>*x*</sub> = *A* + √*B* one has √*N* ≤ *D*<sub>*N*</sub> + *L*<sub>*x*</sub> for all *N*. Consequently liminf *D*<sub>*N*</sub>/√*N* ≥ 1, in the extended reals. ∎

The Lean statements are `finite_bound`, `sqrt_bound`, `liminf_of_sqrt` and `liminf_D` in Phase73Transfer. For an integer *x* the count is trivially of order *N*, and the bound is harmless.

## 4. The price 7 is the largest possible (Theorem 3)

Take *x* = 1/4 = 0.0202…₃. Its trits alternate 0, 2, 0, 2, …, so *C*₁(*N*) = 0, and every triple 020 or 202 is bad, so *D*<sub>*N*</sub> = *N* − 2 for *N* ≥ 2. The fractional part of 3ʲ/4 is 1/4 or 3/4, so cos(2π3ʲ*x*) = 0 and cos(4π3ʲ*x*) = −1. Each summand of Φ<sub>*N*</sub> equals 0 + 52 − 45 = 7, so Φ<sub>*N*</sub>(1/4) = 7*N*. An inequality *k D*<sub>*N*</sub> − *B* ≤ Φ<sub>*N*</sub> + 225 *C*₁ at this *x* reads *k*(*N* − 2) − *B* ≤ 7*N*, hence (*k* − 7)*N* ≤ 2*k* + *B* for every *N*, and *k* ≤ 7. ∎

Lean: `quarter_counts` and `sharp` in Phase73Sharp. The same orbit shows that no endpoint allowance can rescue a larger coefficient for these weights.

## 5. The graph inequality (Theorem 4)

**Statement.** For every real *x* and every *N* ≥ 0,

```math
\Phi_N(x)+225\,C_1(N)\ \ge\ 7\,D_N(x)-175 .
```

The weights 128 and −52 and the trit-1 charge 225 are those of the left side. By Theorem 3 the coefficient 7 cannot be raised with these weights.

### 5.1 Reduction to finitely many local inequalities

Write *c* = cos(2π*s*) for the current phase *s* = {3ʲ*x*}, so that the next phase has cosine *T*₃(*c*) = 4*c*³ − 3*c*, and let *T*ₖ be the Chebyshev polynomial with *T*ₖ(cos θ) = cos *k*θ. Put

```math
W(c)=128c-52T_2(c)-45,\qquad
H(c)=36c+11T_2(c)+2T_3(c)+5T_4(c)+4T_5(c)+2T_6(c),
```

so that Φ<sub>*N*</sub> = Σ *W*(cos(2π3ʲ*x*)), and *P*(*c*) = *W*(*c*) + *H*(*T*₃(*c*)) − *H*(*c*), a polynomial of degree 18. For a statement *S* the bracket [*S*] is 1 if *S* holds and 0 otherwise. Since the coefficients of *H* sum to 60, |*H*(cos θ)| ≤ 60.

For a start *j* ≥ 0 (counting from zero) call the five trits *t*ⱼ₊₁, …, *t*ⱼ₊₅ the *vertex* *v*ⱼ, read as a base-three number in 0, …, 242. Let *a*ⱼ = 1 if *t*ⱼ₊₁*t*ⱼ₊₂*t*ⱼ₊₃ is 020 or 202, and 0 otherwise. Let *h* be a function on the 243 vertices with values in [−19, 0].

*Local inequality for a word.* For a six-trit word (*d*, *e*, *f*, *g*, *p*, *q*) with source vertex (*d*, *e*, *f*, *g*, *p*) and target vertex (*e*, *f*, *g*, *p*, *q*), every phase *s* in the closed interval [*w*/729, (*w* + 1)/729], where *w* is the word read in base three, and *c* = cos(2π*s*) satisfy

```math
h(v')-h(v)\le P(c)+225[d=1]+18\,\alpha(d,e,f)\,c-18\,\alpha(e,f,g)\,T_3(c)-7\,\beta(d,e,f),
```

where *v* = (*d*, *e*, *f*, *g*, *p*) and *v*′ = (*e*, *f*, *g*, *p*, *q*) are read as vertices, α(*d*, *e*, *f*) is 1 for the words 020 and 202 and 0 otherwise, and β(*d*, *e*, *f*) is 1 if *def* is not a good triple and 0 otherwise. There are 729 words.

**Proposition 5.1.** If the local inequality holds for all 729 words, then Theorem 4 holds.

*Proof.* Put *F*ⱼ = *H*(*c*ⱼ) − 18 *a*ⱼ *c*ⱼ with *c*ⱼ = cos(2π3ʲ*x*). Then |*F*ⱼ| ≤ 60 + 18 = 78. The six trits *t*ⱼ₊₁, …, *t*ⱼ₊₆ determine the word whose closed interval contains {3ʲ*x*}, because 729{3ʲ*x*} = *w* + {3ʲ⁺⁶*x*} with *w* the base-three value of the six trits. Define the potential Ψⱼ = *h*(*v*ⱼ) − *F*ⱼ. Using *c*ⱼ₊₁ = *T*₃(*c*ⱼ) and *P* + *H* − *H*∘*T*₃ = *W*, the local inequality at the word (*t*ⱼ₊₁, …, *t*ⱼ₊₆) gives

```math
\Psi_{j+1}-\Psi_j\le W(c_j)+225[t_{j+1}=1]-7\,b_j,
```

where *b*ⱼ = 1 if the start *j* is bad, that is if *t*ⱼ₊₁*t*ⱼ₊₂*t*ⱼ₊₃ is not a good triple, and 0 otherwise. The terms with *a* cancel exactly. Summing over 0 ≤ *j* < *N*,

```math
\Psi_N-\Psi_0\le \Phi_N+225\,C_1(N)-7\sum_{j=0}^{N-1}b_j.
```

Since *h* takes values in an interval of length 19 and |*F*| ≤ 78 at both ends, Ψ<sub>*N*</sub> − Ψ₀ ≥ −19 − 156 = −175. Starts counted by *D*<sub>*N*</sub> form a subset of those with *j* < *N*, and the extra bad starts only help. Rearranging gives the theorem. ∎

The Lean statements are `cell`, `local_edge`, `endpoint_cost`, `all_starts` and `graph_bound` in Phase73Graph, with hypotheses `EdgeChecks h` (the local inequality for all words and phases) and `SpanChecks h` (the range of *h*). The bounds |*H*| ≤ 60 and |*F*| ≤ 78 are `H_bound` and `F_bound`.

### 5.2 From a rational table to the local inequality

A continuous inequality on each of 729 cells is reduced to integer arithmetic in three steps, each proved in Lean as an implication.

1. **Cosine enclosures** (`envelope_sound`, Phase73Cells). Write cos(2π*s*) = cos(π*ξ*) with *ξ* = 2*s* for *s* ≤ 1/2 and *ξ* = 2 − 2*s* otherwise, so *ξ* ∈ [0, 1]. A half of a word's interval (see step 3) becomes a cell [*r*/3⁶, (*r* + 1)/3⁶] for the *ξ*-variable. For a cell [*r*/3ᵏ, (*r* + 1)/3ᵏ] at depth *k*, tripling *ξ* gives 3*ξ* ∈ [*r*/3ᵏ⁻¹, (*r* + 1)/3ᵏ⁻¹] ⊆ [0, 3]. Let *m* = 3ᵏ⁻¹. If *r* < *m*, this is a depth-(*k* − 1) cell with index *r*. If *m* ≤ *r* < 2*m*, then 2 − 3*ξ* is the depth-(*k* − 1) cell with index 2*m* − *r* − 1. Otherwise 3*ξ* − 2 is the cell with index *r* − 2*m*. In these three cases cos(π*ξ*) lies in [1/2, 1], in [−1/2, 1/2] and in [−1, −1/2], and the triple-angle map *T*₃ is increasing, decreasing and increasing there. A rational enclosure [*l*, *u*] of cos(π*ξ*) is accepted if the enclosure [*a*, *b*] of the child cell satisfies *T*₃(*l*) ≤ *a* and *b* ≤ *T*₃(*u*) on an increasing branch, and *b* ≤ *T*₃(*l*) and *T*₃(*u*) ≤ *a* on the decreasing branch, together with the range condition for the branch (*l* ≥ 1/2, or −1/2 ≤ *l* ≤ *u* ≤ 1/2, or *u* ≤ −1/2). The depth-zero enclosure is [−1, 1]. Since cos(3θ) = *T*₃(cos θ) and a monotone map can be inverted on each branch, every cosine value on the cell lies in [*l*, *u*].
2. **Nonnegativity on an interval** (`bernstein_sound`, `samples_sound`, Phase73Finite). Let *f* be the excess polynomial, namely the right side minus the left side of the local inequality, a polynomial of degree at most 18 in *c* with rational coefficients. Suppose rational numbers *y* ≥ 0 and *z*₀, …, *z*ₙ ≥ 0, a polynomial *Q* of degree *d* with 2*d* + *n* ≤ 18, and rational endpoints *l* < *u* satisfy

   ```math
   f(X)=y+Q(X)^2\sum_{i=0}^n z_i\,(X-l)^i(u-X)^{n-i}.
   ```

   Then *f* ≥ *y* ≥ 0 on [*l*, *u*], term by term. Both sides have degree at most 18, so the identity is equivalent to equality at 19 distinct points, which is how it is checked.
3. **Two halves per word.** The cell of a word is split into two halves, folded by *r* ↦ min(*r*, 1457 − *r*), and each half gets its own enclosure and its own decomposition. This reduces the local inequality to the finite statement `FiniteChecks h` of Phase73Finite, and `finite_implies_graph` and `rational_graph_bound` prove Theorem 4 from it.

The factor *Q* is needed only where *f* has a double zero in its interval: 4*X*² − 2*X* − 1 vanishes at cos(π/5), the cosine seen along the periodic orbit 1/10 = 0.(0022)₃, and *X* vanishes at the cosine 0 seen along 1/4. Six of the 1458 halves use them.

### 5.3 The finite certificate

[graph_certificate.json](graph_certificate.json) holds the table of heights in tenths (243 integers, between −182 and 0) and the 1093 rational cosine enclosures, as integers over the common denominator 2²⁶. [graph_check.py](graph_check.py) uses integers only and does not import anything outside the Python standard library. For every word and half it recovers the decomposition of step 2 by exact interpolation and then **verifies the polynomial identity at 19 integer points in the original variable**, so no trust is placed in the interpolation itself. It also checks every enclosure of step 1 with the inequalities written in integers, including the closed endpoints, and the range of heights. Run

```
python3 -I -B graph_check.py
```

to obtain one line of JSON whose content is stored in [graph_expected.json](graph_expected.json): 729 edges, 1458 halves, 27702 identity checks, 1452 halves with *Q* = 1, four with the quadratic factor and two with *X*, heights between −182 and 0 tenths, and `"status":"certified"`. The same output appears with `-O`. [graph_mutants.py](graph_mutants.py) applies sixteen alterations of the certificate (a wrong sign in a branch, a shrunken interval, a lost endpoint, a missing level or vertex, a height out of range, a perturbed Bernstein coefficient and others) and requires each to be rejected. [graph_construct.py](graph_construct.py) regenerates the certificate, byte for byte, from the definitions alone.

The certificate checks exactly the hypotheses `FiniteChecks h` used by the Lean modules. A reader who does not wish to rely on Lean can use steps 1 to 3 above as the outline of a paper proof and the checker as its finite part; a reader who does not wish to rely on the checker can still use the Lean implication with a table of their own. The two have different interfaces, and neither alone proves the concrete statement.

**Scope.** The table is one witness. It says nothing about optimal tables for this inequality or about other weights. A negative cycle of rounded lower bounds in a different search is not a proof that no table exists.

## 6. Recurrence criteria (Theorem 5)

Fix *x* with *x*² = *a x* + *b*, integers *a*, *b*. Write *z*ₕ(*N*) = *N*⁻¹ Σ<sub>*j*<*N*</sub> exp(2π*i h* 3ʲ*x*) and

```math
R_N=\max\bigl(|z_1(N)|,\ |z_2(N)|\bigr).
```

A digit *d* *recurs* if *t*ᵢ = *d* for infinitely many *i*. Let *L*<sub>*x*</sub> be the constant of Theorem 2.

**(a) An upper bound for Φ.** Φ<sub>*N*</sub> = 128 *N* Re *z*₁ − 52 *N* Re *z*₂ − 45*N* ≤ 180 *N* *R*<sub>*N*</sub> − 45*N* = 180 *N*(*R*<sub>*N*</sub> − 1/4). (`phi_upper`.)

**(b) A finite inequality.** Combine Theorem 4, Theorem 2 and (a):

```math
7\sqrt N-180\,N\,(R_N-\tfrac14)-(175+7L_x)\ \le\ 225\,C_1(N).
```

This holds for all *N* and uses the finite table (`rational_finite_radius`, `finite_radius`).

**(c) The middle digit.** If liminf √*N* (*R*<sub>*N*</sub> − 1/4) < 7/180, then the digit 1 recurs. Indeed, if 1 did not recur then *C*₁(*N*) ≤ *n*₀ for all *N*, and (b) would give √*N*(*R*<sub>*N*</sub> − 1/4) ≥ 7/180 − (225 *n*₀ + 175 + 7*L*<sub>*x*</sub>)/(180√*N*) for all *N*, whose liminf is at least 7/180. (`middle_of_radius`; the lower-limit bookkeeping is `liminf_of_sqrt`.)

**(d) The outer digits.** Under the same hypothesis the digits 0 and 2 also recur, with a linear count along a subsequence. This part uses neither the finite table nor the quadratic equation. The signed sine inequality [GF-577](../phase72/Quadratic.md) gives, for σ = ±1, with *S* = Σ sin(2π3ʲ*x*), *E* = 2Σ sin²(2π3ʲ*x*) and *C* the count of the trit 1 + σ,

```math
E/\sqrt2-\sigma S\le \pi(1+1/\sqrt2)^2\,(C+\tfrac12)+\tfrac12 .
```

Here *E* = *N* − *N* Re *z*₂ and |*S*| ≤ *N*|*z*₁|, so *E*/√2 − σ*S* ≥ *N*/2 − (3/2)*N* *R*<sub>*N*</sub>. Along a sequence on which √*N*(*R*<sub>*N*</sub> − 1/4) stays below 7/180 we have limsup *R*<sub>*N*</sub> ≤ 1/4, so the left side is at least *N*/8 − *o*(*N*) and the count *C* grows linearly. (`signed_margin`, `outer_of_radius`.) Combining (c) and (d) gives `all_of_radius`: all three trits recur.

**(e) The scalar tests.** The two criteria below are independent of each other and need not hold on the same sequence of lengths.

- If liminf Φ<sub>*N*</sub>(*x*)/√*N* < 7 then the digit 1 recurs (`middle_of_phi`). The proof is as in (c), with Φ<sub>*N*</sub> in place of 180*N*(*R*<sub>*N*</sub> − 1/4).
- If liminf Φ<sub>*N*</sub>(2*x*)/√*N* < 7 then both digits 0 and 2 recur at *x* (`outer_of_phi_double`). The number 2*x* satisfies (2*x*)² = 2*a*(2*x*) + 4*b*, so the previous item applied to 2*x* shows that 1 recurs at 2*x*. The doubling identity [GF-569](../phase70/README.md), *C*₁(2*x*) ≤ 2 min(*C*₀(*x*), *C*₂(*x*)) + 1 at every length, then forces both outer digits of *x* to recur.

The assembled statements are `rational_radius` and `rational_scalar` in Phase73Results. Their hypotheses are the finite table and a strict lower-limit inequality for the actual orbit; the Lean statement `coefficient_iff` records that the coefficient 7 is the best for the left side of Theorem 4.

**What is not established.** The strict inequalities on liminf √*N*(*R*<sub>*N*</sub> − 1/4) and on liminf Φ<sub>*N*</sub>/√*N* are **open** for √2, φ and every other quadratic root. The criteria need an upper estimate on the actual orbit along a subsequence. Finite prefixes do not provide one.

## 7. A larger cutoff from the β₂ certificate (Theorem 6)

Let σ be Lebesgue measure on [0, 1] and let β₂ be the infimum of μ([0, 1])² over finite positive Borel measures μ on [0, 1] whose convolution square dominates σ on [0, 1]. See the [normalization of β₂](../phase54/w1-q-quadratic-sol.md). The certificate of [GF-496](../phase55/w2-hail-engine-sol.md) gives β₂ > *B* = 585561/500000 = 1.171122. This part of the argument uses that input as stated and is therefore marked External input.

**Theorem 6.** Under the assumptions of Theorem 5, if liminf √*N*(*R*<sub>*N*</sub> − 1/4) ≤ (7/180)√*B*, then all three digits 0, 1, 2 recur. Here (7/180)√*B* ≈ 0.04208 improves the cutoff 7/180 ≈ 0.03889 of Theorem 5 by a factor √*B* ≈ 1.082. The inequality may be non-strict.

*Proof.* Let *y* = 5*x*, *y*² = *A y* + *B'* with *A* = 5*a*, *B'* = 25*b*. Write *g*ᵢ = ⌊3ⁱ*y*⌋, *P*ᵢ = 2*g*ᵢ + 1 (odd), and *v*ᵢ = (trit *i* of *y*) − 1 ∈ {−1, 0, 1}. Then *P*ᵢ = 3*P*ᵢ₋₁ + 2*v*ᵢ. Let *F*ₙ = Σ<sub>*i*≤*n*</sub>|*v*ᵢ| = *τ*(*y*, *n*), the count of Theorem 1.

*Step 1: an identity for carries.* Put *V*(*z*) = Σ<sub>*i*≥1</sub> *v*ᵢ*z*ⁱ, *X*(*z*) = *P*₀ + 2*V*(*z*) and *K* = *P*₀ − *A*. Since Σ *v*ᵢ3⁻ⁱ = {*y*} − 1/2, we have *X*(1/3) = 2*y*, so *X*(1/3)² − 2*A X*(1/3) − 4*B'* = 0. Expanding the square,

```math
X(z)^2-2A\,X(z)-4B' = U_0+4\sum_{k\ge1}c_k z^k,\qquad c_k=K v_k+\sum_{i+j=k,\ i,j\ge1}v_iv_j,
```

with *U*₀ = *P*₀² − 2*A P*₀ − 4*B'*, an odd integer. Define *U*ₖ = 3*U*ₖ₋₁ + 4*c*ₖ. Every *U*ₖ is an odd integer. Because the left side vanishes at *z* = 1/3, the sequence *U*ₖ is the tail sum *U*ₖ = −4 Σ<sub>*m*≥1</sub> 3⁻ᵐ *c*ₖ₊ₘ.

*Step 2: bounding the carries.* For *k* ≤ *n* and *m* ≥ 1 the ordered pairs (*i*, *j*) with *i* + *j* = *k* + *m* and both |*v*ᵢ|, |*v*ⱼ| nonzero are of three kinds: *i* ≤ *n* (at most *F*ₙ of them), *i* > *n* and *j* ≤ *n* (at most *F*ₙ), and *i*, *j* > *n* (at most *m* − 1). Hence |*c*ₖ₊ₘ| ≤ |*K*| + 2*F*ₙ + *m* − 1 and |*U*ₖ| ≤ 2|*K*| + 4*F*ₙ + 1.

*Step 3: the odd-carry inequality.* If *u*, *w* are odd integers with *w* ≡ 3*u* (mod 4), then |*w* − 3*u*| ≥ 4 + 2|*u*| − 2|*w*|. If |*u*| + |*w*| ≥ 4 this is |*w* − 3*u*| ≥ 3|*u*| − |*w*|. Otherwise |*u*| = |*w*| = 1, the congruence forces *w* = −*u*, and |*w* − 3*u*| = 4. Applying it with *u* = *U*ₖ₋₁, *w* = *U*ₖ gives |*c*ₖ| ≥ 1 + (|*U*ₖ₋₁| − |*U*ₖ|)/2. Summing over an interval *I* = [*s*, *t*] ⊆ [1, *n*] and using |*U*ₛ₋₁| ≥ 1,

```math
\sum_{k\in I}S_k\ \ge\ |I|-(2+|K|)F_n-|K|-\tfrac12,\qquad S_k=\sum_{i+j=k,\ i,j\ge1}|v_i||v_j| ,
```

where we used |*c*ₖ| ≤ |*K*||*v*ₖ| + *S*ₖ.

*Step 4: a limit measure.* Let *L* = liminf *F*ₙ/√*n*. If *L* = ∞ there is nothing to prove. Otherwise choose *n*<sub>*r*</sub> → ∞ with *F*<sub>*n*<sub>*r*</sub></sub>/√*n*<sub>*r*</sub> → *L* and put μₙ = *n*<sup>−1/2</sup> Σ<sub>*i*≤*n*</sub> |*v*ᵢ| δ<sub>*i*/*n*</sub> on [0, 1], whose total mass is *F*ₙ/√*n*. Pass to a weakly convergent subsequence with limit μ, of mass *L*; the products converge weakly, so μₙ ∗ μₙ → μ ∗ μ. For a closed interval *J* = [α, γ] ⊆ [0, 1], every pair counted in column *k* with *k*/*n* ∈ *J* has *i*, *j* < *n*, so by Step 3 (μₙ ∗ μₙ)(*J*) ≥ γ − α − *O*(*F*ₙ/*n* + 1/*n*) → γ − α. The portmanteau inequality for closed sets gives (μ ∗ μ)(*J*) ≥ |*J*|. Open sets in [0, 1] are countable disjoint unions of intervals, and outer regularity of the finite Borel measure μ ∗ μ gives (μ ∗ μ)(*A*) ≥ σ(*A*) for every Borel set. Therefore μ is admissible, and *L*² = μ([0, 1])² ≥ β₂ > *B*.

*Step 5: conclusion.* By Theorem 1, *D*<sub>*N*</sub> ≥ *F*<sub>*N*−2</sub>, so liminf *D*<sub>*N*</sub>/√*N* ≥ √β₂ > √*B*. If the digit 1 did not recur, with *C*₁(*N*) ≤ *n*₀ for all *N*, Theorem 4 and (a) of Section 6 would give 7 *D*<sub>*N*</sub> ≤ 180 *N*(*R*<sub>*N*</sub> − 1/4) + 225 *n*₀ + 175, hence liminf √*N*(*R*<sub>*N*</sub> − 1/4) ≥ (7/180) liminf *D*<sub>*N*</sub>/√*N* > (7/180)√*B*, contradicting the hypothesis even when the hypothesis is non-strict. The outer digits follow from (d) of Section 6. ∎

Theorem 6 depends on Theorem 4 and therefore on the finite table, on the external value of β₂, and on the paper argument above. The hypothesis is again open for every named root.

## 8. Examples that delimit the criteria

**The periodic orbit of 1/4.** Theorem 3: Φ<sub>*N*</sub> = 7*N*, *D*<sub>*N*</sub> = *N* − 2, no trit 1.

**The periodic orbit of 1/10 = 0.(0022)₃.** The four phases 3ʲ/10 modulo 1 are 1/10, 3/10, 9/10 and 7/10. At *N* ≡ 0 (mod 4), *z*₁ = (2cos(π/5) + 2cos(3π/5))/4 = 1/4 and *z*₂ is one quarter of the sum of the four nontrivial fifth roots of unity, which is −1/4. Hence *R*<sub>*N*</sub> = 1/4 exactly at those lengths, Φ<sub>*N*</sub> = 0, and every triple 002, 022, 220, 200 is good, so *D*<sub>*N*</sub> = 0. The digit 1 never occurs, while liminf √*N*(*R*<sub>*N*</sub> − 1/4) = 0 < 7/180. The criteria of Theorem 5 do not apply because 1/10 does not satisfy a monic integer quadratic equation, and Theorem 2 fails for it. This shows where the arithmetic hypothesis of Theorem 2 enters.

## 9. Scope and review status

These are results about ordinary fractional ternary digits obtained from floors. **No recurrence of a specified digit is proved for any constant** and no benchmark status moves. Theorem 5 and Theorem 6 reduce recurrence to an upper estimate along a subsequence for the actual orbit of a quadratic root; that estimate is open. The finite computation in Section 5 supports Theorem 4 only; it is not evidence for the open hypotheses. The arguments here have had internal and cross-model review only, which is not independent human peer review.
