# Phase 64 Wave I · Team L & Pπ · Appendix C on the literal ln 2 and π increments

**Scope.** Appendix C1 (asymptotic equivalence *W*<sub>*N*</sub>/*F*<sub>*N*</sub> → 1), Appendix C2 (moving-window equivalence), and their use on literal ln 2 in base 4 and literal π in base 16. Sources read: Phase 63 notes [B1](../phase63/w1-b1-ln2-heads-sol.md), [B2](../phase63/w1-b2-ln2-countermodels-astra.md), [D](../phase63/w1-d-pi-residue-sol.md), [B × D exchange](../phase63/w2-ex-ln2-pi-bd-sol.md), [G](../phase63/w1-g-doubling-window-sol.md), the [Phase 61 compositions README](../../scripts/phase61_lean_compositions/README.md), `NormalityChecker/Phase63DoublingWindowDiscrepancy.lean`, `NormalityChecker/Phase60AllRadixDiscrepancy.lean`, the BA-294 and BA-295 atlas entries, and GF-546 [Theorems 2A–2B](../phase63/w1-w-wildcard-neon.md). Base commit `eb07a77d`. Cross-model review is not independent human peer review.

## Verdict

| Item | Verdict | Label |
|---|---|---|
| C1 for even *b* | **Correct.** Every step survives. With exact nearest rounding it sharpens to a two-sided finite inequality with explicit constants (Theorem 1). | Paper proof + Finite certificate |
| C1, odd *b* | **False as stated** (|*h*| < (*b* − 1)/2). There is an explicit base-3 counterexample (strict infimum 360 vs *W* = 22). It is repaired by pooling the two modes ±(*b* − 1)/2 into a single mode **for irrational *x* (or with a constant tie convention at the fixed point 1/2)** (repaired per R1-LP-2). The brief only claims even *b*. | Paper proof + Finite certificate |
| C1 without lookahead | **False.** Truncating runs at *N* adds about log<sub>*b*</sub> *N*, and *W*<sub>*N*</sub> can be *o*(log *N*). The brief's insistence on true lookahead is necessary. | Paper proof + Finite certificate |
| C2 | **Correct**, including the integer rounding, the *J*-fold split and the converse. Quantitative form: liminf ≥ ⌈log(*β*/*α*)/log *μ*<sub>\*</sub>⌉ − 1 when 1 < *μ*<sub>\*</sub> < ∞ (Theorem 2). | Paper proof on Kernel-verified Phase 63 lemmas |
| C2 → π, ln 2 | *μ*<sub>\*</sub> = 1 in every base, conditional on Yu (π) and Krisman (logs), both **unrefereed**. | External input |
| C2 → algebraic irrationals | *μ*<sub>\*</sub> = 1 by Ridout (1957). | External input |
| C2 → *e* | Only *μ*<sub>\*</sub> ≤ 2 is available (from *μ*(*e*) = 2). This gives liminf ≥ ⌈log<sub>2</sub>(*β*/*α*)⌉ − 1 in every base, base 10 included. **No exponent-one input is justified for *e*.** | Paper proof + classical *μ*(*e*) = 2 |
| Formalization | C2 forward and converse compose from existing Phase 63 declarations plus a shift lemma. Estimated at 300–500 lines. The exact-rounding form of C1 is a larger but clean target. | Proposal |
| New exception bound on literal ln 2 / π surviving BA-294 | **None.** C1 is a lossless reformulation: it holds for every real *x*, BA-294 substitutes included. It converts *D*<sup>−</sup> < 1 into a cofinal linear bound on *F*<sub>*N*</sub>, with explicit constants. The only new literal statement is a transfer: *F*<sub>*N*</sub>/(log *N*)<sup>2</sup> → ∞, conditional on the same External inputs as Phase 61. | Paper proof + External input |
| Literal measurements to *N* = 2048 | *F*<sub>*N*</sub>/*N* ∈ [0.964, 0.993] and *W*<sub>*N*</sub>/*N* ∈ [0.922, 0.982]. The optimum is always *K*\* = 1. The longest constant-increment run is 6 for ln 2 and 4 for π. | Finite certificate (finite measurement only) |

No benchmark status changes. BC-08 (π) and BC-09 (ln 2) stay as registered. The statements here create no new nonnormality, normality or recurrence status for any constant.

## 1. Appendix C1: audit and repair

### 1.1 Setting

Fix an even *b* ≥ 2 and a real *x*. Let *R*<sub>*i*</sub> be integers, *e*<sub>*i*</sub> = *b*<sup>*i*</sup>*x* − *R*<sub>*i*</sub>, and *d*<sub>*i*</sub> = *R*<sub>*i*+1</sub> − *bR*<sub>*i*</sub>, so that *e*<sub>*i*+1</sub> = *be*<sub>*i*</sub> − *d*<sub>*i*</sub>. A *mode* is an integer *h* with |*h*| < (*b* − 1)/2. Its fixed point is *h*/(*b* − 1). Write *f*<sub>*i*</sub> = *e*<sub>*i*</sub> − *h*/(*b* − 1). Then *d*<sub>*i*</sub> = *h* exactly when *f*<sub>*i*+1</sub> = *bf*<sub>*i*</sub>. Let run<sub>*h*</sub>(*i*) be the number of consecutive *j* ≥ *i* with *d*<sub>*j*</sub> = *h*, computed with true lookahead. Then

- *V*<sub>*h*</sub>(*N*, *K*) = #{*i* < *N* : run<sub>*h*</sub>(*i*) < *K*}
- *F*<sub>*N*</sub> = inf over *h* and *K* ≥ 1 of [*V*<sub>*h*</sub>(*N*, *K*) + *Nb*<sup>−*K*</sup>] *(defined as an infimum per R1-LP-1; for irrational *x* all runs are finite and *F*<sub>*N*</sub> < *N* guarantees attainment at a finite *K*\*, whereas rational examples like *x* = 1/3 in base 2 or *x* = 0 have no finite minimizer)*
- *W*<sub>*N*</sub> = *N*(1 − *D*<sub>*N*</sub>) = min over closed arcs of (*M* + *Nℓ*)

The last identity is Kernel-verified: `exists_minimizingClosedArc` and `windowDeficit_le_closedArcCost`.

**(a) Clearance.** For even *b* there are exactly *b* − 1 modes, with |*h*| ≤ (*b* − 2)/2. Their minimum clearance from ±1/2 is

```math
\frac12-\frac{b-2}{2(b-1)}=\frac{1}{2(b-1)}>0 .
```

This is 1/2 for *b* = 2 and 1/6 for *b* = 4, and the script checks it exactly for every even *b* ≤ 200. The next candidate, |*h*| = *b*/2, has |*h*|/(*b* − 1) = *b*/(2(*b* − 1)) > 1/2, so it is never a lift. Each fixed point *k*/(*b* − 1) mod 1 has exactly one representative strictly inside (−1/2, 1/2), because *b* − 1 is odd. The clearance is fixed for fixed *b*, so any slack *ε*<sub>*i*</sub> → 0 eventually falls below every fraction of it. The only cost is a finite initial segment, discussed in (c).

### 1.2 Theorem 1 (exact nearest rounding)

**Paper proof + Finite certificate.** Let *b* be even and *R*<sub>*i*</sub> a nearest integer to *b*<sup>*i*</sup>*x* (ties either way). Then for every *N* ≥ 1:

1. **Run-arc bound.** For every mode *h* and every *K* ≥ 1,

   ```math
   W_N\le V_h(N,K)+N\,b^{-K}\,\frac{2b-3}{b-1}.
   ```

   Consequently *W*<sub>*N*</sub> ≤ *V*<sub>0</sub>(*N*, *K*) + *N*2<sup>−*K*</sup> for *b* = 2. For *b* ≥ 4,

   ```math
   W_N\le \Bigl(1+\frac1K\Bigr)V_h(N,K)+1+N\,b^{-K}.
   ```

2. **Upper comparison.** Taking infima in (1) gives *F*<sub>*N*</sub> ≥ (*W*<sub>*N*</sub> − 1)/2 for every *N* when *b* ≥ 4, and *F*<sub>*N*</sub> ≥ *W*<sub>*N*</sub> when *b* = 2. For **irrational *x*** with *F*<sub>*N*</sub> < *N*, the infimum is attained at a finite (*h*\*, *K*\*) with *K*\* ≥ log<sub>*b*</sub>(*N*/*F*<sub>*N*</sub>), giving *W*<sub>*N*</sub> ≤ (1 + 1/*K*\*)*F*<sub>*N*</sub> + 1 (repaired per R1-LP-1).
3. **Reverse comparison.** Suppose *N* ≥ 2 and *W*<sub>*N*</sub> < *N*/(2*b*<sup>2</sup>). Let *K*<sub>ℓ</sub> be the largest *K* with 2*b*<sup>*K*+1</sup>ℓ < 1, for a minimizing arc of length ℓ. Then *K*<sub>ℓ</sub> ≥ max(1, log<sub>*b*</sub>(*N*/(2*W*<sub>*N*</sub>)) − 2) and

   ```math
   F_N\le\Bigl(1+\frac{3}{K_\ell}\Bigr)W_N+3 .
   ```

In particular, for **irrational *x***, along every unbounded sequence on which *W*<sub>*N*</sub> = *o*(*N*), or equivalently *F*<sub>*N*</sub> = *o*(*N*), we have

```math
\frac{W_N}{F_N}=1+O\!\Bigl(\frac{1}{\log_b(N/W_N)}+\frac{1}{W_N}\Bigr)\longrightarrow 1 .
```

This uses *W*<sub>*N*</sub> → ∞ for irrational *x*, which is G §6 on prefixes.

*Proof of 1.* Suppose *d*<sub>*i*</sub> = … = *d*<sub>*i*+*K*−1</sub> = *h*. Then *f*<sub>*i*</sub> = *b*<sup>−*K*</sup>*f*<sub>*i*+*K*</sub>, and

```math
|f_{i+K}|\le \tfrac12+\tfrac{|h|}{b-1}\le 1-\tfrac{1}{2(b-1)} .
```

So {*b*<sup>*i*</sup>*x*} lies in the closed arc of half-width *b*<sup>−*K*</sup>(1 − 1/(2(*b* − 1))) about *h*/(*b* − 1). That arc has length *b*<sup>−*K*</sup>(2*b* − 3)/(*b* − 1) < 1. Every start outside it is counted in *V*<sub>*h*</sub>(*N*, *K*), and the closed-arc cost bound gives the first inequality. For *b* = 2 the factor is 1. For *b* ≥ 4, replace *K* by *K* + 1, use (2*b* − 3)/(*b*(*b* − 1)) ≤ 1, then apply the group-shift bound (1.3) with *c* = 1.

*Proof of 3.* Let the minimizing arc start at *a* and have length ℓ, with *M* misses. Since *M* ≤ *W*<sub>*N*</sub> < *N*/8 and *N* ≥ 2, we have 2*M* < *N* − 1, so two hits are adjacent in time (G §2). Their lifts *v*<sub>*j*</sub>, *v*<sub>*j*+1</sub> ∈ [0, ℓ] give (*b* − 1)*a* = *k* + *δ* with *k* an integer and *δ* = *v*<sub>*j*+1</sub> − *bv*<sub>*j*</sub> ∈ [−*bℓ*, ℓ]. Every hit therefore lies within *bℓ*/(*b* − 1) of the fixed point *k*/(*b* − 1) mod 1. That point is unique because ℓ < 1/(2*b*). Its lift is *h*/(*b* − 1).

At a hit *i*, *e*<sub>*i*</sub> = *h*/(*b* − 1) + *n* + *f* with |*f*| ≤ *bℓ*/(*b* − 1). From |*e*<sub>*i*</sub>| ≤ 1/2 we get *n* = 0, since *bℓ* < 1/2. If |*f*<sub>*i*+*j*</sub>| ≤ *ρ* and *d*<sub>*i*+*j*</sub> ≠ *h*, then

```math
|e_{i+j+1}|\ge \frac{b}{2(b-1)}-b\rho>\frac12
\quad\text{whenever}\quad b\rho<\frac{1}{2(b-1)} ,
```

which is impossible for a nearest integer. Since |*f*<sub>*i*+*j*</sub>| ≤ *b*<sup>*j*+1</sup>ℓ/(*b* − 1), the increments stay equal to *h* for *j* < *K*<sub>ℓ</sub>, even past the horizon. So every hit is a good start, and *V*<sub>*h*</sub>(*N*, *K*<sub>ℓ</sub>) ≤ *M*.

Now use *K*<sub>ℓ</sub> + 3. From 2*b*<sup>*K*<sub>ℓ</sub>+2</sup>ℓ ≥ 1 we get *Nb*<sup>−*K*<sub>ℓ</sub>−3</sup> ≤ 2*Nℓ*/*b* ≤ *Nℓ*. The group-shift bound then gives *F*<sub>*N*</sub> ≤ (1 + 3/*K*<sub>ℓ</sub>)*M* + 3 + *Nℓ*. If ℓ = 0, the two adjacent hits coincide, so the orbit sits on a fixed point and *V*<sub>*h*</sub> ≤ *M* for every *K*. In that case *F*<sub>*N*</sub> ≤ *W*<sub>*N*</sub>. ∎

### 1.3 (b) The group-shift bound has no exceptions

**Paper proof + Finite certificate.** For every mode *h*, *K* ≥ 1, *c* ≥ 1 and *N* ≥ 1,

```math
V_h(N,K+c)\le\Bigl(1+\frac cK\Bigr)V_h(N,K)+c .
```

Group the starts *i* < *N* by their next mismatch *μ* = min{*j* ≥ *i* : *d*<sub>*j*</sub> ≠ *h*}. Such a *μ* exists for irrational *x*. For rational *x* the inequality is trivial if the run is infinite.

- A group with *μ* < *N* is the set (*μ*′, *μ*] ∩ [0, *N*), where *μ*′ is the previous mismatch or −1. If it has *g* elements, it contributes min(*g*, *K*). Its increase min(*g*, *K* + *c*) − min(*g*, *K*) is at most *c*, and is nonzero only when *g* > *K*, that is, when its contribution is already *K*. So the increase is at most (*c*/*K*)min(*g*, *K*).
- At most one group straddles the right edge, *μ* ≥ *N*. Its bad starts form [max(*μ*′ + 1, *μ* − *K* + 1, 0), *N* − 1], which grows by at most *c* when *K* → *K* + *c*.

Empty groups (consecutive mismatches give *g* = 1), the clipped first group, *K* = 1 and a run crossing *N* all fit these two cases. The script checks 368,780 instances on exact rational orbits plus a hand-built edge-case list, with no exception.

### 1.4 (c) Early hits under approximate rounding

Under the brief's hypothesis |*e*<sub>*i*</sub>| ≤ 1/2 + *ε*<sub>*i*</sub> with *ε*<sub>*i*</sub> → 0, fix *i*<sub>0</sub> such that *ε*<sub>*i*</sub> < 1/(4(*b* − 1)) for all *i* ≥ *i*<sub>0</sub>. Then:

- The lift argument and run propagation above hold for every hit *i* ≥ *i*<sub>0</sub>. The clearance condition becomes 2*b*<sup>*K*+1</sup>ℓ < 1/2, which costs one more unit of *K*.
- Hits *i* < *i*<sub>0</sub> may sit on a wrong lift and add at most *i*<sub>0</sub> = *O*(1) to *V*<sub>*h*</sub>.
- In part 1, *C* = sup|*e*<sub>*i*</sub>| + 1/2 replaces 1 − 1/(2(*b* − 1)), and *c* is chosen with 2*Cb*<sup>−*c*</sup> ≤ 1.

Since *W*<sub>*N*</sub> → ∞, every *O*(1) term is harmless, and the asymptotic statement of C1 stands as written.

The literal heads fit this hypothesis:

| Head | Tail bound | Consequence |
|---|---|---|
| π, BBP head | *τ*<sub>*n*</sub> < 1/(64(*n* + 1)<sup>2</sup>) | 2*C*/16 < 1, so part 1 holds verbatim with *c* = 1 |
| ln 2, Taylor head *H*<sub>*n*</sub> = 4<sup>*n*</sup>*T*<sub>2*n*</sub> | *τ*<sub>0</sub> = ln 2, *τ*<sub>*n*</sub> < 1/(2*n* + 1) | Part 1 holds verbatim with *c* = 1 for *n* ≥ 1, and the bound 2*C*/4 < 1 already holds at *n* = 0 |

### 1.5 (d) The regimes, and the ratio along unbounded sequences

Part 2 needs no hypothesis. Part 3 needs only *W*<sub>*N*</sub> < *N*/(2*b*<sup>2</sup>). The conditions *W*<sub>*N*</sub> = *o*(*N*) and *F*<sub>*N*</sub> = *o*(*N*) are therefore equivalent along any sequence, and the ratio tends to 1 along every unbounded sequence satisfying either. The convergence rate 1 + Θ(1/*K*) is genuinely slow. On sparse witnesses with *W*<sub>*N*</sub> = *o*(*N*) the script measures *W*/*F* rising from 0.645 to 0.701 (*b* = 2, gaps *j*<sup>2</sup>) and from 0.782 to 0.822 (*b* = 2, gaps 2<sup>*j*</sup>, *N* ≤ 2040, *K*\* = 8). This is consistent with 1 − *W*/*F* ≈ 1.4/*K*\*. It is a finite trend, not a proof.

**Comparison with GF-546.** Take *H*<sub>*h*</sub> = {*i* : *d*<sub>*i*</sub> ≠ *h*}. Then *V*<sub>*h*</sub>(*N*, *K*) is GF-546's left *K*-thickening volume *V*<sub>*N*</sub>(*H*<sub>*h*</sub>; *K*) plus the contribution of the one edge group, which is at most *K*. So *F*<sub>*N*</sub> = min over *h* of Φ̄<sub>*b*</sub>(*H*<sub>*h*</sub>; *N*), up to an additive *O*(*K*\*). GF-546 Theorem 2B gives a two-sided comparison with factor max(4, 2*b*)*b*<sup>2</sup>, and only for its constructed witness *x*<sub>*H*′</sub>. C1 gives factor 1 + *o*(1) for **every** *x* in the *o*(*N*) regime, at the price of using the actual mismatch sets of all modes. For the Kempner–Fredholm number (BC-45), *V*<sub>0</sub>(*N*, *K*) ≈ *K*log<sub>2</sub>*N*, so *F*<sub>*N*</sub> ~ (log<sub>2</sub>*N*)<sup>2</sup>. This agrees with GF-546's leading constant for 1 − *D*<sub>*N*</sub>(*K*<sub>2</sub>; 2), which its proof also computed from *V*<sub>*N*</sub> + *N*2<sup>−*K*</sup>. C1 explains why that functional is asymptotically exact rather than a coincidence of the construction.

### 1.6 Two failure modes found

1. **Odd base.** In base 3 the only strict mode is *h* = 0. Orbits concentrated at 1/2 (the base-3 digit 1 repeated) have increments ±1, because 1/2 has the two lifts ±1/2. The script builds blocks of 1s with separators of length 10·2<sup>*k*−1</sup>, at *N* = 360:

   | Separators | *W* | *F*, \|*h*\| < 1 | *F*, \|*h*\| ≤ 1 | *F*, pooled ±1 mode |
   |---|---:|---:|---:|---:|
   | One-sided (all 0) | 19 | 400 | 24 | 24 |
   | Alternating 0 and 2 | 22 | 480 | 160 | 19 |

   So C1 fails for odd *b* even with the wide mode range. The repair is a single pooled mode in which a start is good if the next *K* increments are all +(*b* − 1)/2 or all −(*b* − 1)/2. Theorem 1's proof then goes through, with the two-sided arc around 1/2. The pooled repair is a Paper proof sketch plus this finite check. The brief restricts C1 to even *b*, so the even-base statement itself is not affected.

2. **No lookahead.** Truncating runs at *N* gives *F*<sub>*N*</sub><sup>trunc</sup> ≥ min over *K* of (*K* − 1 + *Nb*<sup>−*K*</sup>) = log<sub>*b*</sub>*N* − *O*(1) for every *x*. For a Liouville-type *x* with a gap far beyond *N*, *W*<sub>*N*</sub> stays bounded. The script shows *W* ≈ 3, *F* ≈ 3 and *F*<sup>trunc</sup> = 6, 7, 8 at *N* = 64, 256, 1024. So C1 is **false** for the truncated count. For π and ln 2 it is harmless asymptotically: Phase 61 gives *W*<sub>*N*</sub> ≫ (log *N*)<sup>2</sup> (External input), and the truncation error is *O*(log *N*).

## 2. Appendix C2: audit and quantitative form

Let *δ*<sub>*p*</sub> = ‖(*b* − 1)*b*<sup>*p*</sup>*x*‖ and *μ*<sub>\*</sub> = 1 + limsup over *p* of (−log<sub>*b*</sub>*δ*<sub>*p*</sub>)/*p*. This equals G §6's *μ*<sub>*b*,*b*−1</sub>(*x*), and always *μ*<sub>\*</sub> ≥ 1. For 0 < *α* < *β*, put *m* = ⌈*αT*⌉, *N* = ⌈*βT*⌉ − *m* = #(ℤ ∩ [*αT*, *βT*)), and *W* = *N*(1 − *D*<sub>[*αT*,*βT*)</sub>).

**Theorem 2. Paper proof**, using Kernel-verified Phase 63 lemmas and G §6.

- If *μ*<sub>\*</sub> = 1, then *W*/log<sub>*b*</sub>*T* → +∞ for every fixed 0 < *α* < *β*.
- If 1 < *μ*<sub>\*</sub> < ∞, then

  ```math
  \liminf_{T\to\infty}\frac{W}{\log_b T}\ \ge\ \Bigl\lceil\frac{\log(\beta/\alpha)}{\log\mu_*}\Bigr\rceil-1 .
  ```

- If *μ*<sub>\*</sub> > 1 and 1 < *β* < *μ*<sub>\*</sub>, then along the infinitely many good cuts *p* = *T*, the window [*T*, *βT*) has *W* ≤ *N b*<sup>((*β*−1)−*γ*)*T*</sup>/(*b* − 1) → 0 for every *γ* ∈ (*β* − 1, *μ*<sub>\*</sub> − 1).

So *μ*<sub>\*</sub> = 1 holds exactly when the ratio tends to +∞ for every pair, as C2 states.

Checks:

1. **Integer rounding.** For any reals *α* = *α*<sub>0</sub> < … < *α*<sub>*J*</sub> = *β*, the half-open real intervals partition [*αT*, *βT*). So the integer windows [⌈*α*<sub>*j*</sub>*T*⌉, ⌈*α*<sub>*j*+1</sub>*T*⌉) partition the starts exactly and Σ*N*<sub>*j*</sub> = *N*. The script verifies 8,820 partitions exactly.
2. **Common arc.** The full window's minimizing closed arc is admissible for each subwindow. Its misses and length weight split additively, so *W* ≥ Σ*W*<sub>*j*</sub>. This is `windowDeficit_prefix_ge_sum_disjoint` after the shift *x* ↦ *b*<sup>*m*</sup>*x*. The script checks 8,820 instances exactly.
3. **Subcritical estimate.** This is G §6, second bullet. If the window ratio *κ* exceeds *μ*<sub>\*</sub>, then eventually *W* > log<sub>*b*</sub>*N* − log<sub>*b*</sub>log<sub>*b*</sub>*N* − 3. I rechecked each step:
   - (3) gives *N* − *γm* ≤ 2 + (1 + *γ*)*M*.
   - Both guards hold, since (*b*<sup>*M*+1</sup> + 1)*bℓ* ≤ 1/*b* + *b*log<sub>*b*</sub>*N*/*N*.
   - The threshold is uniform in the window position once *m* is past the index where *δ*<sub>*s*</sub> ≥ *b*<sup>−*γs*</sup>.

   The exact ratio needed is *α*<sub>*j*+1</sub>/*α*<sub>*j*</sub> > *μ*<sub>\*</sub>. A geometric split with ratio *r* = (*β*/*α*)<sup>1/*J*</sup> works for every *J* with *r* > *μ*<sub>\*</sub>. Then log<sub>*b*</sub>*N*<sub>*j*</sub> = log<sub>*b*</sub>*T* + *O*<sub>*J*</sub>(1), so *W* ≥ *J*log<sub>*b*</sub>*T* − *O*<sub>*J*</sub>(log log *T*). Under *μ*<sub>\*</sub> = 1, *J* is arbitrary, and it is sent to infinity only after taking the liminf. This proves the first two bullets.
4. **Converse.** Take *α* = 1, *m* = *T* = *p* and *N* = ⌈*βp*⌉ − *p* ≤ (*β* − 1)*p* + 1. The tail span is `windowDeficit_le_tailSpan` with *h* = 0, and gives *W* ≤ *N*(*b*<sup>*N*−1</sup> − 1)*δ*<sub>*p*</sub>/(*b* − 1). The requirement *γ* > *β* − 1 is exactly what makes the exponent negative. The script checks 252 windows built this way: the tail-span bound holds exactly, with *W* ≤ *Nb*<sup>−(*g*−*N*+1)</sup>.
5. **Consistency with Phase 61.** Prefix splitting into windows of ratio *κ* > *μ*<sub>\*</sub> gives *W*(0, *N*) ≥ (1 − *o*(1))(ln *N*)<sup>2</sup>/(2 ln *b* · ln *κ*). Under *μ*<sub>\*</sub> = 1 this recovers Phase 61's (log *N*)<sup>2</sup> divergence. For finite *μ* its constant is half of Phase 55/56's 1/(ln *b* · ln *μ*), so no improvement is claimed.

### 2.1 Applications, with inputs named

- **π.** Yu's `PiPower.prime_support_bound` proves `SmoothBound π`. That says: for each finite set of primes *S* and each *ε* > 0, eventually |π − *M*/*q*| > *q*<sup>−1−*ε*</sup> for all *S*-smooth *q* and all integers *M*. Take *q* = (*b* − 1)*b*<sup>*p*</sup> with *S* the primes dividing *b*(*b* − 1). Then *δ*<sub>*p*</sub> > *q*<sup>−*ε*</sup>, so *μ*<sub>\*</sub>(π) = 1 in every base. **External input:** Yu, *The base-b irrationality exponent of π is 1* (Hexagon 2612.00356v3 / arXiv 2612.06532v1), Lean proof pinned at `96ae451c`. It is unrefereed. Composition with C2 runs in the same Lean 4.36.0 environment.
- **ln 2 and rational-affine logs.** Krisman's Theorem 1.2 (`MuBLog.Final`, Hexagon 2612.00426v1) proves `LogSmoothBound`, applied with coefficients (*b* − 1)*u* and (*b* − 1)*v*. This gives *μ*<sub>\*</sub> = 1 in every base. **External input**, unrefereed. Lean 4.34.1 requires the Phase 61 porting route.
- **Unconditional, refereed alternatives.** Zeilberger–Zudilin give *μ*(π) < 7.104 and Marcovecchio gives *μ*(ln 2) < 3.575. Since *μ*<sub>\*</sub> ≤ *μ*, Theorem 2 yields finite liminf bounds of ⌈log(*β*/*α*)/log 7.104⌉ − 1 and ⌈log(*β*/*α*)/log 3.575⌉ − 1. These are *External input* (published).
- **Algebraic irrationals.** The precise input is Ridout's theorem (D. Ridout, *Mathematika* 4 (1957) 125–131), in its one-sided form: for algebraic *α* and a finite set *S* of primes, |*α* − *p*/*q*| < *q*<sup>−1−*ε*</sup> has finitely many solutions with *q* an *S*-unit and *p* unrestricted. Hence *μ*<sub>\*</sub> = 1 in every base. **External input.**
- ***e*.** Only *μ*(*e*) = 2 is available. It follows from Euler's continued fraction, re-derived without external input in GF-543 / BA-292, so *μ*<sub>\*</sub>(*e*) ≤ 2 in every base. Theorem 2 then gives liminf *W*/log<sub>*b*</sub>*T* ≥ ⌈log<sub>2</sub>(*β*/*α*)⌉ − 1 in every base *b*, base 10 included. This is a Paper proof. *μ*<sub>\*</sub>(*e*) = 1 in any base is **Open**, and no such assumption is used. By C2 it is equivalent to the superlogarithmic moving-window statement for *e*.

### 2.2 Formalization assessment

**C2 is cleanly formalizable** on `Phase63DoublingWindowDiscrepancy` with no new analytic idea.

- **Forward direction.** State the hypothesis as `∀ γ > 0, ∀ᶠ p in atTop, exp(-γ p log b) ≤ distInt(b^p (b-1) x)`. For each subwindow ratio *κ*<sub>*j*</sub> > 1, `proportionalScaledDist b x κ_j p ≥ b^{(κ_j-1-γ)p}` → ∞, so `floor_to_proportional_ceil_eventually` applies with every *H*. This gives *W*<sub>*j*</sub> ≥ log<sub>*b*</sub>*N*<sub>*j*</sub>/*κ*<sub>*j*</sub> + *H* without needing the unformalized G §6 bullet. Summing over a geometric split gives *W* ≥ (*J*/*r*)log<sub>*b*</sub>*T* − *O*(1), and *J*/*r* → ∞.
- **Superadditivity.** Needs a one-line shift lemma, `windowDeficit b x m N = windowDeficit b (b^m x) 0 N` (from `pow_add`), then `windowDeficit_prefix_ge_sum_disjoint`.
- **Converse.** `windowDeficit_le_tailSpan`.
- **π instance.** `SmoothBound π` implies the hypothesis, as in the Phase 61 driver.

The estimate is 300–500 lines. The friction is the ceiling bookkeeping and the step "∀ *L*, eventually *L* log *T* ≤ *W*". Proposed statement:

```lean
theorem proportional_window_superlog {b : ℕ} (hb : 2 ≤ b) {x : ℝ}
    (hx : ∀ γ : ℝ, 0 < γ → ∀ᶠ p : ℕ in atTop,
      Real.exp (-(γ * p * Real.log b)) ≤ distInt ((b:ℝ)^p * ((b:ℝ) - 1) * x))
    {α β : ℝ} (hα : 0 < α) (hαβ : α < β) :
    ∀ L : ℝ, ∀ᶠ T : ℕ in atTop,
      L * Real.log T ≤ windowDeficit b x ⌈α * T⌉₊ (⌈β * T⌉₊ - ⌈α * T⌉₊)
```

**C1 (Theorem 1) is formalizable but larger,** estimated at 800–1,200 lines. It needs:

- definitions of the nearest increment, `runLength` and `V`;
- the group-shift counting lemma (Finset partition by next mismatch);
- the run-to-arc inclusion (`windowDeficit_le_closedArcCost` with origin *h*/(*b* − 1) − radius);
- the reverse lift argument, which reuses the adjacency step of `closedArc_span` (currently internal to that proof).

Recommended order: Theorem 1.1–1.2 first. They alone give *F*<sub>*N*</sub> ≥ (*W*<sub>*N*</sub> − 1)/2 and hence the conditional literal transfer in §3.

## 3. Literal ln 2 (base 4) and π (base 16)

### 3.1 Construction (Finite certificate)

**ln 2.** Two independent anchors are used: the Taylor series Σ1/(*k*2<sup>*k*</sup>) and the unadjusted atanh series 2Σ<sub>*k* odd</sub>1/(*k*3<sup>*k*</sup>), each with its own rigorous integer enclosure. Each anchor separately certifies every nearest integer *R*<sub>*n*</sub> = [4<sup>*n*</sup> ln 2], *n* ≤ 2144, and they agree at every row, with minimum clearance ≥ 2<sup>−12</sup>. All three signed modes *h* ∈ {−1, 0, 1} are used. The literal Taylor head *H*<sub>*n*</sub> = 4<sup>*n*</sup>*T*<sub>2*n*</sub> is rounded half-up exactly, by the Fraction recurrence *H*<sub>*n*</sub> = 4*H*<sub>*n*−1</sub> + 2/(2*n* − 1) + 1/(2*n*). Restoring its tail with a separate enclosure reproduces every anchor increment. Head rounding differs from nearest rounding exactly at rows 0, 7 and 46. Row 1 is an exact tie, *H*<sub>1</sub> = 5/2, which is why the head needs exact rational rounding.

**π.** The two anchors are Machin's identity and the BBP sum. The literal BBP coefficients 4/(8*j* + 1) − 2/(8*j* + 4) − 1/(8*j* + 5) − 1/(8*j* + 6) are checked against the combined form for *j* < 2200. Both anchors certify every nearest integer for *n* ≤ 2144 and agree, with clearance ≥ 2<sup>−13</sup>. All 15 signed modes −7 … 7 are used. The exact BBP head *H*<sub>*n*</sub> = 16*H*<sub>*n*−1</sub> + *c*<sub>*n*</sub>, with its tail restored, reproduces every Machin increment. Head rounding and nearest rounding agree at every row, extending the D note's "no literal crossings through 512" to 2144.

The orbit points are enclosed to within 2<sup>−99</sup>·*N*. *W*<sub>*N*</sub> is then bracketed through the 2*N*η Lipschitz bound on the closed-arc minimum. That bound follows from moving interval endpoints by η.

| Constant | *N* | *W*<sub>*N*</sub> | *F*<sub>*N*</sub> | (*h*\*, *K*\*) | *F*/*N* |
|---|---:|---|---:|---|---:|
| ln 2 | 256 | [236, 237] | 247 | (−1, 1) | 0.964 |
| ln 2 | 512 | [485, 486] | 498 | (−1, 1) | 0.972 |
| ln 2 | 1024 | [987, 988] | 1009 | (1, 1) | 0.985 |
| ln 2 | 2048 | [1980, 1981] | 2009 | (1, 1) | 0.980 |
| π | 256 | [236, 237] | 248 | (−7, 1) | 0.968 |
| π | 512 | [483, 484] | 499 | (−7, 1) | 0.974 |
| π | 1024 | [979, 980] | 1013 | (−6, 1) | 0.989 |
| π | 2048 | [2012, 2013] | 2035 | (0, 1) | 0.993 |

At *N* = 2048 the *K* = 1 exception counts are *V*<sub>*h*</sub>(*N*, 1) = 1532, 1573, 1497 for ln 2 (*h* = −1, 0, 1). For π they range from 1907 to 1939 over the 15 modes. The longest constant-increment run through 2048 is 6 for ln 2 and 4 for π. Head-rounded increments give the same *F*<sub>*N*</sub> up to one unit. The shifted inequality `(U)` is verified on the literal data for every (*h*, *K*) (and the direct Theorem 1.1 run-to-arc inequality holds by the paper proof). The reverse hypothesis *W*<sub>*N*</sub> < *N*/(2*b*<sup>2</sup>) fails strictly (`2b^2 W_lo >= N`) at every measured *N*, so the literal data never enter the *o*(*N*) regime. The displayed *F*<sub>*N*</sub>/*N* column records floored three-decimal summaries (`0.964`–`0.993`). **These are finite measurements only.** They do not bound any limit.

### 3.2 What survives BA-294

**Paper proof + External input.**

1. **Transfer of the Phase 61 rate.** Theorem 1.2 gives *F*<sub>*N*</sub> ≥ (*W*<sub>*N*</sub> − 1)/2 for every *N* in bases 4 and 16. This holds for the nearest increments and, with the §1.4 constants, for the head-rounded increments. Phase 61 proves *W*<sub>*N*</sub>/(log *N*)<sup>2</sup> → ∞ for π and ln 2, conditional on Yu and Krisman. Hence the weighted run cost of the literal increments satisfies *F*<sub>*N*</sub>/(log *N*)<sup>2</sup> → ∞, under the same unrefereed External inputs. This is the prior guaranteed rate, transferred. It is not a faster rate.
2. **Quantified common-share criterion.** Every *V*<sub>*h*</sub>(*N*, *K*) is at least *V*<sub>*h*</sub>(*N*, 1). So if min over *h* of #{*i* < *N* : *d*<sub>*i*</sub> ≠ *h*} ≥ *εN* at the same *N*, then *F*<sub>*N*</sub> ≥ *εN*, and Theorem 1.3 gives

   ```math
   1-D_N\ \ge\ \min\Bigl(\frac{1}{2b^2},\ \frac{\varepsilon}{4}-\frac{3}{4N}\Bigr).
   ```

   Here 1/(2*b*<sup>2</sup>) = 1/32 for ln 2 and 1/512 for π. This is the D note's "positive common share ⇒ *D*<sup>−</sup> < 1", now with explicit constants and a single proof valid for both constants. Conversely, *D*<sup>−</sup> < 1 forces limsup *F*<sub>*N*</sub>/*N* > 0, so the run-weighted functional is the exact target. A single mode's density alone does not suffice, matching the brief.
3. **No new exception bound.** Theorem 1 holds for every real *x*. It applies equally to BA-294's fixed reduced-denominator substitutes, to BA-288's fixed total, and to the sparse witnesses of §1.5, which have *F*<sub>*N*</sub> = *o*(*N*). So C1 cannot separate the literal sequence from any substitute that shares BA-294's data. Any cofinal linear lower bound on the literal *F*<sub>*N*</sub> must move beyond BA-294's reduced-denominator data (for example via the unadjusted atanh anchor for ln 2 or unadjusted Machin clearance for π, though BA-294 does not assert these are the only possible inputs). The finite table says the literal sequences currently look generic. That is consistent with normality and proves nothing about it.

## 4. Reproduction

`scripts/phase64_w1_lp_ln2_pi_opus.py` uses only integers and `fractions.Fraction`. Its AST self-audit rejects 13 negative fixtures (true division, floats, complex, assert, eval, exec, forbidden imports and aliases) and exercises an explicit failure path under `-O`. Its sections check:

- **B:** exact rational orbits in even bases 2–10, with Theorem 1.1, 1.2 and 1.3, the group shift, fixed-point clearance, and the fast-versus-brute closed-arc minimum;
- **C:** the base-3 counterexample;
- **D:** the sparse witnesses and the lookahead counterexample;
- **E:** the C2 partitions, superadditivity and converse windows;
- **F:** the literal ln 2 and π anchors, heads, increments, run costs and *W*<sub>*N*</sub> brackets.

```sh
python -I -B scripts/phase64_w1_lp_ln2_pi_opus.py
python -I -B -O scripts/phase64_w1_lp_ln2_pi_opus.py
```

| Run | Exit | Stderr | Stdout (LF) SHA-256 |
|---|---:|---:|---|
| Windows CPython 3.13.13, `-I -B` (post-R1-LP infimum repair) | 0 | 0 B | `a928d433e220a86aacb10fdab0ebcd6c87f47fd38ff69e90b2350c48e8b81c28` |
| Windows CPython 3.13.13, `-I -B -O` (post-R1-LP infimum repair) | 0 | 0 B | same |

Windows stdout is identical across modes byte for byte. After the R1-LP infimum repair (`f_value` includes the `K -> ∞` limit `N`, giving exact `360` for both strict base-3 witnesses, and `section_f` enforces `2 b^2 Wlo >= N`), the LF-normalized script SHA-256 is `9b200ad3ffbfca4b8922f0db72fdcf1fab3fa5dcfe398fae5c11bd2e7d973fbe` (replayed on Hail in the final phase gate; pre-repair hashes recorded in `r1-lp-ln2-pi-review-sol.md`). The increment-stream hashes are:

| Stream | SHA-256 |
|---|---|
| ln 2 (nearest and head) | `d23e5227…c16559` |
| π (nearest and head) | `3e915824…0e0f17` |

Wall time is about 4 s.

## 5. Next mathematical decision

The cheapest kernel gain is C2 forward and converse (§2.2). It upgrades the Phase 61 π composition to a moving-window theorem for every fixed pair. Its unconditional Euler instance in all bases with *β* > 2*α* needs only the in-repo continued fraction for *e*. For the literal constants, the open target is a linear lower bound on *F*<sub>*N*</sub> on cofinal *N*. By §3.2 it is equivalent to *D*<sup>−</sup> < 1, and it needs the unadjusted anchor. The reformulation itself gives no route to it. Reopen only with an input that distinguishes ln 2 or π from BA-294's substitutes at the level of all modes simultaneously.
