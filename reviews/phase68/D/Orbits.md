# D · Orbit spread in ln 2 and π: what it forces, and what it cannot force

> Technical note. Use [Boundary](Boundary.md) for the corrected nonvanishing suffix condition, the scope of the prime obstruction and the stronger Cantor example. Earlier hashes refer to the preliminary code. See [the decision ledger](../Claims.md).

Phase 68 workstream D (D1, D2). Research sub-agent, 2026-12-13. Input pin `2637db3b8255e4ab45e32ef093d5310ae35d345d` (read-only `git show`). No repository edits. Exact code: [orbits.py](orbits.py).

## Summary

| ID | Result | Label | Changes a benchmark? |
|---|---|---|---|
| D-1 | For *y* = *u*·ln 2 + *v* or *u*·π + *v* (*u*, *v* rational, *u* ≠ 0), including *x* and 2*x*: the nonzero balanced-ternary digits of *y* occur in every late proportional window, and their prefix count divided by log *N* tends to infinity. The same holds for the base-3 "hits" ‖3ʲ*y*‖ ≥ 1/4. | Paper proof. It is a short corollary of the Phase 60/61 bridge (Kernel-verified composition, External input leaves). | No |
| D-2 | **Barrier.** Fix a base *b* ≥ 3 and a digit *d*. For almost every point *y* (Cantor measure) of the set of reals whose base-*b* digits avoid *d*, two things hold. Every rational-affine image of *y* satisfies the exact Lean predicate `SmoothBound`, and *y* has irrationality exponent ≤ 1 + log *b* / log(*b*−1). So every conclusion that GF-524, Phase 61 or D-1 derive from smooth-denominator approximation holds for *y*, yet the digit *d* never occurs. | Paper proof (complete below; elementary Borel–Cantelli) | No. This is a limitation result (objective 4). |
| D-3 | Any bounded multi-cut relation with coefficients summing to zero reduces to a lower bound on ‖*K*π‖ with *K* = Σ *c*ᵢ 16^(*n*ᵢ). True carries cancel modulo 1. | Paper proof (exact identity) | No |
| D-4 | **Denominator wall, r cuts.** For BBP heads, the reduced denominator of Σ *c*ᵢ *H*(*n*ᵢ) mod 1 is divisible by every prime *p* ≡ 1 (mod 4) with (8*n*_max + 6)/3 < *p* ≤ 8*n*_min + 1 and *p* ∤ *K*. With bounded *r* and \|*c*ᵢ\| and gap *g* = *n*_max − *n*_min ≤ 0.649·*n*_min, the denominator is at least exp((8/3 − o(1))·*n*_min − 4.11·*g*). The ln 2 Taylor heads have the analogue. | Paper proof plus Finite certificate (orbits.py check 4) | No |

**What this means for the actual constants.** The only new information about the actual ln 2 and π is D-1. It is a superlogarithmic, window-local count of *nonzero* balanced digits, so it is unsigned. It does not reach a specified digit. D-2 is the main mathematical content: it explains exactly why the D1 route stalls. The smooth-support inputs (Krisman, Yu), and any approximation exponent up to about 2.585 in base 3, are satisfied by uncountably many reals that never use trit 1. The same holds for reals whose double never uses trit 1, that is, reals missing an outer trit. Any proof of a named trit for ln 2 or π must therefore use information about the specific series that a typical Cantor point lacks. D-3 and D-4 show that bounded multi-cut BBP relations do not supply that information through small denominators.

## 0. Intake and external statuses

- Branch heads at intake: `research/phase-67-recurring-digits` = `2637db3b` (also on origin). `origin/main` = `0d3d79ae`. The branch `t3/second-reader-ringer-lambert-audit` contains `2637db3b`; it is the Lambert session's branch and was not read. Nothing after the pin was used.
- **GF-524** (`notes/phase60/w1-a-allradix-logpi-sol.md`): *Paper proof using External input*. For each *b* ≥ 2 and *x* ∈ {ln 2, π} (and their rational-affine classes), *N*(1 − *D_N*(*x*; *b*)) / (log *N*)² → +∞. The central lemma is waiting. Call *j* a hit if ‖*b*ʲ(*b*−1)*x*‖ ≥ 1/(*b*+1). For every ε > 0 there is a *C* such that every *p* ≥ 0 has a hit in [*p*, (1+ε)*p* + *C*]. This follows from `SmoothBound`.
- **Formal bridge** `NormalityChecker/Phase60AllRadixDiscrepancy.lean` defines `RadixApprox` and `SmoothBound`. `SmoothBound x` says: for every finite prime set *S* and every ε > 0, eventually in *q* with primeFactors(*q*) ⊆ *S*, every integer *M* satisfies *q*^(−1−ε) < \|*x* − *M*/*q*\|. Its main theorems are `radixHitWait_of_radixApprox`, `tendsto_radix_gap_of_smoothBound`, `tendsto_hitCount_div_log` and `tendsto_proportional_window_hits`, plus base-4 lag variants. The bridge itself contains no external axiom. It is conditional on `SmoothBound`/`LogSmoothBound`.
- **Phase 61 compositions** (`scripts/phase61_lean_compositions/`, receipt `notes/phase61/w1-f1-lean-compositions-sol.md`): **Kernel-verified** on Hail. The axiom reports are exactly `[propext, Classical.choice, Quot.sound]`, and `leanchecker` exits 0. They import Yu `PiPower.prime_support_bound` (repo `YinkaiYu/pi-base-b-irrationality-exponent` @ `96ae451c…`, Lean 4.36.0) and Krisman `MuBLog.theoremB` (repo `telaviv/log-base-b-irrationality-exponent` @ `7c531763…`, Lean 4.34.1). I did **not** replay these here; the status is taken from the pinned receipt.
- **Mathematical status of the leaves:** *External input*. These are Hexagon preprints (Krisman 2612.00426 v1, Theorem 1.2; Yu 2612.00356 v3, Theorems 1.1–1.2), formalized by their authors in Lean at the stated pins. I know of no independent human peer review. I did not recheck the version history online this session. Cross-model review is internal AI review, not independent human review.

## 1. D-1: nonzero balanced digits of ln 2 and π (unsigned)

**Notation.** *R*ⱼ = ⌊3ʲ*y* + 1/2⌋, *e*ⱼ = 3ʲ*y* − *R*ⱼ, *w*ⱼ₊₁ = *R*ⱼ₊₁ − 3*R*ⱼ ∈ {−1, 0, 1}, and *W*(*N*) = Σ_{j<N} \|*w*ⱼ₊₁\|. These *w* are the balanced-ternary digits of *y*. Let A(*y*) = { *j* ≥ 0 : ‖3ʲ*y*‖ ≥ 1/4 }.

**Theorem D-1.** Let *y* = *u*·ln 2 + *v* or *u*·π + *v* with *u*, *v* ∈ ℚ and *u* ≠ 0. This includes *y* = *x* and *y* = 2*x* for *x* ∈ {ln 2, π}. Then:

1. For every ε > 0 there is a *C* such that, for **every** *p* ≥ 0, A(*y*) ∩ [*p*, (1+ε)*p* + *C*] ≠ ∅.
2. #(A(*y*) ∩ [0, *N*)) / log *N* → ∞. For every fixed η > 0 and *m* ∈ ℕ, the window [*T*, (1+η)*T*] contains at least *m* elements of A(*y*) for all large *T*.
3. If *j* ∈ A(*y*), then *w*ⱼ₊₁ ≠ 0. Hence *W*(*N*)/log *N* → ∞, and the nonzero balanced digits diverge in every proportional window.

*Proof.* For (1) and (2), apply the GF-524 bridge with *b* = 3 to *x*′ = *y*/2, which lies in the same affine class, so (*b*−1)*x*′ = *y* and the hit threshold is 1/(*b*+1) = 1/4. The bridge gives `RadixApprox` from `SmoothBound`, the waits from `radixHitWait_of_radixApprox`, and the counts from `tendsto_hitCount_div_log` and `tendsto_proportional_window_hits`.

For (3), \|*e*ⱼ\| = ‖3ʲ*y*‖ ≥ 1/4 gives \|3*e*ⱼ\| ≥ 3/4. Since *w*ⱼ₊₁ = 3*e*ⱼ − *e*ⱼ₊₁ and \|*e*ⱼ₊₁\| ≤ 1/2, we get \|*w*ⱼ₊₁\| ≥ 1/4 > 0. For irrational *y* there are no ties. ∎ (orbits.py check 1 verifies this exactly on 7,470 rational cases with ties excluded, including \|*w*\| ≤ 1.)

**The brief's discrepancy transfer was checked and is valid, but it is not needed.** Suppose *w*ⱼ₊₁ = … = *w*ⱼ₊ₕ = 0. Then *e*ⱼ₊ₕ = 3ʰ*e*ⱼ, so ‖3ʲ*y*‖ ≤ 3^(−h)/2 (closed arc). Any other start *j* < *N* has a nonzero *w*ᵢ with *j* < *i* ≤ *j* + *h*. Indices *i* ≤ *N* contribute at most *h*·*W*(*N*) starts. Indices *N* < *i* < *N* + *h* contribute only starts in [*N* + 1 − *h*, *N* − 1], at most *h* − 1 of them *in union*. So

  *N*_bad ≤ *h*·*W*(*N*) + *h* − 1.

Take the complement interval (3^(−h)/2, 1 − 3^(−h)/2) and approximate it by half-open intervals from inside (finitely many points). This gives *N*(1 − *D_N*) ≤ *N*·3^(−h) + *h*·*W*(*N*) + *h*. With *h* = ⌈log₃ *N*⌉, the Phase 61 limit gives *W*(*N*)/log *N* → ∞. orbits.py check 2 verifies the counting bound and the arc claim on 68,770 cases. The direct route above is stronger, because it also gives the window-local conclusion.

**Prior art / novelty.** The repository already has superlogarithmic digit-change counts (GF-441 and the source papers) and the hit counts themselves (GF-524). The only new link in D-1 is the one-line implication (3). Treat D-1 as a corollary restatement, not a new family.

**With S2 (supplied; verification belongs to C/V).** *V*₀,ₙ(*y*) ≥ *W*(*N*)/√2 − (1/√2 − 1/2) gives *V*/log *N* → ∞. Under eventual omission of trit 1 in *y* after a cut *A*, \|*S*₀,ₙ\| ≥ *V*₀,ₙ − 2*V*₀,ₐ. So the signed sum would also be ω(log *N*). The sufficient test from the brief is therefore exactly correct: if \|*S*₀,ₙ(*y*)\| = O(log *N*) along one unbounded subsequence, then trit 1 recurs in *y*. **That estimate is not available.** D-2 shows it cannot come from the same inputs.

### S(y) versus S(2y) (checked exactly, orbits.py check 3)

- The sign of sin(π3ʲ*y*) is the parity of ⌊3ʲ*y*⌋. A flip between *j* and *j* + 1 happens exactly when *d*ⱼ₊₁(*y*) = 1, the **middle trit of y**.
- The sign of sin(2π3ʲ*y*) is the parity of ⌊3ʲ·2*y*⌋. A flip happens exactly when *d*ⱼ₊₁(2*y*) = 1. Trit 1 eventually absent from 2*y* ⟺ the tail of *y* uses only {0, 1} or only {1, 2}. So recurrence of trit 1 in 2*y* ⟺ **both outer trits of y** recur. This is the same equivalence as for *e* and 2*e*.
- *B*(*y*) = Σ sin²(π3ʲ*y*) = (*N* − Σ cos(2π3ʲ*y*))/2 is an affine function of the real part of the exponential sum for **2y**. The quadratic test √2·*B* − \|*S*\| therefore mixes the cosine sum of 2*y* with the sine sum of *y*. An estimate for Re Σ e(3ʲ·2*y*) does not give *S*(*y*) without a separate argument for the imaginary part at *y* itself.
- D-1 applies to *y* and to 2*y* separately. In GF-524's own normalization, the hit for *x* at base 3 is ‖3ʲ·2*x*‖ ≥ 1/4. That is a statement about 2*x*, not about *x*.

## 2. D-2: smooth-support approximation cannot force any specified digit

**Theorem D-2.** Fix *b* ≥ 3 and *d* ∈ {0, …, *b*−1}. Let K = { Σ_{i≥1} *a*ᵢ*b*^(−i) : *a*ᵢ ≠ *d* }, and let μ be the Bernoulli measure with uniform weights on the *b* − 1 allowed digits. Put δ = log(*b*−1)/log *b* > 0. For μ-almost every *y* ∈ K:

- (a) `SmoothBound`(*uy* + *v*) holds for every *u* ∈ ℚ∖{0} and *v* ∈ ℚ, in exactly the Lean sense.
- (b) \|*y* − *M*/*q*\| ≥ *q*^(−1−1/δ−ε) for all large *q* and all *M*, for every ε > 0. That is, the irrationality exponent is ≤ 1 + 1/δ. For *b* = 3 this is 1 + log 3/log 2 ≈ 2.585, below the known bound 3.5745… for ln 2.
- (c) *y* is irrational, and its base-*b* expansion never uses the digit *d*.

Consequently, every conclusion derived from smooth-support approximation of a rational-affine class also holds for such *y*. This covers the GF-524 waits, the Phase 60 all-radix discrepancy gap, the proportional-window hit counts and D-1(1–3), along with *V*/log *N* → ∞ under S2. Yet *y* omits *d* entirely.

**Corollaries for the targets** (*b* = 3):
- (i) Take *d* = 1 and *x* = *y*. Middle-trit recurrence for ln 2 or π cannot be deduced from `SmoothBound` of the affine class.
- (ii) Take *d* = 2, so *y* uses digits {0, 1}, and put *x* = *y*. Then 2*x* has digits in {0, 2}. Recurrence of trit 1 in 2*x*, which is equivalent to both outer trits of *x*, cannot be deduced either. The affine class of *x* is unchanged by the doubling.

This holds for every base *b* ≥ 3 and every digit. In base 2, omitting a digit gives a rational number, so the barrier is specific to *b* ≥ 3.

*Proof.* **Mass bound.** Let *I* be an interval with *b*^(−k−1) < \|*I*\| ≤ *b*^(−k). It meets at most two level-*k* *b*-adic intervals, each of μ-mass at most (*b*−1)^(−k). So μ(*I*) ≤ 2(*b*·\|*I*\|)^δ.

**One denominator.** Fix *u* = *A*/*D* ≠ 0, *v*, a prime set *S* and ε > 0. For *q* ≥ 1, the bad set is the union over *M* of the balls of radius ρ = *q*^(−1−ε)/\|*u*\| around (*M*/*q* − *v*)/*u*. The centres are spaced σ = 1/(\|*u*\|*q*) apart, and 2ρ < σ for large *q*. Choose *k* with *b*^(−k) ≤ σ < *b*^(−k+1). Each of the at most (*b*−1)^*k* level-*k* basic intervals of positive mass has length ≤ σ, so it meets at most two balls. Hence

  μ(bad) ≤ 2·(*b*−1)^*k*·2(2*b*ρ)^δ ≤ 4(*b*/σ)^δ(2*b*ρ)^δ = 4(2*b*²·*q*^(−ε))^δ.

**Sum over denominators.** The number of *S*-smooth *q* < 2^(m+1) is at most (*m* + 1)^|S|. So Σ over *S*-smooth *q* of *q*^(−εδ) ≤ Σ_m (*m* + 1)^|S|·2^(−mεδ) < ∞. By Borel–Cantelli, for μ-a.e. *y* only finitely many pairs (*q*, *M*) have \|*uy* + *v* − *M*/*q*\| < *q*^(−1−ε), with ≤ allowed in the bad set. So eventually the Lean inequality *q*^(−1−ε) < \|…\| holds for all *M*.

**Countable union.** Range over *u*, *v* ∈ ℚ, finite *S* and ε = 1/*n*. Monotonicity in ε covers real ε.

**Part (b).** Use the same count without the smoothness restriction. Each *q* contributes ≤ 4(2*b*²·*q*^(1−(1+1/δ+ε)))^δ ≍ *q*^(−1−εδ), which is summable.

**Part (c).** μ has no atoms, so μ-a.e. *y* is irrational and has a unique expansion with digits ≠ *d*. ∎

**Literature.** The stronger a.e. statement (exponent 2, "not very well approximable") for the middle-third Cantor measure is due to B. Weiss (2001). Einsiedler–Fishman–Shapira (GAFA 2011) proved it for broader fractal measures. These are cited from memory and their statements were not rechecked this session; D-2 does not depend on them. Levesley–Salp–Velani (Math. Ann. 2007) treat approximation by *b*-adic rationals on Cantor sets, a different question. The elementary Borel–Cantelli argument is standard. **No priority is claimed for the measure theory.** The new content is the application to the Phase 60/61 interface and the D1 programme.

**What a valid proof must use instead.** It needs a property of ln 2 or π that μ-a.e. Cantor points fail. Examples are structured heads (Taylor or BBP), algebraic relations between cuts, or a quantitative independence between scales. Irrationality-exponent-type input of any strength ≥ 1 + 1/δ is excluded. Smooth-support exponent 1 is excluded. So is every deterministic consequence of the two combined, including all unsigned support and discrepancy lower bounds of the D-1 type. This is the precise sense in which "unsigned → signed" cannot be strengthened from these inputs. The signed sum needs new arithmetic.

**Adversarial checks** (brief §11.3). The {0, 2}-supported image of a binary normal sequence is μ-typical in K for *d* = 1, so it is covered by D-2. The alternating 02 orbit is rational (1/4) and violates `SmoothBound`, so it is not a counterexample. D-2 involves no Phase 67 separated-window construction; it is a single global irrational.

## 3. D-3 and D-4: multi-cut relations, true carries and the denominator wall

**D-3 (reduction, exact).** Put yᵢ = {16^(nᵢ)·x} and let *c*ᵢ ∈ ℤ with Σ *c*ᵢ = 0. Then Σ *c*ᵢ*y*ᵢ = *K*·*x* − Σ *c*ᵢ⌊16^(nᵢ)·x⌋ ≡ *K*·*x* (mod 1), where *K* = Σ *c*ᵢ16^(nᵢ). The true carries ⌊·⌋ are integers and vanish modulo 1. They affect only which lift is taken, never the residue.

Suppose every ‖*y*ᵢ − *y*₁‖ < δ/‖*c*‖₁. Lift each difference to *t*ᵢ with \|*t*ᵢ\| < δ/‖*c*‖₁. Since Σ *c*ᵢ = 0, Σ *c*ᵢ*t*ᵢ ≡ *Kx* (mod 1), so ‖*Kx*‖ < δ. Hence a uniform lower bound ‖*Kx*‖ ≥ δ on a family of *K* forces some pair with separation ≥ δ/(2‖*c*‖₁). This turns any bounded r-cut method into a lower bound on ‖*Kx*‖ for *K* in a sparse integer family.

If *K* = 0 (possible when ‖*c*‖∞ ≥ 16, e.g. *c* = (16, −1) at cuts (*a*, *a*+1)), the relation holds for every *x* and carries no information. To get many disjoint pairs, use disjoint cut tuples. Each tuple yields one separated pair, so the pair count is at most the number of tuples, with no endpoint reuse.

**D-4 (wall for BBP heads).** Let *H*(*n*) = Σ_{k≤n} 16^(n−k)·(4/(8k+1) − 2/(8k+4) − 1/(8k+5) − 1/(8k+6)). Then 16ⁿπ = *H*(*n*) + τₙ with 0 < τₙ < 1/(64(*n*+1)²) (Phase 59). Fix *n*₁ < … < *n*ᵣ and *c*ᵢ, write *n* = *n*₁, *n*_max = *n*ᵣ, and set *K*′ = *K*/16ⁿ ∈ ℤ.

**Claim.** Let *p* be a prime with *p* ≡ 1 (mod 4), (8*n*_max + 6)/3 < *p* ≤ 8*n* + 1 and *p* ∤ *K*′. Then *p* divides the reduced denominator of Σ *c*ᵢ*H*(*n*ᵢ) mod 1.

*Proof.* Among the moduli 8*k* + 1, 8*k* + 5, 2*k* + 1 and 4*k* + 3 for *k* ≤ *n*_max (the odd parts of the BBP denominators), *p* divides exactly one. That one is *p* = 8*k* + 1 or 8*k* + 5 with *k* ≤ *n*. The reasons:
- 3*p* > 8*n*_max + 6.
- *p* > 2*n*_max + 1.
- An odd multiple of *p* below 3*p* is *p* itself, and *p* ≢ 3 (mod 4).

For this *k* ≤ *n*₁, every cut contributes. The coefficient is Σ *c*ᵢ16^(nᵢ−k)·(4 or −1) = 16^(−k)·*K*·(4 or −1), which is a *p*-adic unit. All other terms are *p*-integral, so *p* survives in the denominator. ∎

**Size.** The product of primes ≡ 1 (mod 4) in the window is exp((1 + o(1))·(4*n* − (4/3)*n*_max)) by the prime number theorem in progressions. Primes dividing *K*′ remove at most \|*K*′\| ≤ *r*·max\|*c*ᵢ\|·16^g, where *g* = *n*_max − *n*. With *r* and the coefficients bounded, the forced part of the denominator is ≥ exp((8/3 − o(1))·*n* − (4/3 + ln 16)·*g*). This is exponentially large while *g* < 0.649·*n*.

**Finite certificate** (orbits.py check 4). The exact reduced denominators were computed for 7 tuples, with *r* ∈ {2, 3, 4} and cuts from 20 to 52. Every predicted prime divides the denominator. Forced parts range from 62 to 133 bits, and denominators from 185 to 448 bits. The tuple (36, 52), *c* = (1, −1) shows *K* removing a prime: 257 \| 16¹⁶ − 1. That is why the claim needs *p* ∤ *K*.

**ln 2 analogue.** For the binary Taylor heads *H*ᵢ = Σ_{k≤i} 2^(i−k)/*k*, a prime *p* ∈ (*i*_max/2, *i*_min] with *p* ∤ *K*′ divides the denominator by the same argument. The wall persists for *g* < (1 + 2 ln 2)^(−1)·*i*_min ≈ 0.42·*i*_min. This was not certified numerically.

**Interpretation.** On one proportional family of scales, no nontrivial bounded-coefficient relation of any fixed length reduces the main term to a small-denominator rational. The two-cut obstruction (Phase 67 LP report) is the case *r* = 2. Common padding (Phase 59 grid guards) does not change *K*′'s prime support in the window, so the obstruction survives it.

Escaping the wall needs one of two things:
- (a) Gaps *g* ≫ *n*. Then the cuts lie on different scales, and the separated pairs are not on one family of scales; this is useless for D⁻ < 1 on prefixes.
- (b) Coefficients of size ≳ exp(*c*·*n*). Then *K* can absorb the window primes, but D-3 gives separation δ/‖*c*‖₁ → 0 exponentially fast.

This is a limitation of the *small-denominator mechanism*. It does **not** show that ‖*K*π‖ is small. D⁻₁₆(π) < 1 and D⁻₄(ln 2) < 1 on unbounded prefixes remain **Open**.

## 4. Verification

The [final transcript](../Verification/run1.log) contains source and output hashes. The coordinator replaced the sieve square-root cutoff by integer square root and preserved the exact orbit checks. The earlier claim of typicality for any binary-normal coding must be restricted to almost every coding. The updated conclusions are in [Boundary](Boundary.md).
