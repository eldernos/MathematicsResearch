# Review · Anti-concentration from the inert/ramified descent

> Review of an earlier draft. The final proof files and decision ledger record which corrections and constants were adopted. Scratch tests in reviews are supplemental only. See [the decision ledger](../Claims.md).

> Internal AI review of an earlier draft. Later corrections, strengthened constants and final Hail evidence supersede preliminary observations. See [the decision ledger](../Claims.md).

**Reviewer:** Claude Opus 5.5 sub-agent, cross-model audit, 14 Dec 2026. This is not independent human peer review. It is a paper check only: no computation, Lean or literature search was done.
**Object:** the coordinator's deduction (stated in the task message) that applies the descent in `C/Inert.md` (section "Fixed multipliers") to the extreme discrepancy.
**Verdict:** **Valid**, given the `Inert.md` descent, which is itself only a self-reviewed paper proof. I found no error that changes the exponent. Two hypotheses need to be stated explicitly (§1). The thresholds have slack (§3). A much shorter argument gives the same exponent without the log factor and with explicit constants (§4). This review also suggests stronger statements (§5).

## 1. Statement as I verified it

Let *b* ≥ 2. Let *x* be irrational with *y* = *hx* + *c* = √*D*, where *h* is a nonzero integer, *c* is an integer and *D* is a positive nonsquare. Let *p* be a prime with *p* ∤ *b* and *v*<sub>*p*</sub>(*D*) = 2*a*<sub>0</sub> + 1. Put *a* = *a*<sub>0</sub> + *v*<sub>*p*</sub>(*b* − 1) and *d* = 2 + (*a* + 1)(*p* − 1). Then for all *N* ≥ *N*<sub>0</sub>,

```math
N\,(1 - D_N(x;b)) \;\ge\; c\, N^{1/d} (\log N)^{1 - 1/d},
```

with *c* > 0 depending on *b*, *h*, *c*, *D*, *p* and γ.

- **Required: *h*, *c* ∈ ℤ.** For a rational *c*, (*b* − 1)*c* need not be an integer, so *Y* would not be an integer series. Clearing a denominator *q* replaces *D* by *q*²*D* and raises *a*<sub>0</sub> by *v*<sub>*p*</sub>(*q*). State the integer normalization.
- **Quantifier.** Each step is a finite inequality at a fixed *N*: the carry window, the descent and the miss count. The result therefore holds for **every large *N***, which is stronger than a liminf along a subsequence. State it that way.
- **Scope.** The argument needs a prime *p* ∤ *b* that divides *D* to an odd power. It says nothing when every such prime divides *b*, for example √2 in base 2, or φ in bases 5 and 10. The bound is sublinear. It gives no *D*⁺ < 1 or *D*⁻ < 1. It does not exclude δ<sub>*k*/(*b*−1)</sub> as a limit measure, and it gives no fixed-digit recurrence.

## 2. Step-by-step check

| Step | Status | Notes |
|---|---|---|
| *Y* = *h*·*W* + (*b* − 1)*c*, where *W* is the balanced expansion of *z* = (*b* − 1)*x*, so *Y*(1/*b*)² = (*b* − 1)²*D* | ✓ | |*w*<sub>*j*</sub>| = |*b* e<sub>*j*−1</sub> − e<sub>*j*</sub>| < (*b* + 1)/2, so *Y* is bounded. *Y*<sub>0</sub> = *hN*<sub>0</sub> + (*b* − 1)*c*. The value of *h* does not enter *Y*(1/*b*)². |
| *a* = *a*<sub>0</sub> + *v*<sub>*p*</sub>(*b* − 1) and the formula for *d* | ✓ | *v*<sub>*p*</sub>((*b* − 1)²*D*) = 2*a* + 1. The formula can be improved (§5.3). |
| Carry: *U*<sub>*n*</sub> = −∑<sub>*h*≥1</sub> *b*<sup>−*h*</sup>[*z*<sup>*n*+*h*</sup>]*Y*² is an integer, and it is 0 when columns *n* + 1, …, *n* + *K* carry no convolution term | ✓ | This uses (*Y*² − *C*)(1/*b*) = 0 and \|[*z*<sup>*k*</sup>]*Y*²\| ≤ *B*²(*k* + 1). The tail is at most *B*²*b*<sup>−*K*</sup>(*N* + *K* + 2)*b*/(*b* − 1)², so *K* = log<sub>*b*</sub>*N* + log<sub>*b*</sub>(4*B*²) + 2 already suffices. The choice *K* = 3 log<sub>*b*</sub>*N* is harmless slack. |
| *U* has *O*(*L*²) occupied blocks | ✓ | The columns reach *N* + *K*, so count the blocks of *Y* through *N* + *K*: *L*′ ≤ *L* + *K*/*H* + 2. A sum of two blocks meets at most 2 blocks, and shifting back by at most *K* adds at most *K*/*H* + 2 blocks. Hence *v*<sub>0</sub> ≤ *L*′(*L*′ + 1)(3/γ + 2). The constant depends on γ but not on *N*. |
| Rescaling *z* → *z*/*b* modulo *p*<sup>*r*</sup> | ✓ | *p* ∤ *b*, and the supports are unchanged. |
| Sumset in blocks: blocks(*S* + *T*) ≤ 2·blocks(*S*)·blocks(*T*) | ✓ | So blocks(*A*<sup>*p*−2</sup>*V*) ≤ 2<sup>*p*−2</sup>*s*<sup>*p*−2</sup>*v*. Multiplying by *d* = 1 − *z* at most doubles a block count. |
| Frobenius contraction | ✓ | *A*<sup>*p*−2</sup>*V* ≡ *A*(*z*<sup>*p*</sup>)/(1 − *z*) mod *p*, so *H*<sub>*j*</sub> ≠ 0 ⇔ [*z*<sup>*pj*</sup>] ≠ 0. A length-*H* block pulls back under *j* ↦ *pj* to an interval of length at most *H*/*p* + 1, which meets at most 2 blocks, so blocks(*H*) ≤ 2·blocks(*A*<sup>*p*−2</sup>*V*). The gain of a factor *p* is lost, but the prefix still shrinks to *m* = ⌊(*n* + 1)/*p*⌋ − 1, as intended. For *p* = 2 the bound is blocks(*H*) ≤ 2*v*. |
| supp *A*′ ⊆ supp *A* | ✓ | Where *A*<sub>*j*</sub> ≡ 0 mod *p*<sup>*r*</sup>, *A*<sub>*j*</sub> ≡ 0 mod *p*, so (*dH*)<sub>*j*</sub> = 0. Zero representatives are needed, as `Inert.md` says. |
| *V*′ = (*V* − (2*A* − *dH*)*H*)/*p*² | ✓ | (*A* − *dH*)² = *D* + *d*(*V* − (2*A* − *dH*)*H*). Since *p*² divides both the left side and *D* (*r* ≥ 4) and *d* is a unit, the division is exact. supp(2*A* − *dH*) ⊆ supp *A*, so blocks(*V*′) ≤ *v* + 2*s*·blocks(*H*) = *O*<sub>*p*</sub>(*s*<sup>*p*−1</sup>*v*). |
| Final step modulo *p*² | ✓ | Every coefficient of *D*/*d* is nonzero, so every block of [0, *m*] is hit by (2*A* − *dH*)*H* or by *V*. Hence *N*/(*p*<sup>*a*+1</sup>*H*) − 1 ≤ 2*s*·blocks(*H*) + *v*<sub>*a*</sub> ≪ *L*<sup>2+(*a*+1)(*p*−1)</sup> = *L*<sup>*d*</sup>. |
| A majority of hits gives a consecutive pair, and then every hit has ‖(*b* − 1)*b*<sup>*j*</sup>*x*‖ ≤ *b*ℓ | ✓ | Hits > ⌈*N*/2⌉ already forces the pair, so the 2*N*/3 threshold has slack. For a pair *t*, *bt* in the arc, ‖(*b* − 1)*t*‖ ≤ ℓ. For any hit *u*, ‖(*b* − 1)*u*‖ ≤ ‖(*b* − 1)*t*‖ + (*b* − 1)‖*u* − *t*‖ ≤ *b*ℓ. |
| The next *H* corrections vanish | ✓ | Write e<sub>*j*</sub> for the signed rounding error of *b*<sup>*j*</sup>*z*. If *b*<sup>*H*</sup>\|e<sub>*j*</sub>\| < 1/2, then *w*<sub>*j*+1</sub> = ⋯ = *w*<sub>*j*+*H*</sub> = 0. With *H* = ⌊γ log<sub>*b*</sub>*N*⌋ and ℓ < *N*<sup>−2γ</sup>, *b*<sup>*H*</sup>·*b*ℓ < *bN*<sup>−γ</sup> < 1/2 once *N* > (2*b*)<sup>1/γ</sup>. The orbit has no ties because *z* is irrational. |
| *H* misses per occupied block, using alternate blocks | ✓ | Since *w*<sub>*i*</sub> ≠ 0, every index in [*i* − *H*, *i* − 1] is a miss. For *i* in block *k* ≥ 1, this window lies in blocks *k* − 1 and *k*, so the windows of every other occupied block are disjoint. Hence *m* ≥ *H*⌈(*L* − 1)/2⌉. The windows end at *i* − 1 ≤ *N* − 1, inside the counted range. |
| Reduction from *D*<sub>*N*</sub> | ✓ | For any η > 0 the supremum gives an arc (an interval, or the complement of one, which is an arc through 0) with *N*ℓ + *m* < *N*(1 − *D*<sub>*N*</sub>) + η*N*. Since η is arbitrary, *E* := *N*(1 − *D*<sub>*N*</sub>) ≥ *N*ℓ + *m*. |
| Combining the cases | ✓ | *E* ≥ min(*N*<sup>1−2γ</sup>, ⌊*N*/2⌋, *c*γ<sup>1−1/*d*</sup>*N*<sup>1/*d*</sup>(log *N*)<sup>1−1/*d*</sup>). With γ = (1 − 1/*d*)/4, the first term is *N*<sup>(1+1/*d*)/2</sup>, which is larger than the target because *d* ≥ 3. |

## 3. Constants and slack (no errors)

- **γ.** The exponent is the same for every γ ∈ (0, (1 − 1/*d*)/2). Since *m* ≫ *H*<sup>1−1/*d*</sup>*N*<sup>1/*d*</sup>, a larger γ only improves the constant. The threshold ℓ < *N*<sup>−γ</sup>/(2*b*) also works, which widens the range to γ < 1 − 1/*d*. The value (1 − 1/*d*)/4 is a safe but arbitrary choice.
- **3 log<sub>*b*</sub>*N*.** log<sub>*b*</sub>*N* + *O*(1) suffices. This only changes the factor 3/γ + 2 in *v*<sub>0</sub>.
- **2*N*/3.** A strict majority is enough.
- **The log factor is optimal for this method.** Let ℓ = *N*<sup>−θ</sup>. Then *E* ≥ max(*N*<sup>1−θ</sup>, *c*(θ log *N*)<sup>1−1/*d*</sup>*N*<sup>1/*d*</sup>). Any block length *H*′ ≤ log<sub>*b*</sub>(1/ℓ) − *O*(1) is allowed, and a longer *H*′ never hurts the carry count. The minimum over θ sits near θ = 1 − 1/*d* and has exactly the stated order. Changing *H* cannot improve the exponent. Only a better *d* can.

## 4. A shorter route with explicit constants

The block machinery is needed only for the (log *N*)<sup>1−1/*d*</sup> gain. For *i* ≥ 1 with *w*<sub>*i*</sub> ≠ 0, the index *i* − 1 is a miss whenever *H* ≥ 1, so *m* ≥ *W*(*N*) := #{1 ≤ *i* ≤ *N* : *w*<sub>*i*</sub> ≠ 0}. Here *H* ≥ 1 requires only *b*ℓ < 1/(2*b*), that is ℓ < 1/(2*b*²). Then

```math
N\,(1 - D_N(x;b)) \;\ge\; \min\left( \frac{N}{2b^2},\ \left\lfloor \frac{N}{2} \right\rfloor,\ W_{(b-1)x}(N) \right),
```

and the cardinality theorem of `Inert.md` applies to *W* directly. For example, with *x* = φ and *b* = 3, `Inert.md` already treats the balanced ternary corrections of 2φ = (*b* − 1)φ, with *Y* = *X* − 1 and *D* = 5. Its bound *N* ≤ *W*<sup>6</sup>/24 + *O*(*W*<sup>5</sup>) gives

```math
N\,(1 - D_N(\varphi;3)) \;\ge\; (24N)^{1/6} - O(1)
```

for all large *N*, with no unspecified constant. The block version gives the larger order *N*<sup>1/6</sup>(log *N*)<sup>5/6</sup>, but with an implied constant that nobody has computed. I recommend recording both: the explicit form as the headline instance, and the block form as the asymptotic statement.

## 5. Stronger statements

1. **Distance from fixed points.** The majority hypothesis is needed only to locate the point *k*/(*b* − 1). Suppose instead that ‖*b*<sup>*j*</sup>*x* − *k*/(*b* − 1)‖ < δ. Then ‖(*b* − 1)*b*<sup>*j*</sup>*x*‖ < (*b* − 1)δ, and the zero window follows. So for each *k* and each fixed θ > 0,

   ```math
   \#\left\{ j < N : \left\| b^j x - \frac{k}{b-1} \right\| \ge N^{-\theta} \right\} \;\gg_\theta\; N^{1/d} (\log N)^{1 - 1/d}
   ```

   with no majority assumption. For fixed δ < 1/(2*b*(*b* − 1)), the count is at least *W*(*N*). The *D*<sub>*N*</sub> bound is a corollary.

2. **Periodic orbits.** Let *O* be a periodic orbit of ×*b* of period *q*. If *b*<sup>*j*</sup>*x* is within δ of *O*, then ‖(*b*<sup>*q*</sup> − 1)*b*<sup>*j*</sup>*x*‖ ≤ (*b*<sup>*q*</sup> + 1)δ. The same proof, still in base *b*, applies to *Y* = *h*·*W*((*b*<sup>*q*</sup> − 1)*x*) + (*b*<sup>*q*</sup> − 1)*c*. It shows that the orbit spends at least *c*<sub>*q*</sub>*N*<sup>1/*d*<sub>*q*</sub></sup> times far from *O*, where *d*<sub>*q*</sub> = 2 + (*a*<sub>0</sub> + *v*<sub>*p*</sub>(*b*<sup>*q*</sup> − 1) + 1)(*p* − 1). The exponent gets worse when ord<sub>*p*</sub>(*b*) divides *q*. Unchecked beyond this sketch.

3. **A smaller *d*.** Dividing *Y* by its content *G* keeps it an integer series, with value (*b* − 1)*y*/*G*. So *a* can be lowered to *a*<sub>0</sub> + *v*<sub>*p*</sub>(*b* − 1) − *v*<sub>*p*</sub>(*G*). The content *G* is divisible by gcd(*h*, (*b* − 1)*c*), up to the content of *W*. For example, φ in base 3 has *Y* = 2*X* − 2, which reduces to `Inert.md`'s *X* − 1. Shifting the base point instead, *x*′ = *x* − *k*/(*b* − 1), gives no further uniform gain, because the worst case *k* = 1 brings back (*b* − 1)/gcd(*b* − 1, *h*). For √2 in base 3 this gives *d* = 4: an arc near 0 alone would give 3, but an arc near 1/2 forces 4. Whether a representation can avoid *v*<sub>*p*</sub>(*b* − 1) entirely is open.

4. **Examples.** φ in base *b* with 5 ∤ *b* and 5 ∤ *b* − 1: *d* = 6. √2 in base 3: *d* = 4. √2 in base 5: *v*<sub>2</sub>(4) = 2, so *d* = 5.

## 6. Prior art (not searched; check before any priority wording)

Bailey, Borwein, Crandall and Pomerance (2004) give power lower bounds *N*<sup>1/deg</sup> for the number of **nonzero ordinary digits** of algebraic numbers, in base 2. I recall a general-base extension by Adamczewski and Faverjon (2012), but I have not verified it. These arguments use nonnegative digits, which is exactly what a two-sided concentration near *k*/(*b* − 1) breaks. Bugeaud-type bounds from the subspace theorem for digit changes are only polylogarithmic, as far as I recall. A power-law lower bound for *N*(1 − *D*<sub>*N*</sub>) of quadratic irrationals therefore looks new to this reviewer, but that is not a literature verification.

## 7. Evidence label

The result is a **Paper proof** conditional on the `Inert.md` descent, itself a self-reviewed paper proof. It is not `Kernel-verified`. No finite certificate supports it. This audit is a cross-model review, not independent human peer review. It changes no benchmark status.
