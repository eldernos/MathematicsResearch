# Phase 85 C · One labelling for ln 3, ln 2 and π

*Package C, fresh builder after a quota-exhausted first attempt that left no edits. Base `8d5b57da3aa7974f25e251d97ed7a20e8e8a466d`. Written with AI assistance (Anthropic Sonnet). The law and the marginal proof of §§1–4 were derived first from [AGENTS.md](../../../AGENTS.md), [the dispatch](../../../docs/phase85-dispatch.md), [C1–2](../../../docs/phase85-common-series.md), [the Phase 81 law](../../phase81/Partitions/README.md#1-definitions-and-quantifier-order) and [LS-42](../../phase84/Transfer/README.md). Only afterwards were [D's schedule](../Mixed/README.md), [A](../Efficient/README.md), [the A review](../../../reviews/phase85/A-complexity.md) and [the blind D review](../../../reviews/phase85/D-independent.md) read, and §6 records every comparison. Cross-model review is not independent human peer review. Finite checks establish finite statements only. No benchmark status changes. Nothing here bears on the digits of the unchanged numbers ln 3, ln 2 and π.*

[Checker](checker.py) · [Expected output](expected_output.txt) · [LS-39](../../phase84/Computable/README.md) · [LS-42](../../phase84/Transfer/README.md) · [Phase 81 law](../../phase81/Partitions/README.md)

## 0. Verdicts

| # | Claim | Verdict | Evidence | § |
| --- | --- | --- | --- | --- |
| C1 | One law, one schedule, one event: a single random partition λ of the odd integers (index shells [*N*,3*N*), *N* = 3<sup>*r*</sup>) with infinite classes of uniform density zero, serving *q* = 2, 3, 5 and any finite or countable family of integer ratios. | **Proved** (deterministic structure) | Paper proof (Phase 81 Thm 2.1) + Finite certificate | [1](#1-the-common-law) |
| C2 | Moving-block lemma, real frequencies, all integer bases, explicit constants uniform in the scale factor β = *q*<sup>*s*</sup>/*N* ∈ (1/*q*,1]. This is the premise D calls (H<sub>C,ℝ</sub>), (H<sub>C,ℤ</sub>). | **Proved** | Paper proof | [3](#3-the-moving-block-lemma) |
| C3 | Simultaneous marginal theorem: on one probability-one event, for each of the three series, every bounded nonconstant integer pattern chosen after the outcome (so every nonempty proper union, with separate patterns per series) and every background *y* ∈ *C*∪{0} gives an absolutely normal number. The signed Machin pair is kept whole. | **Proved** | Paper proof, External inputs (Azuma–Hoeffding, Weyl) | [4](#4-the-simultaneous-marginal-theorem) |
| C4 | Any prescribed finite family of distinct integer ratios; countable family on one law (zero background with *K*<sub>*r*</sub> = o(*r*); compact background by a diagonal schedule). | **Proved** | Paper proof | [4.4](#44-finite-and-countable-families) |
| C5 | Rational and polynomial images of each series separately, on the same event. | Paper proof **by transfer of LS-42 §§4–6**: only the displayed inequalities of §5 change. The descent is not re-derived here. | Paper proof | [5](#5-nonlinear-and-rational-images-per-series) |
| C6 | Joint distributions of the three series for one labelling. | **Not proved here.** Marginal normality does not give it (§5.3). D owns it. C supplies the pinned premise of §3. | Open in C, Paper proof in D | [5.3](#53-joint-distributions), [6](#6-comparison-with-d-and-the-interface) |
| C7 | Computable common partition, zero background. (a) Exhaustive LS-39 search on the combined list. (b) The potential selector of A/D §6 on the **same** list. | (a) Paper proof, cost exp(Θ(*m* log log *m*)). (b) Paper proof under A's potential argument, cost *m*<sup>7+o(1)</sup> by the author's count, **bit-cost review pending**. A's own list does **not** cover *q* = 2, 5 and D's list does. A, D and C selectors choose different partitions. | Paper proof + Finite certificate | [7](#7-computable-common-construction) |
| C8 | Normality of unchanged ln 3, ln 2, π; algebraic independence of the endpoints; thinness (the all-thin problem, [BA-335](../../../docs/barriers.md#ba-335)); uniform rates over bases or patterns. | **Open / not claimed.** | | [8](#8-limits-and-first-open-steps) |

## 1. The common law

**Weights.** For odd *m* put

~~~math
a_{2,m}=\frac{2}{m2^m},\quad a_{3,m}=\frac{2}{m3^m},\quad
a_{5,m}=(-1)^{(m-1)/2}\Bigl(\frac{16}{m5^m}-\frac{4}{m239^m}\Bigr).
~~~

The sums are ln 3, ln 2 and π ([LS-42 §1](../../phase84/Transfer/README.md#1-weights-and-shell-law); the checker recomputes them to 10<sup>−79</sup> against an independent π = 4(arctan ½ + arctan ⅓)). Write *a*<sub>*q,m*</sub> = *c*<sub>*q*</sub>σ<sub>*m*</sub>(1−ρ<sub>*m*</sub>)/(*mq*<sup>*m*</sup>) with (*c*,σ,ρ) = (2,1,0) for *q* = 2, 3 and (16, (−1)<sup>(*m*−1)/2</sup>, (5/239)<sup>*m*</sup>/4) for *q* = 5. Then |*a*<sub>*q,m*</sub>| ≤ *c*/(*mq*<sup>*m*</sup>) and, with *T*<sub>*q*</sub> = *c*/(*q*−1),

~~~math
\sum_{m>t}|a_{q,m}|\le T_q\,\frac{q^{-t}}{t+1}\qquad(t\ge0).\tag{1.1}
~~~

The Machin pair carries one label at each index. For *q* = 5 the magnitude ratio |*a*<sub>*m*−2</sub>/*a*<sub>*m*</sub>| lies in [(127/128)·25*m*/(*m*−2), 25*m*/(*m*−2)] and exceeds 25 (checked exactly for odd *m* ≤ 301).

**Law.** Fix a compact *C* ⊂ ℝ of upper box dimension 0, *C*<sub>0</sub> = *C*∪{0}, and for *r* ≥ 1 let *N* = 3<sup>*r*</sup>, *H*<sub>*r*</sub> = ln(least size of a 5<sup>−4*N*</sup>-net of *C*<sub>0</sub> by points of *C*<sub>0</sub>) = o(*N*). Choose nondecreasing integers *K*<sub>*r*</sub> → ∞ with

~~~math
K_r\le r/6\ \text{eventually},\qquad K_r\,(H_r+r+1)=o(N).\tag{S$_C$}
~~~

For *C* = {0} take *K*<sub>*r*</sub> = max(3, ⌊*r*<sup>1/3</sup>⌋). In general take the integer part of the tail infimum of min(*j*/6, √(3<sup>*j*</sup>/(*H*<sub>*j*</sub>+*j*+1))) over *j* ≥ *r*, raised to 3. Put *w*<sub>*r*</sub> = max(1, ⌊*K*<sub>*r*</sub>/3⌋), *Q*<sub>*r*</sub> = ⌊*N*/*w*<sub>*r*</sub>⌋, *s*<sub>*r*</sub> = *N* − *Q*<sub>*r*</sub>*w*<sub>*r*</sub> < *w*<sub>*r*</sub> and *E*<sub>*r*</sub> = 3*N* − 2*s*<sub>*r*</sub>. Shell *r* is the *N* odd integers *N*+2*k*, 0 ≤ *k* < *N*, of [*N*,3*N*). It consists of *Q*<sub>*r*</sub> consecutive full blocks of *w*<sub>*r*</sub> slots and a remainder from *E*<sub>*r*</sub>. On the product space of independent uniform bijections of {0,…,*w*<sub>*r*</sub>−1} onto each full block put λ(*m*) = the preimage label of *m*, λ(1) = 0, and label the remainder slot *E*<sub>*r*</sub>+2*k* by *k*. **This single λ is used for all sources.** It is exactly the [Phase 81 law](../../phase81/Partitions/README.md#1-definitions-and-quantifier-order) with the schedule (S<sub>*C*</sub>).

**What (S<sub>*C*</sub>) buys.** For *q* ≤ 5, *K* ≤ *r*/6 gives *q*<sup>4*K*</sup> ≤ 5<sup>2*r*/3</sup> < 3<sup>*r*</sup>, i.e. *q*<sup>2*K*</sup> ≤ √*N*. For a finite family with maximum *Q* the condition is *K*<sub>*r*</sub> ≤ *r* ln 3/(4 ln *Q*), which any *K*<sub>*r*</sub> = o(*r*) meets eventually. For the cube-root schedule the checker finds *K* ≤ *r*/6 from *r* = 18, *q*<sup>4*K*</sup> ≤ *N* from *r* = 8, 12, 18 (*q* = 2, 3, 5) and ⌊log<sub>*q*</sub> *N*⌋ ≥ *K* + 2*w* from *r* = 4, 5, 8, all verified to *r* = 3000. The first stage with a nontrivial permutation is *r* = 216 (*w* = 2).

**Theorem 1.1** (deterministic; Paper proof by [Phase 81 Thm 2.1](../../phase81/Partitions/README.md#2-b1-partition-structure-and-the-common-count), which uses only that *w*<sub>*r*</sub> is nondecreasing and unbounded). For every outcome the sets *D*<sub>*i*</sub> = λ<sup>−1</sup>(*i*) partition the odd integers; label *i* occurs once in each full block of every shell with *w*<sub>*r*</sub> > *i*, so each *D*<sub>*i*</sub> is infinite; for 3<sup>*r*</sup> ≤ *X* < 3<sup>*r*+1</sup> and *t*<sub>0</sub> = ⌊*r*/2⌋, sup<sub>*i*</sub> #(*D*<sub>*i*</sub>∩[1,*X*]) ≤ 1 + *r* + (3<sup>*t*₀+1</sup>−3)/2 + (3<sup>*r*+1</sup>−3<sup>*t*₀+1</sup>)/(2*w*<sub>*t*₀+1</sub>), so every class has density zero uniformly in *i*; every index below 3*N* has a label < *w*<sub>*r*</sub>. For the cube-root schedule each fixed class has Θ(*X*/(log *X*)<sup>1/3</sup>) elements. The classes are **not thin** (the method forces ≥ *X*/log *X* per class), so the original all-thin target is untouched.

The checker verifies the count chain for *r* ≤ 150, and on shells *r* ≤ 5 with artificial widths 2 and 3 that the labels cover the odd integers once and every full block carries each label once.

**Why LS-42 cannot be reused unaltered.** LS-42 uses the shell [*q*<sup>*r*</sup>, *q*<sup>*r*+1</sup>) for the index of the series with radix *q*. Index 100 lies in [64,128), [81,243) and [25,125) for *q* = 2, 3, 5, so the three block laws interleave and there is no common permutation. With one index shell and radix-dependent observation windows a source of radix *q* sees the **same** blocks, and only its clock changes (§2).

## 2. Observations, cuts and the scale factor β

Fix *q* ∈ {2,3,5}, an integer base *b* ≥ 2 and α = log<sub>*q*</sub> *b* > 0 (α ≥ log<sub>5</sub> 2 ≈ 0.431 < ½, so A's "α > ½" and its stride 8*K* do not apply; see §7). In shell *r* the observations are the integers *n* ≥ 0 with *N* ≤ *x* = α*n* < 3*N*; there are at most 2*N*/α + 1. Put

~~~math
s=\lfloor\log_q N\rfloor,\quad \beta=\frac{q^s}{N},\quad B_n=2\Bigl\lfloor\frac{x-s}{2}\Bigr\rfloor,\quad
\theta_n=x-s-B_n\in[0,2),\quad l_n=B_n-2K,\ u_n=B_n+K .
~~~

Cuts are computed exactly: *B*<sub>*n*</sub> is the largest even *B* with *q*<sup>*s*+*B*</sup> ≤ *b*<sup>*n*</sup>, and *N* ≤ *x* < 3*N* is *q*<sup>*N*</sup> ≤ *b*<sup>*n*</sup> < *q*<sup>3*N*</sup>. Call *n* **retained** if *l*<sub>*n*</sub> ≥ *N* and *u*<sub>*n*</sub> < *E*<sub>*r*</sub>. Let *v* = *x*/*N* ∈ [1,3) and *v*<sub>*n*</sub> its value at *n*.

**Lemma 2.1** (*Paper proof*; Finite certificate in the checker). Assume *K* ≥ 3 and *K* ≤ *r*/6 (so *q*<sup>2*K*</sup> ≤ √*N*, *s* ≥ *K* + 2*w* eventually).

1. *Scale.* *q*<sup>*s*</sup> ≤ *N* < *q*<sup>*s*+1</sup>, so 1/*q* < β ≤ 1, with β = 1 exactly when *q* = 3. The checker verifies this exactly for 1 ≤ *r* ≤ 3000. β is as close to 1/*q* as *q*β − 1 = 0.0008 (*q* = 2, *r* = 2966) and 0.0007 (*q* = 5, *r* = 1903). For *x* = *s* + θ + *B* and *m* = *B* − (2*i*+1) one has *q*<sup>*x*−*m*</sup> = β*N* *q*<sup>θ+1+2*i*</sup>. At *b* = *q* this is the exact integer identity *q*<sup>*n*−*m*</sup> = *q*<sup>*s*</sup>*q*<sup>θ+2*i*+1</sup>, checked at *r* = 7, 9, 12. The LS-42 convention β = 1 is false for *q* = 2, 5.
2. *Parity and edges.* *N* is odd for every shell, so every shell starts at an odd index and there is **no parity shift** between shells. *l*<sub>*n*</sub> and *B*<sub>*n*</sub> are even, so (*l*<sub>*n*</sub>+1−*N*)/2 is an integer slot coordinate. Non-retained starts satisfy *x* < *N* + *s* + 2*K* + 2 (lower edge) or, only if *s* < *K* + 2*s*<sub>*r*</sub>, the upper-edge condition. Since *B*<sub>*n*</sub> ≤ *x* − *s* < 3*N* − *s*, *s* ≥ *K* + 2*w* gives *u*<sub>*n*</sub> < 3*N* − 2*w* < *E*<sub>*r*</sub>, so **no upper-edge rejection**. The number of lower rejections is at most (*s*+2*K*+2)/α + 1 = O<sub>*q,b*</sub>(*r*).
3. *Incomplete end.* A retained window lies below the remainder, since *u*<sub>*n*</sub> < *E*<sub>*r*</sub>. Remainder labels are deterministic and never read.
4. *Fresh block.* The *K* odd indices of (*l*<sub>*n*</sub>, *B*<sub>*n*</sub>] are *m* = *B*<sub>*n*</sub>−(2*i*+1), 0 ≤ *i* < *K*, starting at slot *k*<sub>0</sub> = (*l*<sub>*n*</sub>+1−*N*)/2. Round up to a multiple *k*<sub>1</sub> ≤ *k*<sub>0</sub> + *w* − 1 of *w*. As 2*w* − 1 ≤ *K* the block *J*<sub>*n*</sub> at slots *k*<sub>1</sub>,…,*k*<sub>1</sub>+*w*−1 is complete, has first index > *l*<sub>*n*</sub>, and lies in (*l*<sub>*n*</sub>, *B*<sub>*n*</sub>−1] ⊂ (*l*<sub>*n*</sub>, *E*<sub>*r*</sub>). Its exponents *i* form a reversed interval *I*<sub>*n*</sub> ⊂ [0,*K*) of *w* integers. (Any other deterministic choice of a complete block inside (*l*<sub>*n*</sub>, *B*<sub>*n*</sub>] works in §3. Blocks reaching toward *u*<sub>*n*</sub> do not; see [Phase 81 §4(c)](../../phase81/Partitions/README.md#4-the-imported-hypothesis-h_a).)
5. *Sign.* For *q* = 5 and *m* = *B* − 1 − 2*i*, (*m*−1)/2 = *B*/2 − 1 − *i*, so σ<sub>*m*</sub> = (−1)<sup>*B*/2−1</sup>(−1)<sup>*i*</sup> (checked for all retained *m*).
6. *Tails.* *b*<sup>*n*</sup> < *q*<sup>*s*+*B*<sub>*n*</sub>+2</sup>, so by (1.1) and *q*<sup>*s*</sup> ≤ *N* ≤ *u*<sub>*n*</sub>+1,

~~~math
b^n\sum_{m>u_n}|a_{q,m}|\le T_q\,q^{2}q^{-K},\qquad
b^n\sum_{m>l_n}|a_{q,m}|\le T_q\,q^{2}q^{2K}\quad(\text{checked as } q^s\le u_n+1),
~~~

and for a faster source *j* > *q* in the *q*-clock *b*<sup>*n*</sup>Σ<sub>*m*>*l*<sub>*n*</sub></sub>|*a*<sub>*j,m*</sub>| ≤ *T*<sub>*j*</sub>*q*<sup>2</sup>*q*<sup>2*K*</sup>(*q*/*j*)<sup>*l*<sub>*n*</sub></sup>. The secondary 239-component is inside |*a*<sub>5,*m*</sub>| ≤ 16/(*m*5<sup>*m*</sup>), and in the window it costs at most *c*<sub>*q*</sub>*q*<sup>3+2*i*</sup>ρ<sub>*N*</sub> per slot with ρ<sub>*N*</sub> = (5/239)<sup>*N*</sup>/4.
7. *Nesting.* Let *p* = ⌈(3*K*+2)/α⌉, the least integer with *b*<sup>*p*</sup> ≥ *q*<sup>3*K*+2</sup>. Then *B*<sub>*n*+*p*</sub> − *B*<sub>*n*</sub> > α*p* − 2 ≥ 3*K*, so *u*<sub>*n*</sub> < *l*<sub>*n*+*p*</sub>. A fixed stride 8*K* gives this only when α > ½.
8. *Hidden blocks.* At most ⌈3*K*/(2*w*)⌉ ≤ 8 full blocks start in (*l*<sub>*n*</sub>, *u*<sub>*n*</sub>] (equality at *K* = 5, checked for 3 ≤ *K* ≤ 5000). A fixed block starts in (*l*<sub>*n*</sub>, *u*<sub>*n*</sub>] for at most ⌊(3*K*+2)/α⌋ + 1 ≤ 9*K* retained starts.

*Finite certificate.* The checker enumerates, by incremental exact integer powers, every observation of the shells *r* = 5 and 6 for *q* ∈ {2,3,5} and twelve bases, with (*K*,*w*) = (3,1) (the true schedule value), (6,2), (9,3) and (12,4) (artificial miniatures that violate *q*<sup>2*K*</sup> ≤ √*N*; items 4, 5, 7, 8 do not need that hypothesis). It checks 144 cases and 67,023 retained starts for items 2–8. At *r* = 5, *K* = 6, *w* = 2 a block is the busiest for 18, 29, 42 retained starts (*q* = 2, 3, 5 at *b* = 2, 2, 2) and never beyond 9*K* (the worst measured ratio is 8.00*K*).

## 3. The moving-block lemma

For a retained *n* and a real ξ ≠ 0 put

~~~math
M_n(\xi)=\frac1w\sum_{m\in J_n}e\bigl(\xi\,b^n a_{q,m}\bigr),\qquad e(t)=e^{2\pi it}.
~~~

For a real ξ, *M*<sub>*n*</sub>(−ξ) is the complex conjugate of *M*<sub>*n*</sub>(ξ).

**Lemma 3.1** (*Paper proof*; constants explicit). Fix *q* ∈ {2,3,5}, an integer *b* ≥ 2, 0 < δ ≤ *D*<sub>\*</sub> and α = log<sub>*q*</sub> *b*. Put *D*<sub>δ</sub> = *q*² + 2/δ, *U* = 2π*c*<sub>*q*</sub>*q*/(*q*²−1), *C*<sub>1</sub> = 18*qD*<sub>δ</sub> + 18 and

~~~math
C_3=C_1+(\alpha+4)\bigl(4Uq^2(1+\ln q)D_*+3\bigr).
~~~

Assume *K* ≥ 3, *K* ≤ *r*/6 and *N* ≥ α. Then for every ξ with δ ≤ |ξ| ≤ *D*<sub>\*</sub> and every rule *n* ↦ *J*<sub>*n*</sub> choosing a complete block inside (*l*<sub>*n*</sub>, *B*<sub>*n*</sub>], independently of the outcome,

~~~math
\frac1N\sum_{n\ \mathrm{retained}}|M_n(\xi)|
\le \frac{60+26\sqrt{C_3}}{\alpha}K^{-1/8}+\frac3\alpha E_1+\frac{\#\{\text{non-retained}\}}{N},
~~~

~~~math
E_1=\frac{2\pi D_*c_qq^3\,(q^{2K}-1)}{w\,(q^2-1)}\Bigl(\frac{s+2K+1}{N}+\rho_N\Bigr).
~~~

Under (S<sub>*C*</sub>), *E*<sub>1</sub> ≤ 10π*D*<sub>\*</sub>*c*<sub>*q*</sub>*q*<sup>3</sup>(*s*+2*K*+1+*N*ρ<sub>*N*</sub>)/((*q*²−1)*K*√*N*) → 0, so the right side tends to 0 and is **uniform in ξ ∈ ±[δ,*D*<sub>\*</sub>], in β, in the base *r* and in the choice of block**.

*Proof.* **(a) Model phase.** For *m* ∈ *J*<sub>*n*</sub>, *b*<sup>*n*</sup>*a*<sub>*q,m*</sub> = *c*σ<sub>*m*</sub>(1−ρ<sub>*m*</sub>)*q*<sup>*x*−*m*</sup>/*m* = *c*σ<sub>*m*</sub>(1−ρ<sub>*m*</sub>) β*N* *q*<sup>θ+1+2*i*</sup>/*m* by Lemma 2.1(1). Replace 1/*m* by 1/*x*: since *m*, *x* ≥ *N* and |*x*−*m*| = *s* + θ + 2*i* + 1 ≤ *s* + 2*K* + 1, the phase moves by at most 2π|ξ|*c* *q*<sup>3+2*i*</sup>(*s*+2*K*+1)/*N*; dropping ρ<sub>*m*</sub> ≤ ρ<sub>*N*</sub> costs 2π|ξ|*c* *q*<sup>3+2*i*</sup>ρ<sub>*N*</sub>. Averaging over *w* terms and summing the geometric series Σ<sub>*i*<*K*</sub>*q*<sup>2*i*</sup> ≤ *q*<sup>2*K*</sup>/(*q*²−1) gives **|** |*M*<sub>*n*</sub>(ξ)| − *w*<sup>−1</sup>|*p*<sub>*I*<sub>*n*</sub></sub>(ξ*t*<sub>*n*</sub>)| **|** ≤ *E*<sub>1</sub>. Here *t*<sub>*n*</sub> = β*q*<sup>θ<sub>*n*</sub></sup>/*v*<sub>*n*</sub> and, with τ<sub>*i*</sub> = 1 for *q* = 2, 3 and τ<sub>*i*</sub> = (−1)<sup>*i*</sup> for *q* = 5 (the overall sign (−1)<sup>*B*/2−1</sup> only conjugates the sum),

~~~math
p_I(t)=\sum_{i\in I}e\bigl(c_q\,q\,\tau_i\,q^{2i}t\bigr).
~~~

The frequencies λ<sub>*i*</sub> = *c*<sub>*q*</sub>*q*τ<sub>*i*</sub>*q*<sup>2*i*</sup> are distinct nonzero integers (checked for *K* ≤ 40), so ∫<sub>0</sub><sup>1</sup>|*p*<sub>*I*</sub>|² = |*I*| ≤ *K*, |*p*<sub>*I*</sub>| ≤ *K*, and |*p*<sub>*I*</sub>′| ≤ 2πΣ|λ<sub>*i*</sub>| < *Uq*<sup>2*K*</sup>.

**(b) Mesh.** Let *J*<sub>0</sub> = ⌊√*N*⌋ ≥ √*N*/2. Among the *J*<sub>0</sub>+1 fractional parts of *j*α/2, 0 ≤ *j* ≤ *J*<sub>0</sub>, two lie in the same of *J*<sub>0</sub> equal bins. This gives integers 1 ≤ *k* ≤ *J*<sub>0</sub> and *a*′ with |*k*α − 2*a*′| < 2/*J*<sub>0</sub> ≤ 4/√*N*. On the progression *n* = *z* + *kj* put Δ = α*k*/*N* (the spacing in *v*), *A*′ = (α − 2*a*′/*k*)*N*/α and *c*<sub>*z*</sub> = 2*a*′*z*/*k* − *s*. Then *c*<sub>*z*</sub> + *A*′*v*<sub>*n*</sub> = *x*<sub>*n*</sub> − *s* − 2*a*′*j* ≡ *x*<sub>*n*</sub> − *s* (mod 2), so θ<sub>*n*</sub> = θ(*v*<sub>*n*</sub>) with θ(*v*) = (*c*<sub>*z*</sub> + *A*′*v*) mod 2, and *t*<sub>*n*</sub> = *T*<sub>*z*</sub>(*v*<sub>*n*</sub>), *T*<sub>*z*</sub>(*v*) = β*q*<sup>θ(*v*)</sup>/*v*. Moreover Δ(1+|*A*′|) ≤ (α+4)/√*N* (checked at 135 cases). On [1,3], 1/(3*q*) < *T*<sub>*z*</sub> < *q*² for **every** β ∈ (1/*q*,1]. There are at most |*A*′|+1 interior resets of θ, hence at most |*A*′|+2 smooth pieces (none if *A*′ = 0), and on a piece *T*′ = *Tg*<sub>0</sub> with *g*<sub>0</sub> = *A*′ ln *q* − 1/*v*, *g*<sub>0</sub>′ = 1/*v*² ∈ [1/9, 1].

**(c) Integral.** Put *G*<sub>*z*</sub>(*v*) = |*p*<sub>*I*</sub>(ξ*T*<sub>*z*</sub>(*v*))|². On a monotone piece, substituting *u* = ξ*T* and covering the range (length ≤ |ξ|*q*²) by at most |ξ|*q*² + 2 unit periods gives ∫ *G*<sub>*z*</sub> ≤ (|ξ|*q*² + 2)*K*/(|ξ|·min|*T*′|) with min over the piece.

- If |*A*′| ≥ 4, then |*g*<sub>0</sub>| ≥ |*A*′| ln 2 − 1 ≥ |*A*′|/4 and |*T*′| ≥ |*A*′|/(12*q*), each of at most 1.5|*A*′| pieces contributes ≤ 12*qD*<sub>δ</sub>*K*/|*A*′|, and the total is ≤ 18*qD*<sub>δ</sub>*K*.
- If |*A*′| < 4, the interval {|*g*<sub>0</sub>| < *K*<sup>−1/2</sup>} has length ≤ 18*K*<sup>−1/2</sup> (*g*<sub>0</sub>′ ≥ 1/9) and height ≤ *K*²: ≤ 18*K*<sup>3/2</sup>. Outside it at most 6 monotone pieces (≤ 4 resets) remain, with |*T*′| ≥ *K*<sup>−1/2</sup>/(3*q*): ≤ 3*qD*<sub>δ</sub>*K*<sup>3/2</sup> each.

Hence ∫<sub>1</sub><sup>3</sup>*G*<sub>*z*</sub> ≤ *C*<sub>1</sub>*K*<sup>3/2</sup>. (A floating-point midpoint-rule measurement of this integral at *q* = 2, 3 gives at most 0.4% of the bound over 24 cases; it is not a proof.)

**(d) Sum against integral.** On a smooth piece |*G*′| ≤ 2*K*·*Uq*<sup>2*K*</sup>|ξ||*T*′| with |*T*′| ≤ *q*²(|*A*′| ln *q* + 1), so the total variation on [1,3] is at most 4*Uq*<sup>2</sup>(1+ln *q*)|ξ|*Kq*<sup>2*K*</sup>(1+|*A*′|). A cell containing a reset, and the two end gaps, are charged ΔK² each. So |Δ Σ<sub>*j*</sub> *G*<sub>*z*</sub>(*v*<sub>*z*+*kj*</sub>) − ∫ *G*<sub>*z*</sub>| ≤ Δ(1+|*A*′|)·*Kq*<sup>2*K*</sup>(4*Uq*²(1+ln *q*)|ξ| + 3) (using *K* ≤ *q*<sup>2*K*</sup>), which is ≤ (α+4)(4*Uq*²(1+ln *q*)*D*<sub>\*</sub> + 3)*K* by *q*<sup>2*K*</sup> ≤ √*N*. Summing over the *k* residues with *k*/Δ = *N*/α,

~~~math
\sum_{N\le\alpha n<3N}|p_I(\xi t_n)|^2\le\frac N\alpha\,C_3K^{3/2}.\tag{3.1}
~~~

All starts, retained or not, are included, which only enlarges the sum.

**(e) Rounding and Cauchy–Schwarz.** Let *J*<sub>1</sub> = ⌈*K*<sup>1/8</sup>⌉ and round both ends of *I*<sub>*n*</sub> down to the grid ⌊*jK*/*J*<sub>1</sub>⌋. At most 2⌈*K*/*J*<sub>1</sub>⌉ summands change, which after division by *w* ≥ *K*/5 is at most 20*K*<sup>−1/8</sup> per start. There are at most (*J*<sub>1</sub>+1)² rounded intervals and ≤ 3*N*/α starts. By Cauchy–Schwarz and (3.1), *Σ*<sub>*n*</sub>|*p*<sub>*Ĩ*<sub>*n*</sub></sub>(ξ*t*<sub>*n*</sub>)| ≤ (*N*/α)√3 (*J*<sub>1</sub>+1)√*C*<sub>3</sub> *K*<sup>3/4</sup>. Dividing by *wN* with *w* ≥ *K*/5 and (*J*<sub>1</sub>+1)*K*<sup>−1/4</sup> ≤ 3*K*<sup>−1/8</sup> gives ≤ 26α<sup>−1</sup>√*C*<sub>3</sub>*K*<sup>−1/8</sup>. The rounding error contributes ≤ 60α<sup>−1</sup>*K*<sup>−1/8</sup>, the model error (3/α)*E*<sub>1</sub>, and the non-retained starts are charged 1 each. ∎

*What is proved and what is not.* (3.1) is a bound for **one fixed frequency per shell**. A frequency chosen afresh at each observation would need another estimate. The constants depend on *q*, α, δ and *D*<sub>\*</sub> only. The case β = 1 (*q* = 3) is the LS-42 estimate with shells [*N*,3*N*) instead of [*N*,*qN*), and nothing in the proof distinguishes it from β < 1.

## 4. The simultaneous marginal theorem

### 4.1 Reduction

Fix *q* ∈ {2,3,5}, *b* ≥ 2, *h* ≠ 0, a stratum (*H*,*u*,*v*) with 1 ≤ *H*, labels *u* ≠ *v* and ε ∈ ℚ<sub>>0</sub>, and write *P*(*H*,*u*,*v*) = {bounded integer *c*: sup|*c*<sub>*i*</sub>| ≤ *H*, *c*<sub>*u*</sub> ≠ *c*<sub>*v*</sub>}. Every bounded nonconstant *c* lies in some stratum, and there are countably many. For *r* ≥ *r*<sub>0</sub>(*u*,*v*) (so *w*<sub>*r*</sub> > max(*u*,*v*)), a restriction *c̄* ∈ [−*H*,*H*]<sup>*w*<sub>*r*</sub></sup> with *c̄*<sub>*u*</sub> ≠ *c̄*<sub>*v*</sub>, a net point *y*′ of *C*<sub>0</sub> and a retained *n* put

~~~math
Z_n=e\Bigl(hb^n\bigl(y'+\textstyle\sum_{m\le u_n}\bar c_{\lambda(m)}a_{q,m}\bigr)\Bigr),\qquad A_n=\mathbb E[Z_n\mid\mathcal F_{l_n}],
~~~

where F<sub>*t*</sub> reveals every permutation whose block starts at or before *t*. All labels at indices ≤ *u*<sub>*n*</sub> < 3*N* are < *w*<sub>*r*</sub>, so *Z*<sub>*n*</sub> depends on *c* through *c̄* only. By the **same law for all sources** the filtration is common, but each marginal needs only its own variables.

*Conditional mean.* Averaging over exposure first ([Phase 81 Lemma 3.1–Prop. 3.3](../../phase81/Partitions/README.md#3-b4a-the-finite-sampling-lemma)) gives, at every outcome,

~~~math
|A_n|\le\max_{1\le|d|\le2H}|M_n(hd)|+\sqrt{(2H+1)/w_r}.\tag{4.1}
~~~

Lemma 3.1 with δ = |*h*|, *D*<sub>\*</sub> = 2*H*|*h*| bounds the sum of the first term.

*Martingale.* *V*<sub>*n*</sub> = *Z*<sub>*n*</sub> − *A*<sub>*n*</sub> has |*V*<sub>*n*</sub>| ≤ 2, is F<sub>*u*<sub>*n*</sub></sub>-measurable and centered at F<sub>*l*<sub>*n*</sub></sub>. Along each residue class mod *p* of Lemma 2.1(7) it is a martingale difference sequence, with at most *N*/*K* terms. If a shell prefix exceeds ε*N*, some progression prefix exceeds ε*N*/*p*, and one of four signed components exceeds ε*N*/(√2 *p*). With *p* ≤ (5+α)*K*/α, Azuma–Hoeffding (*External input*: [Zhao, MIT 18.226, Thm 9.2.8](https://ocw.mit.edu/courses/18-226-probabilistic-methods-in-combinatorics-fall-2022/mit18_226_f22_lec18-23.pdf#page=4); locator verified in the [Phase 81 Wave 2 review](../../../reviews/phase81/B-review.md) and not reopened here) and a union over ≤ 2*N*/α+1 progression endpoints, four components, the net and the restrictions give

~~~math
\Pr(E_r)\le4\Bigl(\frac{2N}{\alpha}+1\Bigr)\exp\Bigl(H_r+w_r\ln(2H+1)-\frac{\alpha^2}{16(5+\alpha)^2}\,\frac{\varepsilon^2N}{K_r}\Bigr).\tag{4.2}
~~~

For each fixed restriction the bound is computed first, then the union taken. Under (S<sub>*C*</sub>) *K*(*H*<sub>*r*</sub> + *w*ln(2*H*+1) + ln *N*) = o(*N*), so eventually Pr(*E*<sub>*r*</sub>) ≤ exp(−*c*ε²3<sup>*r*</sup>/(2*r*)), which is summable.

*Net, tails.* For *y* ∈ *C*<sub>0</sub> take a net point at distance ≤ 5<sup>−4*N*</sup>. Since *b*<sup>*n*</sup> = *q*<sup>*x*</sup> < 5<sup>3*N*</sup> the phase moves by ≤ 2π|*h*|5<sup>−*N*</sup>, for **all three sources** with one net. By Lemma 2.1(6) the truncation costs ≤ 4π|*h*|*H*·*T*<sub>*q*</sub>*q*²*q*<sup>−*K*</sup>.

### 4.2 The theorem

Let Ω\* be the intersection over *q* ∈ {2,3,5}, *b* ≥ 2, *h* ≠ 0, strata and rational ε of the events "only finitely many *E*<sub>*r*</sub> occur". It has probability one by Borel–Cantelli and does not depend on any pattern, union or background.

**Theorem 4.1** (*Paper proof*; External inputs: Azuma–Hoeffding, the Weyl criterion, [Kuipers–Niederreiter Ch. 1 §6 Thm 6.2](https://math.rice.edu/~michael/teaching/426_Spr14/Kuipers_Nied_UD.pdf#page=64), locator verified in Phase 81). On Ω\*, for every outcome ω ∈ Ω\*, **after which** one may choose for each *q* ∈ {2,3,5} a bounded nonconstant integer pattern *c*<sup>(*q*)</sup> (possibly different for each *q*, noncomputable, depending on ω), a base *b*, a frequency *h* and a background *y* ∈ *C*<sub>0</sub>:

~~~math
\frac1M\sum_{n<M}e\Bigl(hb^n\bigl(y+\textstyle\sum_{m}c^{(q)}_{\lambda(m)}a_{q,m}\bigr)\Bigr)\longrightarrow0,
~~~

uniformly in *y* ∈ *C*<sub>0</sub> and in *c* within one stratum, for each fixed (*b*,*h*). So *y* + Σ<sub>*m*</sub>*c*<sup>(*q*)</sup><sub>λ(*m*)</sub>*a*<sub>*q,m*</sub> is absolutely normal. In particular, for every nonempty proper union *E*<sub>*S*</sub> of classes (chosen after λ) the three numbers *W*<sub>*q*</sub>(*E*<sub>*S*</sub>) = Σ<sub>*m*∈*E*<sub>*S*</sub></sub>*a*<sub>*q,m*</sub> (*q* = 2,3,5) are each absolutely normal, and so are all translates by *y* ∈ *C*, and the complements ln 3 − *W*<sub>2</sub>, ln 2 − *W*<sub>3</sub>, π − *W*<sub>5</sub>. Word frequencies in each base follow by trigonometric approximation, uniformly in *y*.

*Proof.* Fix ω ∈ Ω\* and the parameters. A shell prefix of Σ*Z*<sub>*n*</sub>(*y*) is bounded by the excluded starts (O(*r*)), the tails (4π|*h*|*H*T<sub>*q*</sub>*q*²*q*<sup>−*K*</sup>·(2*N*/α+1)), the net term, the centered sum (≤ ε*N*) and ΣΣ|*A*<sub>*n*</sub>| = *o*(*N*) by (4.1) and Lemma 3.1, all uniform in *c* ∈ *P*(*H*,*u*,*v*) and *y*. Summing the shells (Σ<sub>*r*≤*R*</sub>3<sup>*r*</sup> ≤ (3/2)3<sup>*R*</sup>, finitely many early shells cost O(1)) and letting ε ↓ 0 gives the Weyl means. Normality follows from Weyl's criterion, and the arc-indicator argument of [Phase 80 A4](../../phase80/Selector/README.md#a4-centering-concentration-and-passage-to-all-points) gives frequencies. A union *E*<sub>*S*</sub> has *c* = 1<sub>*S*</sub> ∈ *P*(1,*u*,*v*) with *u* ∈ *S*, *v* ∉ *S*; the complement identity is exact absolute convergence. ∎

*Quantifier order.* *C*, then (S<sub>*C*</sub>) and the law, then ω ∈ Ω\*, and only then the patterns, unions, backgrounds, bases and frequencies. There is no intersection over uncountably many patterns. Uniformity is inside a fixed stratum.

### 4.3 What the common law adds, and what the marginals do not say

The point of C is that **one** event Ω\* serves the three series at once. Nothing in Theorem 4.1 relates the three numbers *W*<sub>2</sub>(*E*<sub>*S*</sub>), *W*<sub>3</sub>(*E*<sub>*S*</sub>), *W*<sub>5</sub>(*E*<sub>*S*</sub>). Normality of the three marginals is compatible with, for example, the joint sequence (*W*<sub>2</sub>, *W*<sub>2</sub>) having its two coordinates identical, so joint normality needs a separate argument for every nonzero integer character. D provides it ([§6](#6-comparison-with-d-and-the-interface)).

### 4.4 Finite and countable families

**Corollary 4.2** (*Paper proof*). Replace {2,3,5} by any finite set *Q* of integer ratios ≥ 2, each with weight 2/(*mq*<sup>*m*</sup>) and sum ln((*q*+1)/(*q*−1)), optionally replacing the weight at 5 by the Machin pair. Use the net radius *Q*<sub>max</sub><sup>−4*N*</sup>, *Q*<sub>max</sub> = max(5, max *Q*), and (S<sub>*C*</sub>) with *K*<sub>*r*</sub> ≤ *r* ln 3/(4 ln *Q*<sub>max</sub>). Lemmas 2.1 and 3.1 use *q* ≥ 2 only through ln *q* ≥ ln 2 and constants *c*<sub>*q*</sub>, *T*<sub>*q*</sub>, so Theorem 4.1 holds verbatim.

**Corollary 4.3** (*Paper proof*; countable family on one law). Let (*q*<sub>*j*</sub>) list countably many distinct integers ≥ 2.
- *Zero background.* *K*<sub>*r*</sub> = max(3, ⌊*r*<sup>1/3</sup>⌋) serves **every** *q*: for each fixed *q* the conditions *q*<sup>2*K*</sup> ≤ √*N* and *s*<sub>*q*</sub>(*r*) ≥ *K* + 2*w* hold eventually, there is no entropy term, and each *q*'s events are intersected.
- *Compact background.* For each *q* let *e*<sub>*q*</sub>(*r*) = ⌊min over *j* ≥ *r* of min(*j* ln 3/(4 ln *q*), √(3<sup>*j*</sup>/(*H*<sub>*j*</sub>(*q*)+*j*+1)))⌋ with *H*<sub>*j*</sub>(*q*) the log net size at radius *q*<sup>−4·3<sup>*j*</sup></sup>. Each *e*<sub>*q*</sub>(*r*) → ∞. Choose *r*<sub>1</sub> < *r*<sub>2</sub> < ⋯ with *e*<sub>*q*<sub>*i*</sub></sub>(*r*) ≥ *j* for all *i* ≤ *j* and *r* ≥ *r*<sub>*j*</sub>, put *J*(*r*) = *j* on [*r*<sub>*j*</sub>, *r*<sub>*j*+1</sub>) and *K*<sub>*r*</sub> = max(3, min<sub>*i*≤*J*(*r*)</sub> *e*<sub>*q*<sub>*i*</sub></sub>(*r*)). Then *K*<sub>*r*</sub> ≥ *J*(*r*) → ∞, *K*<sub>*r*</sub> is nondecreasing (each *e* is), and for every fixed *q*<sub>*i*</sub> the two conditions hold eventually. All countable intersections are over countably many (*q*,*b*,*h*,stratum,ε).

Both are marginal statements. They say nothing about joint behaviour across ratios.

## 5. Nonlinear and rational images, per series

### 5.1 Which inequalities of LS-42 change

[LS-42 §§2, 4–6](../../phase84/Transfer/README.md) prove the single-source nonlinear transfer. On the common law the **only** places where the shell enters are the following, all of which hold here with the same right-hand sides:

| LS-42 inequality | Common-law derivation |
| --- | --- |
| ‖*X*−*R*‖, ‖*L*<sub>*n*</sub>−*R*‖+‖*Y*<sub>*n*</sub>‖ ≤ *DTq q*<sup>−*N*</sup>/*N* | tails past *N* by (1.1), unchanged |
| *b*<sup>*n*</sup>‖*Y*<sub>*n*</sub>‖ ≤ *DTq*²*q*<sup>2*K*</sup> | *q*<sup>*x*−*l*<sub>*n*</sub></sup> = β*Nq*<sup>θ+2*K*</sup> and β ≤ 1, *N*/(*l*<sub>*n*</sub>+1) ≤ 1 |
| *b*<sup>*n*</sup>\|*f*(*X*)−*f*(*X*<sub>*u*<sub>*n*</sub></sub>)\| ≤ *GDTq*²*q*<sup>−*K*</sup> | Lemma 2.1(6) |
| Taylor with exact intercept *f*(*L*<sub>*n*</sub>) and shell-frozen slope ∇*f*(*R*) | product of the first two rows |
| oscillation estimate on a moving block | **Lemma 3.1** replaces LS-42 §3 (constants *C*<sub>1</sub>, *C*<sub>3</sub>, β-uniform) |
| stride, union bound | Lemma 2.1(7) and (4.2), with 2*N*/α+1 starts instead of (*q*−1)*N*/α+1 |

The separated-derivative sampling step (modal column, witness label, exposure) and the descent (least-degree relation, formal partial, regularized quotient *P g*<sub>ρ</sub>(*Q*)) are verbatim [LS-42 §§4, 6](../../phase84/Transfer/README.md#4-permutation-sampling-and-exposure) and do not see the schedule.

**Verdict C5** (*Paper proof* by transfer). On Ω\* intersected with the countable family of LS-42 tests, for each *q* ∈ {2,3,5}, every finite *d*, *H*, columns *v*<sub>*i*</sub> ∈ [−*H*,*H*]<sup>*d*</sup> chosen after ω, and every *f* = *P*/*Q* over a fixed countable field *F* ∋ *S*<sub>*q*</sub> whose denominator is nonzero as a polynomial on *A*<sub>*q*</sub> = *S*<sub>*q*</sub>*v*<sub>0</sub> + span{*v*<sub>*i*</sub>−*v*<sub>0</sub>} and which is nonconstant on *A*<sub>*q*</sub>, *y* + *f*(*X*<sub>*q*</sub>) is absolutely normal. This is a marginal statement for each *q* separately. It rests on LS-42 §§4–6 verbatim, so it is exactly as strong as that note plus Lemma 3.1. It was not independently re-derived here.

### 5.2 The all-ones diagonal and constant rows

The pattern *c* ≡ 1 returns *S*<sub>*q*</sub>, and an exhaustive pair (*W*(*E*<sub>*S*</sub>), *W*(*E*<sub>*S*<sup>*c*</sup></sub>)) has the equal-coefficient row (1,1) equal to *S*<sub>*q*</sub>. Joint uniform distribution of that pair in base *b* is equivalent to normality of *S*<sub>*q*</sub> in base *b*, whatever the partition. Theorem 4.1 excludes constant patterns for this reason.

### 5.3 Joint distributions

Not proved in C. The verdicts D claims for the shared labelling (fixed-label triples, shared proper unions, separate patterns, polynomial and rational images on the product affine space) are conditional on exactly the Lemma 3.1 premises, now **proved** with explicit constants. D's remaining steps (latest-active-window isolation, joint restriction union bound, descent on the product space) were reviewed by the [blind D challenge](../../../reviews/phase85/D-independent.md), not here.

## 6. Comparison with D and the interface

D's note was read **after** §§1–4 were derived. The two constructions agree on every item below. The only addition D makes is the mixed-character argument, and the only addition here is the full proof of the moving-block estimate D pins as its first unproved premise.

| Item | C (this note) | D ([Mixed §§1–3](../Mixed/README.md)) | Comparison |
| --- | --- | --- | --- |
| Shells, slots | [*N*,3*N*), *N* = 3<sup>*r*</sup>, *N* odd, slots *N*+2*k* | same | identical |
| Blocks and remainder | *w* = max(1,⌊*K*/3⌋), *Q* = ⌊*N*/*w*⌋, *s*<sub>*r*</sub> = *N* − *Qw*, *E*<sub>*r*</sub> = 3*N*−2*s*<sub>*r*</sub> | *w* the same, remainder *t* = *N* mod *w*, *E*<sub>*r*</sub> = 3*N* − 2*t* | identical (*t* = *s*<sub>*r*</sub>) |
| Schedule | (S<sub>*C*</sub>): *K* ≤ *r*/6 (⇒ *q*<sup>2*K*</sup> ≤ √*N* for *q* ≤ 5), *K*(*H*<sub>*r*</sub>+*r*+1) = o(*N*) | *q*<sup>2*K*</sup> ≤ √*N* per source, *K*(*H*<sub>*r*</sub>+*r*+1) = o(*N*), *K* = ⌊*r*<sup>1/3</sup>⌋ for *C* = {0} | D's per-source form is weaker for *q* < 5 and equivalent for the family; **same** zero-background *K*. For *Q*<sub>max</sub> = 5, *K* ≤ *r*/6 suffices |
| Net radius | 5<sup>−4*N*</sup> (*Q*<sub>max</sub><sup>−4*N*</sup>) | 5<sup>−4*N*</sup> (*Q*<sup>−4*N*</sup>) | identical |
| Clock | *s* = ⌊log<sub>*q*</sub>*N*⌋, *B* = 2⌊(*x*−*s*)/2⌋, *l* = *B*−2*K*, *u* = *B*+*K* | same | identical |
| Retention | *l* ≥ *N*, *u* < *E*<sub>*r*</sub>; upper rejection vanishes once *s* ≥ *K*+2*w* | same retention; "rejections cost ≤ (*s*+3*L*+2+2*t*)/α+2" | identical; C's remark that no upper rejection occurs is also in the blind D review |
| Scale, range of *T* | β ∈ (1/*q*,1], *T* ∈ (1/(3*q*),*q*²) | same | identical |
| Mesh | pigeonhole on *J*<sub>0</sub> = ⌊√*N*⌋ bins: \|*k*α−2*a*′\| < 2/*J*<sub>0</sub> | \|*k*α−2*a*\| ≤ 4/√*N* | same consequence Δ(1+\|*A*′\|) ≤ (α+4)/√*N* |
| Integral and variation constants | explicit *C*<sub>1</sub>, *C*<sub>3</sub> | O(·) | **C supplies the explicit constants D lacked** |
| Martingale stride | *p* = ⌈(3*K*+2)/α⌉, exponent α²/(16(5+α)²) | same stride, "*c*<sub>*q,b*</sub> > 0" | identical |
| Block rule | complete block inside (*l*,*B*] | first *M* complete blocks (periodic extension) | C covers *M* = 1. **D's periodic extension (several blocks, *K* = o(*r*) and *q*<sup>2*MK*</sup> ≤ √*N*) is not covered by Lemma 3.1** |
| Faster-source tail | Lemma 2.1(6) | (1) of D §2 | identical |
| Computable selector | exhaustive (LS-39) and potential (A-type) on one list | potential only (§6) | §7 |

**Pinned interface for D** (*Paper proof*, §3): for each *q* ∈ {2,3,5}, integer *b* ≥ 2 and 0 < δ ≤ *D*<sub>\*</sub>, **(H<sub>C,ℝ</sub>)** lim<sub>*r*→∞</sub> sup<sub>δ≤|ξ|≤*D*<sub>\*</sub></sub> *N*<sup>−1</sup>Σ<sub>*n*∈R<sub>*r*</sub>(*q*,*b*)</sub> |*M*<sub>*n*</sub>(ξ)| = 0, with the rate *O*(*K*<sub>*r*</sub><sup>−1/8</sup>) + O(*r*/√*N*) and the explicit constants of Lemma 3.1. **(H<sub>C,ℤ</sub>)** is the case ξ ∈ ℤ∖{0}. Premises that remain **open for D**: the multiple-block form for the periodic extension and the definition of *M*<sub>*n*</sub> for a block chosen by a rule that depends on the label history (Lemma 3.1 needs a deterministic rule).

## 7. Computable common construction

Zero background, shared law and cube-root schedule *K*<sub>*r*</sub> = max(3, ⌊*r*<sup>1/3</sup>⌋) (hence the A and D §6 schedule), unless said otherwise.

### 7.1 Interface: any labelling of the common shape

**Proposition 7.1** (*Paper proof*). Let λ be **any** labelling of the shells in the block shape of §1, in particular one produced by a deterministic selector. For a fixed test (source, *b*, *h*, restriction of a pattern to the labels < *w*, rational centre) let *Z*<sub>*n*</sub> be the truncated phase and *A*<sub>*n*</sub> = E[*Z*<sub>*n*</sub> | frozen past through *l*<sub>*n*</sub>] the finite average over the uniform completions of the blocks starting in (*l*<sub>*n*</sub>, *u*<sub>*n*</sub>] (the lower straddler stays fixed in full, the upper one is permuted in full and read through *u*<sub>*n*</sub>). Then at every shell prefix

~~~math
\Bigl|\sum_{n<t}Z_n\Bigr|\le\Bigl|\sum_{n<t}(Z_n-A_n)\Bigr|+\sum_n|A_n|,\qquad
\sum_n|A_n|\le N\Bigl(\text{Lemma 3.1 bound with }(\delta,D_*)=(|h|,2H|h|)\Bigr)+\#\text{obs}\sqrt{\tfrac{2H+1}{w}},
~~~

and the second sum is **o**(*N*) uniformly in the pattern, the centre and the prefix, for every history. So a selector controls Weyl means exactly when it controls the **centered** sums Σ(*Z*<sub>*n*</sub> − *A*<sub>*n*</sub>), which is what LS-39 §3 and A §3 do. Lemma 3.1, not the selector, supplies the restoration for all three sources.

### 7.2 Which selectors cover which tests

- **A's list** contains tests for the single source ln 2 (*q* = 3), with templates in (ℓ, *x*<sub>1</sub>,…,*x*<sub>*d*</sub>), *F* = ℚ(ln 2). It does **not** contain *q* = 2 or 5.
- **D §6's list** takes *d* inputs each assigned a radix, the **minimum assigned radix** as clock, and endpoint symbols (0,*q*) for logarithms and (1,5) for Machin. Taking all *d* inputs on one radix gives exactly the marginal tests of C (*q* = 2, 3, and 5 as the Machin pair), with height *K*. **D §6's list therefore covers every marginal test**, eventually for each fixed test.
- The three potentials Φ = Σ|*M*<sub>*j,t*</sub>|² differ, so the greedy minimizers differ. Nothing makes A's partition D's partition. The only common input is the schedule, which is identical up to the first nontrivial stage *r* = 216 (all permutations are the identity before, for all three).

**Compatibility rule.** To obtain one partition serving C and D, run **one** selector on the **union** list. The marginal list of C is contained in D's list. A's selector extended to D's list is, in effect, D §6.

### 7.3 (a) Exhaustive search on the combined list

**Proposition 7.2** (*Paper proof*; extends [LS-39 §§1–3](../../phase84/Computable/README.md)). Take *K*<sub>*r*</sub> = max(3, ⌊*r*/6⌋) and *w* = ⌊*K*/3⌋ (so *q*<sup>2*K*</sup> ≤ √*N* for *q* ≤ 5; the LS-39 value ⌊*r*/4⌋ violates this at *q* = 5), identity permutations for *r* < 18, and at each stage the LS-39 search over **all** (*w*!)<sup>*Q*</sup> tuples of current blocks, for the finite test list *T*<sub>*r*</sub> of LS-39 (bases ≤ *r*, |*h*| ≤ *r*, dimension ≤ *r*, heights ≤ *r*) with every input assigned to one of the three clocks (3<sup>*d*</sup> assignments). Freeze the first tuple of least maximal prefix score. Then for every frozen past the chosen tuple has all centered sums ≤ 2*N*/*r* for all tests and prefixes, from stage 18 (in fact the failure probability of §4.1 under the uniform law is < 1 and the minimizer has score ≤ that of any non-failing tuple).

*Proof.* On the finite product of current permutations the sums are martingales along each residue class modulo *p* (Lemma 2.1(7), with the *worst* α = log<sub>5</sub> 2 since a fixed stride 8*K* gives nesting only for α > ½). The union bound (4.2) over *P*<sub>*r*</sub> = 4(5*N*+1)*T*<sub>*r*</sub><sup>𝒞</sup> events with ε = 1/*r* needs ln *P*<sub>*r*</sub> < *N*/(2600*Kr*²), using α<sub>min</sub>²/(16(5+α<sub>min</sub>)²) > 1/2600. The checker verifies this for 18 ≤ *r* ≤ 700 (with ln *P*<sub>*r*</sub> bounded by the largest term, *d* = *r*, of the geometric-like sum over dimensions), and ln *P*<sub>*r*</sub> = O(*r*² log *r*) = *o*(*N*/(*Kr*²)) beyond. Proposition 7.1 restores the means. ∎

*Cost.* As LS-39: Θ(*N* log *w*) bits in the exponent, exp(Θ(*m* log log *m*)) bit time at the odd index *m*. This **is** the exhaustive strategy the dispatch asks to test against.

*Verdict.* There is a total algorithm giving **one** labelling that serves every fixed test of the list for all three clocks, and in particular Theorem 4.1's conclusions for every pattern whose restriction is in the list, for all patterns (post-selected) eventually. It uses *K* = *r*/6 and not the cube-root schedule. It does not use A.

### 7.4 (b) The potential selector on the same list

**Proposition 7.3** (*Paper proof*, under A's potential argument [A §§2–3](../Efficient/README.md#3-selection-and-all-prefixes), which has an accepted bit-cost review but **no separate method verdict** at this commit). Run A's greedy selector with the combined list *T*′ = (32*r*+1)*T*<sub>*r*</sub><sup>𝒞</sup>, *T*<sub>*r*</sub><sup>𝒞</sup> = 2*r*(*r*−1)*m*<sub>*r*</sub>*r*Σ<sub>*d*=1</sub><sup>*K*</sup> 3<sup>*d*</sup>(2*K*+1)<sup>*dw*</sup>. What survives the change of schedule:

- *Hidden blocks.* ≤ 8, independent of α. A's forecast uses ≤ (*w*!)<sup>8</sup> completions.
- *Affected starts per block and test.* A's 8*K* comes from α > ½. Here α ≥ log<sub>5</sub> 2: *l*<sub>*n*</sub> < *m*<sub>*j*</sub> ≤ *u*<sub>*n*</sub> confines *x* to an interval of length 3*K*+2, so ≤ (3*K*+2)/α<sub>min</sub> + 1 ≤ 9*K* starts for *K* ≥ 3 (checked exactly in the miniatures, max 8.00*K*). So |ΔM| ≤ 36*K*, and the potential bound becomes E[Φ<sub>*j*</sub> | F<sub>*j*−1</sub>] ≤ Φ<sub>*j*−1</sub> + 1296*T*′*K*², Φ<sub>*q*</sub> ≤ 6480*NT*′*K*, centered error ≤ √(6480*T*′*K*/*N*) + grid + precision.
- *Budget.* 6480*T*′*Kr*² < *N* holds for 216 ≤ *r* ≤ 2000 (worst *r* = 216, ratio 10<sup>−64.1</sup>, with *m*<sub>*r*</sub> = *r*+1); beyond that it follows from ln *T*′ = O(*r*<sup>2/3</sup> log *r*) = *o*(*r*).
- *Martingale identity.* The conditional cross terms vanish exactly. The checker confirms E[Φ<sub>*j*</sub>|F<sub>*j*−1</sub>] = Φ<sub>*j*−1</sub> + E|ΔM|² at all 63 internal nodes of the toy trees below.
- *Not transferred.* A's *restoration* (its §5, LS-39 §4 constants for *q* = 3) is replaced by Lemma 3.1 for each source.

*Fresh cost count for this law* (author's count, to be reviewed by a fresh reviewer; A's review does not cover it). Every factor of the [A review table](../../../reviews/phase85/A-complexity.md#2-every-bit-cost-and-workspace-factor) carries over: *T*<sub>*r*</sub><sup>𝒞</sup> = *N*<sup>*o*(1)</sup> (its logarithm is *K*(*w* ln(2*K*+1) + ln 3) + O(log *r*) = *o*(*r*)), the grid 32*r*+1, trials *w*!, completions (*w*!)<sup>8</sup>, steps *Q* ≤ 5*N*/*K*, starts per test ≤ 2*N*/α<sub>min</sub> + 1 < 5*N* (not 4*N*) over *n* < 7*N* (not 6*N*), phase evaluations *N*<sup>2+*o*(1)</sup>. The cuts cost: compute *s* = ⌊log<sub>*q*</sub> 3<sup>*r*</sup>⌋ by exact powers, and *B*<sub>*n*</sub> by the largest even *B* with *q*<sup>*s*+*B*</sup> ≤ *b*<sup>*n*</sup>, maintaining *b*<sup>*n*</sup> incrementally (O(*N*)-bit integers, O(*N*<sup>2</sup>) bit operations per (*q*,*b*), negligible). An observation is a sum over three sources of slot terms with unreduced denominators of *O*(*N*<sup>2</sup>) bits, cost *N*<sup>5+*o*(1)</sup> as before, since only a sum of three such products is formed. The stage costs *N*<sup>7+*o*(1)</sup>, the cold label *m*<sup>7+*o*(1)</sup> including all earlier shells (geometric sum), workspace *m*<sup>2+*o*(1)</sup>. **This is polynomial in the numerical index *m*, exponential in its binary length, and not claimed for the binary length.** The bit-cost claim is held pending a fresh review.

### 7.5 Toy test against the exhaustive strategy

[Checker](checker.py) §I builds the shared law on the shell *N* = 27 with *K* = 6, *w* = 2 (13 full blocks, remainder 1). This is an **artificial miniature**: it violates *q*<sup>2*K*</sup> ≤ √*N*, only blocks 1–6 are free (two orders each, 64 candidates; block 0 starts at *N* and is always in the lower field), and the tests are linear: the three marginal sources at bases 2 and 3 (list **C**), the single source *q* = 3 (list **A**), and the list **CD** = C plus D's mixed rows (1,−1,1) on the 2-clock and (0,−1,1) on the 3-clock. Scores are the maximum over tests and prefixes of |Σ(*Z*<sub>*n*</sub>−*A*<sub>*n*</sub>)| (absolute, not normalized) with *Z* from exact rational turns reduced mod 1 and then floating point. Every comparison below is separated by more than 10<sup>−9</sup>.

| List | Exhaustive minimizer (bits = swapped blocks 1–6) and score | Greedy potential | Score on CD of the exhaustive / greedy winner |
| --- | --- | --- | --- |
| A (*q* = 3) | 011010, 3.444 | 011010 | 8.441 / 8.441 |
| C (*q* = 2,3,5) | 111001, 5.700 | 011010 | 5.700 / 8.441 |
| CD | 111001, 5.700 | 001100 | 5.700 / 7.532 |

*Reading.* (i) The exhaustive winners differ between the lists, and the greedy winners differ between C and CD. So A's selection does not control the other sources or D's mixed rows (8.441 against the best 5.700 on CD) and the partitions of A, C and D are in general different. (ii) The greedy selection is not the exhaustive minimizer (C and CD). It is not asked to be: it is bounded by the potential inequality and the budget of §7.4, not by optimality. (iii) The martingale identity E[Φ<sub>*j*</sub>|F<sub>*j*−1</sub>] = Φ<sub>*j*−1</sub> + E|ΔM|² holds at all 63 internal nodes with |ΔM| ≤ 4 × the 42 affected starts. (iv) Three exact ties occurred and were broken lexicographically as in the selector. The toy supports the combinatorics only. It establishes no asymptotic fact.

## 8. Limits and first open steps

- *Thinness.* The classes have counts of order *X*/log *X* at best and cannot be made thin by this method ([Phase 81 §2.4](../../phase81/Partitions/README.md#24-method-floors)). No statement about the original all-thin problem ([BA-335](../../../docs/barriers.md#ba-335)).
- *Unchanged numbers.* The all-ones pattern returns ln 3, ln 2, π. Nothing is said about their digits or their joint behaviour.
- *Uniformities.* As in [Phase 81 §5](../../phase81/Partitions/README.md#5-b4b-the-reduction-theorem), uniformity over all nonconstant patterns, over unbounded height or frequency, or over all bases fails. The late-disagreement witness is the mechanism.
- *Compact backgrounds.* Fixed in advance of the law. A set rebuilt after the selection is outside the quantifiers.
- *Rates.* No effective onset uniform over post-selected patterns, and no rate uniform in the base.
- *Evidence level.* Lemma 3.1, Theorem 4.1 and Corollaries 4.2–4.3 are paper proofs with cross-model review only. Proposition 7.2 is a paper proof extending LS-39. Proposition 7.3 additionally rests on A's potential argument, which has not had a separate method review.
- *First open step.* An independent reviewer should recompute the sum-against-integral step of Lemma 3.1(d) (reset accounting, the two end gaps, the variation bound) with the constants of §3, because it is the one place where this note's constants replace LS-42's. The second step is a Lean statement of Lemma 2.1(1), (7), (8) (integer power comparisons, no analysis) as a first formalization target. The third is the multiple-block form of Lemma 3.1 that D's periodic extension needs when *K* = o(*r*).

## 9. Replay

From this folder, Python 3 standard library only. The checker contains no `assert`, so `-O` performs the same checks.

```sh
python3 -I -B checker.py > plain; echo $?      # 0
python3 -I -B -O checker.py > opt; echo $?     # 0
cmp plain expected_output.txt && cmp opt expected_output.txt
```

`expected_output.txt` is LF (20 lines, 3152 bytes, pinned by `.gitattributes`). Both modes perform 591,604 checks. The checker certifies finite statements only: no normality, no almost sure event and no limit.

**Hail receipt.** The LF blob of `checker.py` was streamed as base64 over `ssh -o BatchMode=yes hail` into a private directory made by `mktemp -d /tmp/p85-Cgen.XXXXXXXX` (removed by an exit trap, checked absent afterwards), never WSL. Linux 7.0.0-43-generic, Python 3.14.4. Both modes exited 0 with empty standard error and identical output, which also equals a local Windows run after carriage returns are removed. 

*Replay of the committed blobs.* On 22 December 2026 at 09:11 UTC the two LF blobs `git show 0a5ce449b2f5c7bf1ece32be3e4883fdb1b70712:notes/phase85/Common/<file>` (the commit that introduced them; the later commit changes only this README) were streamed as base64 into a fresh `mktemp -d /tmp/p85-Creplay.XXXXXXXX` (umask 077). The exit trap removed it and `ls -d /tmp/p85-Creplay.*` then found nothing. Hail reported Linux 7.0.0-43-generic and Python 3.14.4. The SHA-256 values below matched the table. `python3 -I -B checker.py` and `python3 -I -B -O checker.py` both exited 0 (5.0 s and 5.1 s wall) with empty standard error, and `cmp` found `plain`, `opt` and `expected_output.txt` identical (20 lines, 3,152 bytes, output SHA-256 `70df03d5…843360`, no carriage return).

| File | LF bytes | SHA-256 (LF blob) |
| --- | --- | --- |
| `checker.py` | 29,545 | `0fa26122810a1462e6e669442fb9b84201b0c3d6709235b602477125c83365fc` |
| `expected_output.txt` | 3,152 (20 lines) | `70df03d555d774533f22eb3d7876797b153e43ca5af1bd83cc91c0303c843360` |
