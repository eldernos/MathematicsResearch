# Half of the *h* = 3 targets miss every late balanced index of *e*

**Benchmark.** OB-15 (binary digits of *e*, `BC-16`): infinite occurrence of each digit is already proved, and the open half is the superlogarithmic transition count *T*<sub>2</sub>(*N*) / log *N* → ∞. The same Padé gate is the one BA-302 leaves open for bounded height *h* ≥ 3. This note does not settle that count, and it does not touch OB-16.

**Source tree.** Occurrence roster and barriers as frozen at `5a7a92ca` (Phase 65 receipt). The relevant ceiling is BA-302: unrestricted single-column images of *Q*<sub>*k*</sub> modulo 2<sup>*g*</sup> hit every residue ≡ ±1 (mod 8), so they cannot forbid a long equal-bit run. Corollary 3.4 of the Phase 65 exchange already excludes the centered targets ±1 (the cases *h* = 1 and *h* = 2). The first unresolved targets are ±7, which enter as soon as *h* = 3.

**Evidence.** Paper proof for the two stable residue classes, from the recurrence that defines `padeDenominator` and from the 2-adic isometry already deduced from the kernel-verified identity `padeDenominator_eq_signed_sum`. Finite modular computation for the witness table in the other two classes. No benchmark status changes. Cross-model review is not peer review.

## Theorem

Let *Q*<sub>0</sub> = *Q*<sub>1</sub> = 1 and

```math
Q_k = (4k - 2)\, Q_{k-1} + Q_{k-2} \qquad (k \ge 2),
```

extended to negative indices by *Q*<sub>−*n*−1</sub> = −*Q*<sub>*n*</sub>. Thus *Q*<sub>2</sub> = 7, *Q*<sub>−3</sub> = −7 and *Q*<sub>−2</sub> = −1. These are the diagonal Padé denominators of *e*.

Let an adjacent pair of binary changes of *e* sit at positions *u* < *v*, with run lengths *g* = *v* − *u* and *w* after *v*. The pair is λ-marked when *g* ≥ λ *u* and *w* ≥ λ *v*. Its second balanced index is the integer *k* with

```math
Q_k^2 \le 2^{v+w} < Q_{k+1}^2.
```

Take λ ≥ 5/12. (This is strictly stronger than √2 − 1, since √2 < 17/12.) Let *r* be the centered residue of *Q*<sub>*k*</sub> modulo 2<sup>*g*</sup>, the representative in (−2<sup>*g*−1</sup>, 2<sup>*g*−1</sup>].

**Theorem.** If *k* ≥ 16, then |*r*| ≥ 9 whenever *k* ≡ 1 (mod 4) or *k* ≡ 2 (mod 4).

In those two classes the ball |*r*| < 8 is empty, so the *h* = 3 bit test (equal bits from position 3 through *g* − 1) fails. The classes *k* ≡ 0 (mod 4) and *k* ≡ 3 (mod 4) are not covered. Their preimages of ∓7 are unbounded, and a one-line seed argument cannot reach them.

## Lemma

The arithmetic input on the actual denominators is the exact valuation against the two integer seeds.

**Lemma.** For every integer *m* ≥ 3 and every integer *k*,

1. if *k* ≡ 2 (mod 4), then *v*<sub>2</sub>(*Q*<sub>*k*</sub> − 7) = 1 + *v*<sub>2</sub>(*k* − 2);
2. if *k* ≡ 1 (mod 4), then *v*<sub>2</sub>(*Q*<sub>*k*</sub> + 7) = 1 + *v*<sub>2</sub>(*k* + 3), and therefore *Q*<sub>*k*</sub> ≡ −7 (mod 2<sup>*m*</sup>) forces *Q*<sub>*k*+1</sub> ≡ −1 (mod 2<sup>*m*</sup>).

Equivalently, *Q*<sub>*k*</sub> ≡ 7 (mod 2<sup>*m*</sup>) with *k* ≡ 2 (mod 4) if and only if *k* ≡ 2 (mod 2<sup>*m*−1</sup>), and *Q*<sub>*k*</sub> ≡ −7 (mod 2<sup>*m*</sup>) with *k* ≡ 1 (mod 4) if and only if *k* ≡ −3 (mod 2<sup>*m*−1</sup>).

The second clause is the two-column coupling at the seed −7: the next denominator is the centered residue −1, not a free parameter.

## Proof of the lemma

The recurrence gives *Q*<sub>2</sub> = 6·*Q*<sub>1</sub> + *Q*<sub>0</sub> = 7, and the reflection gives *Q*<sub>−3</sub> = −*Q*<sub>2</sub> = −7 and *Q*<sub>−2</sub> = −*Q*<sub>1</sub> = −1. Both seeds lie in the asserted mod-4 classes: 2 ≡ 2 and −3 ≡ 1 (mod 4).

Write *k* = 4*t* + ρ and *f*<sub>ρ</sub>(*t*) = *Q*<sub>4*t*+ρ</sub>, as a 2-adic series. The kernel-verified expansion `padeDenominator_eq_signed_sum` is

```math
f_\rho(t) = \sum_{n \ge 0} T_{\rho,n}(t), \qquad
T_{\rho,n}(t) = \frac{(-1)^{n+\rho}}{n!} \prod_{u=1-n}^{n} (4t + \rho + u).
```

The product runs over 2*n* consecutive integers, so its 2-adic content is at least *n* + ⌊*n*/2⌋, while *v*<sub>2</sub>(*n*!) = *n* − *s*<sub>2</sub>(*n*). Every coefficient of *T*<sub>ρ,*n*</sub> therefore has valuation at least

```math
B_n = \lfloor n/2 \rfloor + s_2(n).
```

For *n* ≥ 5 one has *B*<sub>*n*</sub> ≥ 4. The truncation through *n* = 4 has linear coefficients

| ρ | linear coefficient | *v*<sub>2</sub> |
| --- | --- | --- |
| 0 | −40 | 3 |
| 1 | −56 | 3 |
| 2 | −120 | 3 |
| 3 | 56 | 3 |

(the same four integers as the Phase 65 truncation; recomputed here from the product). The tail *n* ≥ 5 cannot cancel a valuation of 3, so the linear coefficient *c*<sub>ρ,1</sub> of *f*<sub>ρ</sub> satisfies *v*<sub>2</sub>(*c*<sub>ρ,1</sub>) = 3, and every higher coefficient has valuation at least 4. Hence

```math
v_2\bigl(f_\rho(r) - f_\rho(s)\bigr) = 3 + v_2(r - s).
```

Translating by *k* − *l* = 4(*r* − *s*) gives the isometry: if *k* ≡ *l* (mod 4), then

```math
v_2(Q_k - Q_l) = 1 + v_2(k - l).
```

Clause 1 is the case *l* = 2. Clause 2 is the case *l* = −3. If in addition *v*<sub>2</sub>(*k* + 3) ≥ *m* − 1, then *k* + 1 ≡ −2 (mod 2<sup>*m*−1</sup>) and −2 ≡ 2 (mod 4), so the same isometry against *Q*<sub>−2</sub> = −1 yields *Q*<sub>*k*+1</sub> ≡ −1 (mod 2<sup>*m*</sup>).

## Proof of the theorem

**Size of a denominator.** For *k* ≥ 2 the recurrence gives *Q*<sub>*k*</sub> > (4*k* − 2) *Q*<sub>*k*−1</sub>. For *k* ≥ 5 one has 4*k* − 2 ≥ 18 > 4, so log<sub>2</sub> *Q*<sub>*k*</sub> > 2 + log<sub>2</sub> *Q*<sub>*k*−1</sub>. The anchor *Q*<sub>4</sub> = 1001 > 2<sup>8</sup> gives log<sub>2</sub> *Q*<sub>4</sub> > 8, and therefore

```math
\log_2 Q_k > 2k \qquad (k \ge 4).
```

*Q*<sub>*k*</sub> is odd, so 2 log<sub>2</sub> *Q*<sub>*k*</sub> is not an integer. Balance says *Q*<sub>*k*</sub><sup>2</sup> ≤ 2<sup>*v*+*w*</sup>, hence *v* + *w* > 4*k*.

**Run cap.** Kernel-verified GF-469: for every *N* ≥ 1 except *N* = 5, the binary digits of *e* in positions *N* + 1 through 2*N* + 1 are not all equal. A run of length *w* starting at position *v* + 1 with *w* ≥ *v* + 1 would cover that block for *N* = *v*. For *v* ≠ 5 one gets *w* ≤ *v*, and likewise *g* ≤ *u* off that single exception. Then *v* ≥ (*v* + *w*)/2. For *k* ≥ 16 one has *v* + *w* > 64, so both endpoints lie past the exception *N* = 5.

**Gap versus index.** λ-marking gives *g* ≥ λ *u* = λ(*v* − *g*), hence *g* ≥ λ *v* / (1 + λ). Combining with *v* ≥ (*v* + *w*)/2 and *v* + *w* > 4*k*,

```math
g > \frac{2\lambda}{1+\lambda}\, k.
```

For λ ≥ 5/12 this coefficient equals 10/17 > 1/2, so *g* > *k*/2. For *k* ≥ 16,

```math
g > \log_2(k+3) + 1,
```

which is *k* < 2<sup>*g*−1</sup> − 3.

**The two stable classes.** Apply the lemma at *m* = *g*.

- If *k* ≡ 2 (mod 4) and the centered residue were +7, then *k* ≡ 2 (mod 2<sup>*g*−1</sup>). The only nonnegative solution below 2<sup>*g*−1</sup> is *k* = 2, which is smaller than 16.
- If *k* ≡ 1 (mod 4) and the centered residue were −7, then *k* ≡ −3 (mod 2<sup>*g*−1</sup>). The only solution in [0, 2<sup>*g*−1</sup>) is 2<sup>*g*−1</sup> − 3, which is larger than *k*.

The valuation form of the lemma also kills the targets ±1 in these classes as soon as *g* > 1 + log<sub>2</sub>(*k* + 2), which has already been arranged: *v*<sub>2</sub>(*Q*<sub>*k*</sub> ∓ 1) ≤ 1 + log<sub>2</sub>(*k* + 2). Every centered residue of *Q*<sub>*k*</sub> is ≡ ±1 (mod 8). Inside (−8, 8) the only such residues are ±1 and ±7. All four are excluded, so |*r*| ≥ 9 (the next candidates are ±9).

## Sharp countermodel for the other two classes

The same seed argument does not extend.

**Proposition.** In the class *k* ≡ 3 (mod 4), the solutions of *Q*<sub>*k*</sub> ≡ 7 (mod 2<sup>*m*</sup>) have unbounded signed representatives. In the class *k* ≡ 0 (mod 4), the solutions of *Q*<sub>*k*</sub> ≡ −7 (mod 2<sup>*m*</sup>) have unbounded signed representatives.

*Proof.* Suppose the signed representative *s*<sub>*m*</sub> ∈ (−2<sup>*m*−2</sup>, 2<sup>*m*−2</sup>] stayed bounded along an infinite set of *m*. Passing to a constant value *s*, the isometry would give *Q*<sub>*s*</sub> ≡ 7 (mod 2<sup>*m*</sup>) for every large *m*, hence *Q*<sub>*s*</sub> = 7 as integers. The only index with *Q*<sub>*s*</sub> = 7 is *s* = 2, and 2 ≢ 3 (mod 4). For a negative *s* the reflection writes *Q*<sub>*s*</sub> = −*Q*<sub>−*s*−1</sub> with −*s*−1 ≥ 0, so *Q*<sub>*s*</sub> is negative or *Q*<sub>*s*</sub> = −1, never +7. The same reasoning with target −7 forces *Q*<sub>*s*</sub> = −7, whose only integer solution is *s* = −3 ≡ 1 (mod 4), not 0 (mod 4). Therefore the signed representatives are unbounded in both remaining classes. ∎

Unboundedness is sharp against the hope that every *h* = 3 target is a fixed small index. The first cancellation is completely explicit: *v*<sub>2</sub>(*Q*<sub>35</sub> − 7) = 14 with 35 ≡ 3 (mod 4), while *v*<sub>2</sub>(*Q*<sub>35</sub> − *Q*<sub>3</sub>) = 6 = 1 + *v*<sub>2</sub>(32). The valuations match and then rise, so *k* = 3 is already not the solution past modulus 2<sup>6</sup>. A direct run of the recurrence modulo 2<sup>*m*</sup> gives the fundamental representative (and its second column) at several moduli:

| *m* | class *k* ≡ 3, target +7 | second column | class *k* ≡ 0, target −7 | second column |
| --- | --- | --- | --- | --- |
| 8 | 35 | −87 | 92 | 57 |
| 14 | 35 | −2647 | 8156 | 3641 |
| 16 | 24611 | 13737 | 8156 | 20025 |
| 20 | 450595 | −182871 | 73692 | 216633 |
| 22 | 450595 | (same plateau) | 1646556 | — |

Through *m* = 22 the class-3 absolute representative is at least 2*m* (the tight step is *m* = 14, where 35 ≥ 28). That comparison is a finite check, not an induction.

The second column is determined once the first column and the mod-4 class are fixed, as BA-302 already records, but on these moving solutions it is only moderately large: at *m* = 20 one has |*Q*<sub>*k*+1</sub>| = 182871 < 4·450595. It does not, by itself, break the Archimedean allowance |α| ≪ *k* · 2<sup>*h*</sup> at height *h* = 3.

## Scope

The theorem empties the disk |*r*| < 8 at late balanced indices in two of the four mod-4 classes. It uses the run cap from GF-469 (kernel-verified) and the Padé recurrence. It does not use single-pair absolute-error bounds, B3 multiplier counts, or factorial-window re-encoding, which are the mechanisms BA-302 blocks.

What it does not give:

- It does not improve the binary run deficit of *e*. A centered residue of size at least 9 forbids only pairs with *v* − *w* ≤ 3 in the two stable classes. The dyadic floor liminf 2<sup>*n*</sup> ‖2<sup>*n*</sup> *e*‖ ≥ 353/2 already forbids every run of deficit ≤ 3 for all large *n*, in every class. OB-15's open half, *T*<sub>2</sub>(*N*) / log *N* → ∞, stays open.
- It does not exclude *h* = 3 in the classes *k* ≡ 0 and *k* ≡ 3 (mod 4). Those preimages are unbounded, so the obstruction is a moving 2-adic condition, not a missed small seed.
- It does not force a prescribed ternary digit of *e*. OB-16 remains open for the reason already stated in the Phase 65 greedy note: a positive supply of base-3 changes can alternate between two symbols. Nothing here couples a ternary digit to these binary seeds.

## Falsifiable next step

Prove, or refute by a single modulus, that for every *m* ≥ 7 the signed solution *s*(*m*) of *Q*<sub>*k*</sub> ≡ 7 (mod 2<sup>*m*</sup>) in the class *k* ≡ 3 (mod 4), and of *Q*<sub>*k*</sub> ≡ −7 (mod 2<sup>*m*</sup>) in the class *k* ≡ 0 (mod 4), satisfies |*s*(*m*)| ≥ 2*m*.

This holds for all 7 ≤ *m* ≤ 22 by the table above and the intermediate moduli computed with the same recurrence. If it holds for every *m* ≥ 7, the moving classes are excluded from the λ ≥ 5/12 balanced window by the same size comparison as the theorem: a balanced index would need *g* > *k*/2, while the congruence modulus cannot exceed the 2-valuation, so *k* < 2*g* ≤ 2*m* ≤ |*s*| forces *k* off the solution class. One modulus with |*s*(*m*)| < *m*/2 would be a concrete candidate and would have to be tested against *Q*<sub>*k*</sub><sup>2</sup> ≤ 2<sup>*v*+*w*</sup> < *Q*<sub>*k*+1</sub><sup>2</sup> for an actual λ-marked pair of *e*, not merely against the image of *Q*<sub>*k*</sub>.
