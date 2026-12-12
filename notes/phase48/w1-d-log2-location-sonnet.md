# Phase 48 Lane W1-D · Location probe for base-4 zero in ln 2

**Open.** No location-sensitive constraint was proved. The target (for every *N* some *n* ≥ *N* with 1/32 ≤ *r*<sub>*n*</sub> < 1/4, where *r*<sub>*n*</sub> = {*R*<sub>2*n*</sub>}) is unchanged from [Phase 47 §2](../phase47/w1-b-log2-base4-sol.md). Every probe either reproduced a Phase 47 equivalence or collapsed into the two structural results of §3, which say precisely what the exact recurrence cannot see. Labels: **Paper proof** (§§1–3), **Finite certificate** (replay), **External input** (one lcm bound in §3), **Open** (the target). Cross-model review is not independent human peer review. The two deliverables of this lane are this note and [the exact replay](../../scripts/phase48_d_log2_location_sonnet.py).

Notation: *R*<sub>*k*</sub> = ∑<sub>*j*≤*k*</sub> 2<sup>*k*−*j*</sup>/*j*, Δ<sub>*n*</sub> = 2/(2*n*+1) + 1/(2*n*+2), *t*<sub>*k*</sub> = 2<sup>*k*</sup>ln 2 − *R*<sub>*k*</sub>, *y*<sub>*n*</sub> = {4<sup>*n*</sup> ln 2}, *D*<sub>*n*</sub> = lcm(1,…,*n*).

## 1. The recurrence in *r*-coordinates carries no location

**Paper proof.** From *R*<sub>2*n*+2</sub> = 4*R*<sub>2*n*</sub> + Δ<sub>*n*</sub> and 2<sup>2*n*+2</sup>ln 2 = 4·2<sup>2*n*</sup>ln 2, the tails satisfy *t*<sub>2*n*+2</sub> = 4*t*<sub>2*n*</sub> − Δ<sub>*n*</sub>. The map is expanding, so the bounded solution is unique:

```math
t_{2n} = \sum_{h\ge 0} 4^{-h-1}\,\Delta_{n+h}, \qquad t_k = \sum_{h\ge1} 2^{-h}/(k+h).
```

Hence *r*<sub>*n*+1</sub> = {4*r*<sub>*n*</sub> + Δ<sub>*n*</sub>} is exactly the shadow of *y*<sub>*n*+1</sub> = {4*y*<sub>*n*</sub>} under *r*<sub>*n*</sub> = *y*<sub>*n*</sub> − *t*<sub>2*n*</sub> (no wrap once *y*<sub>*n*</sub> ≥ *t*<sub>2*n*</sub>). The perturbation Δ<sub>*n*</sub> is not an independent object: it is the renewal of the tail. Consequences:

- The "forced transition graph" for *r*<sub>*n*</sub> in [1/4,1) is the Cantor graph of §1 of Phase 47 translated by −*t*<sub>2*n*</sub>. For *n* ≥ 6, avoidance forces *r*<sub>*n*</sub> > 1/3 − 1/(2*n*+1) > 1/4. The excluded windows are [*a*−*l*, *b*−*u*] for gap components (*a*,*b*) and tail interval (*l*,*u*), which is the sharp containment test already in Phase 47 §2. **Nothing new.**
- Equivalently, for an avoider, ⌊*R*<sub>2*n*+2</sub>⌋ − 4⌊*R*<sub>2*n*</sub>⌋ = ⌊4*y*<sub>*n*</sub>⌋ ∈ {1,2,3} for all late *n* (both wrap indicators vanish). This is the integer-part form of the same predicate.
- A one-step return estimate is not available from this dynamics alone: for an expanding map the location of a given point is not constrained by the map, only by the point.

## 2. Special subsequences and local data

**Finite certificate.** Classify *r*<sub>*n*</sub> as `z` ∈ [1/32,1/4) (the target window), `b` ∈ [1/4,1/3), `a` < 1/32, `k` ≥ 1/3. Exact counts for 3 ≤ *n* ≤ 600 (powers-of-two families from *n* = 1):

| family | size | a | z | b | k |
|---|---|---|---|---|---|
| *n* = 2<sup>*k*</sup> | 10 | 1 | 3 | 0 | 6 |
| *n* = 2<sup>*k*</sup>−1 | 9 | 0 | 1 | 1 | 7 |
| *n* = 2<sup>*k*</sup>+1 | 9 | 1 | 3 | 2 | 3 |
| 2*n*+1 prime | 194 | 5 | 46 | 14 | 129 |
| *n*+1 prime | 108 | 2 | 23 | 6 | 77 |
| *n* prime | 108 | 0 | 21 | 10 | 77 |

Every family has both target hits and members at or above 1/3, so no phase is forced on any of the proposed subsequences. In the Legendre columns at orders *m* = 2<sup>*k*</sup> (*k* = 1,…,7) the guarded residues {4<sup>*n*</sup>*V*<sub>*m*</sub>/*U*<sub>*m*</sub>} likewise visit `z` (1,1,3,3,5,10 times for *m* = 4,…,128) and `k`. The replay also confirms the exact identities

```math
\frac{V_M}{U_M}=\sum_{m=1}^{M}\frac{2}{m\,U_mU_{m-1}},\qquad \nu_2(V_m)=1-\lfloor\log_2 m\rfloor\quad(1\le m\le128).
```

The first is the telescoped determinant: the unwrapped scaled centers 4<sup>*n*</sup>*z*<sub>*M*</sub> increase in *M* by explicit positive steps 2·4<sup>*n*</sup>/(*mU*<sub>*m*</sub>*U*<sub>*m*−1</sub>) (with fractional parts updating modulo 1 and wrapping across integers), but the starting residue is the same unknown location.

Local data. The replay verifies, for primes 5 ≤ *p* < 200, *R*<sub>*p*−1</sub> ≡ (2<sup>*p*−1</sup>−1)/*p* (mod *p*) (the Fermat quotient); *pR*<sub>2*p*</sub> ≡ 5/2 (mod *p*) for *p* ≥ 7; and *pR*<sub>2*n*</sub> ≡ 2<sup>2*n*−*p*</sup> (mod *p*) for 6 ≤ *n* ≤ 60 and *n* < *p* ≤ 2*n* (only *j* = *p* contributes). The 5/2 residue holds for all 43 primes in [7,199], while the corresponding *r*<sub>*p*</sub> falls in `z` for 6 of them and outside it for 37. By the Chinese remainder theorem the complete set of local residues does determine *r*<sub>*n*</sub>, so no principled "partial local data fixes the location" statement is available; this is the rule-1 dead end, now with a replayed negative control.

## 3. What the exact recurrence cannot see

Let *W*<sub>*k*</sub> = (1/(*k*+2), 1/(*k*+1) − 1/((*k*+2)(*k*+3))) be the intersection of the Taylor and complementary tail windows. For real *y* and index *k* call a head *R*′<sub>*k*</sub> *admissible* if *R*′<sub>*k*</sub> ∈ *D*<sub>*k*</sub><sup>−1</sup>ℤ and 2<sup>*k*</sup>*y* − *R*′<sub>*k*</sub> ∈ *W*<sub>*k*</sub>. The actual heads are admissible for *y* = ln 2.

**Margin lemma (Paper proof).** With *g*(*u*) = 1/(*u*(*u*+1)) one has *t*<sub>*k*</sub> > 1/(*k*+2) and the complementary margin 1/(*k*+1) − 1/((*k*+2)(*k*+3)) − *t*<sub>*k*</sub> = ∑<sub>*h*≥1</sub>2<sup>−*h*</sup>[*g*(*k*+*h*) − *g*(*k*+2) − (*h*−2)*g*′(*k*+2)] (since ∑2<sup>−*h*</sup>(*h*−2) = 0). Every term is ≥ 0 by convexity, and *g*″(*u*) ≥ 6/(*u*+1)<sup>4</sup> gives for *h* = 1 the bound 3/(2(*k*+3)<sup>4</sup>). The replay checks this against 60-term exact enclosures for 1 ≤ *k* ≤ 400 (worst bound/margin 26%).

**Window barrier (Paper proof).** Let *y* be *any* real, *n* ≥ 1, and *L* ≥ 0 with 2<sup>*L*+1</sup>(*n*+*L*+3)<sup>4</sup> ≤ 3*D*<sub>*n*</sub>. Put *R*′<sub>*n*</sub> = ⌊*D*<sub>*n*</sub>(2<sup>*n*</sup>*y* − *t*<sub>*n*</sub>)⌋/*D*<sub>*n*</sub> and *R*′<sub>*k*+1</sub> = 2*R*′<sub>*k*</sub> + 1/(*k*+1). Then every *R*′<sub>*k*</sub> (*n* ≤ *k* ≤ *n*+*L*) is admissible.

*Proof.* With ε = 2<sup>*n*</sup>*y* − *t*<sub>*n*</sub> − *R*′<sub>*n*</sub> ∈ [0, 1/*D*<sub>*n*</sub>), induction gives 2<sup>*k*</sup>*y* − *R*′<sub>*k*</sub> = *t*<sub>*k*</sub> + 2<sup>*k*−*n*</sup>ε. The lower bound holds since ε ≥ 0, and the upper bound holds because 2<sup>*L*</sup>/*D*<sub>*n*</sub> ≤ 3/(2(*n*+*L*+3)<sup>4</sup>) is below the margin. Denominators stay in *D*<sub>*k*</sub><sup>−1</sup>ℤ since *D*<sub>*n*</sub> | *D*<sub>*k*</sub>. ∎

By Nair's bound *D*<sub>*n*</sub> ≥ 2<sup>*n*</sup> (*n* ≥ 7; **External input**, replayed for *n* ≤ 400), setting *c* = ⌈log₂(2*n*+3)⌉ gives *L* = *n* − 4*c* ≥ 0 for all *n* ≥ 24 (and *L* ≥ 1 from *n* ≥ 25), where 2<sup>*L*+1</sup>(*n*+*L*+3)<sup>4</sup> ≤ 2<sup>*n*+1</sup> ≤ 3*D*<sub>*n*</sub>. Thus linear windows (the exact largest lengths satisfying the sufficient inequality in the replay are *L* = 2, 24, 42, 62, 99 at *n* = 16, 32, 48, 64, 96) of the exact recurrence, the denominator form and both tail windows are satisfied by every real, in particular by every avoider, including the BA-219 model and the seven periodic base-4 avoiders in the replay (each checked to keep every phase in *K*, and each model residue exactly *y*<sub>*m*</sub> − *t*′<sub>2*m*</sub> ∉ [0,1/4) throughout the windows, 791 checks). Windows at sparse *n*<sub>*j*</sub> with *n*<sub>*j*+1</sub> > *n*<sub>*j*</sub> + *L*<sub>*j*</sub> coexist for one fixed *y*. As a finite observation on the tested construction, at *L* = bit length of *D*<sub>*n*</sub> plus 10 the same recipe leaves the window for all 7 test avoiders at every tested *n* (this is a finite test observation, not a general sharpness theorem).

**Gauge lemma (Paper proof).** Let *n* ≥ 1, ρ ∈ *D*<sub>*n*</sub><sup>−1</sup>ℤ and *R*<sup>ρ</sup><sub>*k*</sub> = *R*<sub>*k*</sub> + 2<sup>*k*−*n*</sup>ρ for *k* ≥ *n*. Then (i) the recurrence holds for all *k* ≥ *n*; (ii) *R*<sup>ρ</sup><sub>*k*</sub> ∈ *D*<sub>*k*</sub><sup>−1</sup>ℤ; (iii) with *y* = ln 2 + 2<sup>−*n*</sup>ρ, 2<sup>*k*</sup>*y* − *R*<sup>ρ</sup><sub>*k*</sub> = *t*<sub>*k*</sub> for **all** *k* ≥ *n*, so every tail and complementary window is identical; (iv) {*R*<sup>ρ</sup><sub>*k*</sub>} = {*R*<sub>*k*</sub> + 2<sup>*k*−*n*</sup>ρ}. The shift in (iv) vanishes for all large *k* exactly when the denominator of ρ is a power of 2 (otherwise it is a permanently nonzero eventually periodic offset).

The replay checks (i)–(iii) exactly for 20 shifts over *n* = 10,…,40 across 200 indices each, and checks that integer ρ leaves every phase fixed. For the non-integer shifts, with *k* even and *k*/2 ≥ 16, the membership of {*R*<sub>*k*</sub>} in [1/32,1/4) flips in 654 cases and is unchanged in 1276 (finite membership flips do not by themselves establish that the infinitely-often predicate differs on this coset or that an avoiding translate exists).

**Unified reading.** What the chain sees at index *n* is the coset ln 2 + (2<sup>*n*</sup>*D*<sub>*n*</sub>)<sup>−1</sup>ℤ. Any window satisfying 2<sup>*L*+1</sup>(*n*+*L*+3)<sup>4</sup> ≤ 3*D*<sub>*n*</sub> (in particular any fixed length *L* once *n* is sufficiently large, or linear length *L* = *n* − 4⌈log₂(2*n*+3)⌉ for *n* ≥ 24) says only that *y* lies within one grid spacing of that coset, which is vacuous for every real *y* (the window barrier; note that at fixed *n* and arbitrarily large *L*, a midpoint real between lattice points eventually leaves the window). An unbounded admissible chain says exactly that *y* lies in the coset ln 2 + (2<sup>*n*</sup>*D*<sub>*n*</sub>)<sup>−1</sup>ℤ (the gauge lemma). Over all *n* the cosets exhaust ln 2 + ℚ. Therefore any proof from those tail hypotheses alone must apply to all admissible rational translates of ln 2, so a proof for ln 2 must use the specific numerator of *R*<sub>2*n*</sub> (its position in its coset). Caveat on scope: the gauge lemma is a constraint on proof *shape*, not a BA-style countermodel, since no avoiding translate ln 2 + *q* is known to exist. The window barrier is unconditional.

## 4. Where the attempt stopped

The shape of the collapse: (a) the dynamics of §1 reproduces Phase 47's equivalent predicates; (b) the special subsequences of §2 have no forced phase, and the local congruences locate only denominators; (c) every fixed-length chain is satisfied for every real *y* once *n* is sufficiently large (with explicit linear length *L* = *n* − 4⌈log₂(2*n*+3)⌉ for *n* ≥ 24 under the displayed sufficient inequality) and any unbounded admissible chain is invariant under admissible rational translation (§3). Nothing here excludes a BA-219-admissible avoiding configuration.

**First unproved implication.** From the exact recurrence, the denominator form and the Padé/Legendre structure to an inequality {*R*<sub>2*n*</sub>} < 1/4 (and ≥ 1/32) for infinitely many *n*. No such implication was found even for a single infinite subsequence; every route needs a statement about the position of the numerator of *R*<sub>2*n*</sub> modulo its denominator that is not gauge invariant. A new analytic input (a quantitative lower bound for ‖2<sup>*k*</sup>·3 ln 2‖ at the aligned scale, and, per Phase 47, even exponent one would not yet give returns) is the only identified source.

**Wave 2 allocation.** Recommend moving spare capacity to Lane B (Lambert). Keep log 2 base 4 digit 0 as **Open** (OB-12); do not change any benchmark status.

## 5. Replay

**Finite certificate.** `python scripts/phase48_d_log2_location_sonnet.py` and `python -O scripts/phase48_d_log2_location_sonnet.py` produce identical output (compared byte for byte). The window construction uses a rational enclosure of *t*<sub>*n*</sub> in place of the real value and verifies window membership directly, so the positive controls are exact. Only `int` and `Fraction` are used; there are no floats or `assert` statements. It checks the recurrence and denominator form (§1), the forward tail map and margin lemma (§3), agreement of the series tails with a 1300-term Taylor enclosure, avoider windows and the residue criterion for 16 ≤ *n* ≤ 600 (124 target visits, 106 last-zero visits all captured; every hit has *y*<sub>*n*</sub> < 1/3), the family table, the local identities, the Legendre identities, the window barrier with its positive and negative controls, and the gauge lemma with its non-invariance counts.
