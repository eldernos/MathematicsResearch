# Phase 85 C · One labelling for ln 3, ln 2 and π

*Package C, fresh builder after a quota-exhausted first attempt that left no edits. Base `8d5b57da3aa7974f25e251d97ed7a20e8e8a466d`. Written with AI assistance (Anthropic Sonnet). The law and the marginal proof of §§1–4 were derived first from [AGENTS.md](../../../AGENTS.md), [the dispatch](../../../docs/phase85-dispatch.md), [C1–2](../../../docs/phase85-common-series.md), [the Phase 81 law](../../phase81/Partitions/README.md#1-definitions-and-quantifier-order) and [LS-42](../../phase84/Transfer/README.md). Only afterwards were [D's schedule](../Mixed/README.md), [A](../Efficient/README.md), [the A review](../../../reviews/phase85/A-complexity.md) and [the blind D review](../../../reviews/phase85/D-independent.md) read, and §6 records every comparison. Cross-model review is not independent human peer review. Finite checks establish finite statements only. No benchmark status changes. Nothing here bears on the digits of the unchanged numbers ln 3, ln 2 and π.*

[Checker](checker.py) · [Expected output](expected_output.txt) · [LS-39](../../phase84/Computable/README.md) · [LS-42](../../phase84/Transfer/README.md) · [Phase 81 law](../../phase81/Partitions/README.md)

## 0. Verdicts

| # | Claim | Verdict | Evidence | § |
| --- | --- | --- | --- | --- |
| C1 | One law, one schedule, one event: a single random partition λ of the odd integers (index shells [*N*,3*N*), *N* = 3<sup>*r*</sup>) with infinite classes of uniform density zero, serving *q* = 2, 3, 5 and any finite or countable family of integer ratios. | **Proved** (deterministic structure) | Paper proof (Phase 81 Thm 2.1) + Finite certificate | [1](#1-the-common-law) |
| C2 | Moving-block lemma, real frequencies, all integer bases, explicit constants uniform in the scale factor β = *q*<sup>*s*</sup>/*N* ∈ (1/*q*,1]. This is the premise D calls (H<sub>C,ℝ</sub>), (H<sub>C,ℤ</sub>). | **Proved** | Paper proof | [3](#3-the-moving-block-lemma) |
| C3 | Simultaneous marginal theorem: on one probability-one event, for each of the three series, every bounded nonconstant integer pattern chosen after the outcome (so every nonempty proper union, with separate patterns per series) and every background *y* ∈ *C*∪{0} gives an absolutely normal number. The signed Machin pair is kept whole. | **Proved** | Paper proof, External inputs (Azuma–Hoeffding, Weyl) | [4](#4-the-simultaneous-marginal-theorem) |
| C4 | Any prescribed finite family of distinct integer ratios; countable family on one law (zero background with *K*<sub>*r*</sub> = o(*r*); compact background by the common schedule of Mixed §1, with a diagonal alternative). | **Proved** | Paper proof | [4.4](#44-finite-and-countable-families) |
| C5 | Polynomial and rational images on each source separately for bounded integer columns, a fixed countable field containing the totals and translations in the prescribed compact set or zero. | Transfer of LS-42 §§4–6 with descent on the common event. | Paper proof | [5](#5-nonlinear-and-rational-images-per-series) |
| C6 | Joint distributions of the three series for one labelling. | **Not proved here.** Marginal normality does not give it (§5.3). D owns it. C supplies the pinned premise of §3. | Open in C, Paper proof in D | [5.3](#53-joint-distributions), [6](#6-comparison-with-d-and-the-interface) |
| C7 | Computable common partition, zero background. (a) Exhaustive LS-39 search on the marginal list. (b) A potential selector on the C-marginal list (three copies of A's one-source family, [§7.4](#74-b-the-potential-selector-on-the-c-marginal-list), written in full). | (a) Paper proof, cost exp(Θ(*m* log log *m*)). (b) Paper proof under A's potential argument (A's method accepted with minor revisions), cost *m*<sup>7+*o*(1)</sup> by the recount of §7.4.8. The [independent complexity review](../../../reviews/phase85/C-complexity.md) of the previous text accepted this exponent for a completed ordinary C-marginal selector and failed the written transfer. The [cost recheck](../../../reviews/phase85/C-complexity-recheck.md) accepted the rewritten count. A's list does **not** cover *q* = 2, 5. D §6's list eventually covers each fixed C-marginal test, and C's list scores no mixed or periodic test. The three selectors use different lists, clocks, windows and scores. **Whether their label functions differ is unproved.** | Paper proof + Finite certificate | [7](#7-computable-common-construction) |
| C8 | Normality of unchanged ln 3, ln 2, π; algebraic independence of the endpoints; thinness (the all-thin problem, [BA-335](../../../docs/barriers.md#ba-335)); uniform rates over bases or patterns. | **Open / not claimed.** | | [8](#8-limits-and-first-open-steps) |

## 1. The common law

*Repair note (Phase 85 C repair, §§1–6 and §§8–9 only).* This revision answers the [C review](../../../reviews/phase85/C-review.md) and the [C complexity review](../../../reviews/phase85/C-complexity.md) for the sections it owns. The schedule is now the common schedule of [Mixed §1](../Mixed/README.md#1-statements-and-schedule) for every compact background, Corollary 4.3 has a corrected monotone schedule and a counterexample to the first version, the integer and nonconstant restrictions of §§4–5 are explicit, the Lemma 3.1(d) cell convention is written out, and §6 compares against the repaired Mixed text. Section 7 and the verdict table of §0 are revised separately and are not changed here.

**Weights.** For odd *m* put

~~~math
a_{2,m}=\frac{2}{m2^m},\quad a_{3,m}=\frac{2}{m3^m},\quad
a_{5,m}=(-1)^{(m-1)/2}\Bigl(\frac{16}{m5^m}-\frac{4}{m239^m}\Bigr).
~~~

The sums are ln 3, ln 2 and π ([LS-42 §1](../../phase84/Transfer/README.md#1-weights-and-shell-law)). The checker compares the partial sums over odd *m* ≤ 261 with 260-digit values of ln 3, ln 2 and an independent π = 4(arctan ½ + arctan ⅓). Each residual lies between half the first omitted term and the tail bound (1.1), so at that precision the residual is the truncation error and not decimal rounding. Write *a*<sub>*q,m*</sub> = *c*<sub>*q*</sub>σ<sub>*m*</sub>(1−ρ<sub>*m*</sub>)/(*mq*<sup>*m*</sup>) with (*c*,σ,ρ) = (2,1,0) for *q* = 2, 3 and (16, (−1)<sup>(*m*−1)/2</sup>, (5/239)<sup>*m*</sup>/4) for *q* = 5. Then |*a*<sub>*q,m*</sub>| ≤ *c*/(*mq*<sup>*m*</sup>). With *T*<sub>*q*</sub> = *c*/(*q*−1), summing the geometric series over all integers above *t* gives, for every integer *t* ≥ 0,

~~~math
\sum_{m>t}|a_{q,m}|\le T_q\,\frac{q^{-t}}{t+1}.\tag{1.1}
~~~

The Machin pair carries one label at each index. For *q* = 5 the magnitude ratio |*a*<sub>*m*−2</sub>/*a*<sub>*m*</sub>| lies in [(127/128)·25*m*/(*m*−2), 25*m*/(*m*−2)] and exceeds 25 (proved in LS-42 §1, checked exactly for odd *m* ≤ 301).

**Law.** Fix a compact *C* ⊂ ℝ of upper box dimension 0 and put *C*<sub>0</sub> = *C*∪{0}. For *r* ≥ 1 let *N* = 3<sup>*r*</sup> and let *H*<sub>*r*</sub> be the natural logarithm of the least size of a 5<sup>−4*N*</sup>-net of *C*<sub>0</sub> by points of *C*<sub>0</sub>. Covering *C*<sub>0</sub> at half the radius and choosing a point of *C*<sub>0</sub> in each nonempty ball gives such a net, and upper box dimension 0 gives *H*<sub>*r*</sub> = o(*N*). **Before the permutations are drawn**, fix a nondecreasing sequence of positive integers *K*<sub>*r*</sub> → ∞ with *K*<sub>*r*</sub> ≥ 3 and

~~~math
K_r\le r/6\ \text{eventually},\qquad K_r\,(H_r+r+1)=o(N).\tag{S$_C$}
~~~

**Common schedule.** We use

~~~math
K_r=\max\Bigl(3,\ \Bigl\lfloor\inf_{j\ge r}\min\Bigl(j^{1/3},\ \sqrt{3^j/(H_j+j+1)}\Bigr)\Bigr\rfloor\Bigr).
~~~

This is the schedule of [Mixed §1](../Mixed/README.md#1-statements-and-schedule), so C and D use the **same law for every compact *C***, not only for *C* = {0}. *Proof of (S<sub>*C*</sub>).* The tail infimum is nondecreasing in *r*. Both entries tend to infinity because *H*<sub>*j*</sub> = o(3<sup>*j*</sup>), so *K*<sub>*r*</sub> → ∞. Eventually the floor is at least 3. From then on *K*<sub>*r*</sub> ≤ *r*<sup>1/3</sup> ≤ *r*/6 (for *r* ≥ 15) and *K*<sub>*r*</sub> ≤ √(*N*/(*H*<sub>*r*</sub>+*r*+1)), hence *K*<sub>*r*</sub>(*H*<sub>*r*</sub>+*r*+1) ≤ √(*N*(*H*<sub>*r*</sub>+*r*+1)) = o(*N*). Moreover *K*<sub>*r*</sub> ≤ *r*<sup>1/3</sup> = o(*r*) eventually, which §4.4 uses for every integer radix. For *C* = {0} one has *H*<sub>*j*</sub> = 0 and both entries increase in *j*. The infimum is therefore the value at *j* = *r*, and *K*<sub>*r*</sub> = max(3, ⌊*r*<sup>1/3</sup>⌋). The checker confirms this with integer roots for *r* ≤ 3000. ∎ The first version of this note used min(*j*/6, ·) in place of min(*j*<sup>1/3</sup>, ·) and wrote “raised to 3” for the maximum with 3. That choice also satisfies (S<sub>*C*</sub>), but for general *C* it does not produce D's law. It is replaced.

Put *w*<sub>*r*</sub> = max(1, ⌊*K*<sub>*r*</sub>/3⌋), *Q*<sub>*r*</sub> = ⌊*N*/*w*<sub>*r*</sub>⌋, *s*<sub>*r*</sub> = *N* − *Q*<sub>*r*</sub>*w*<sub>*r*</sub> < *w*<sub>*r*</sub> and *E*<sub>*r*</sub> = 3*N* − 2*s*<sub>*r*</sub>. Shell *r* is the *N* odd integers *N*+2*k*, 0 ≤ *k* < *N*, of [*N*,3*N*). It consists of *Q*<sub>*r*</sub> consecutive full blocks of *w*<sub>*r*</sub> slots and a remainder from *E*<sub>*r*</sub>. On the product space of independent uniform bijections of {0,…,*w*<sub>*r*</sub>−1} onto each full block put λ(*m*) = the preimage label of *m*, λ(1) = 0, and label the remainder slot *E*<sub>*r*</sub>+2*k* by *k*. **This single λ is used for all sources.** It is exactly the [Phase 81 law](../../phase81/Partitions/README.md#1-definitions-and-quantifier-order) with the schedule (S<sub>*C*</sub>).

**What (S<sub>*C*</sub>) buys.** For *q* ≤ 5, *K* ≤ *r*/6 gives *q*<sup>4*K*</sup> ≤ 5<sup>2*r*/3</sup> < 3<sup>*r*</sup>, that is *q*<sup>2*K*</sup> ≤ √*N*. The cap *r*/6 is a sufficient condition only. At *q* = 5 it is strictly stronger than the per-source condition 5<sup>4*K*</sup> ≤ 3<sup>*r*</sup>, which reads *K* ≤ *r* ln 3/(4 ln 5) ≈ 0.1707*r*. For example ⌊0.17*r*⌋ meets the latter and eventually exceeds *r*/6. For an integer radix *q* the per-source condition is *q*<sup>4*K*</sup> ≤ *N*, and any *K*<sub>*r*</sub> = o(*r*) meets it eventually. For the cube-root schedule the checker finds *K* ≤ *r*/6 from *r* = 18. It finds *q*<sup>4*K*</sup> ≤ *N* from *r* = 8, 12, 18 and ⌊log<sub>*q*</sub> *N*⌋ ≥ *K* + 2*w* from *r* = 4, 5, 8 (*q* = 2, 3, 5), all checked to *r* = 3000. The first stage with a nontrivial permutation is *r* = 216 (*w* = 2).

**Theorem 1.1** (deterministic; Paper proof by [Phase 81 Thm 2.1](../../phase81/Partitions/README.md#2-b1-partition-structure-and-the-common-count), which uses only that *w*<sub>*r*</sub> is nondecreasing and unbounded). For every outcome the sets *D*<sub>*i*</sub> = λ<sup>−1</sup>(*i*) partition the odd integers. Label *i* occurs once in each full block of every shell with *w*<sub>*r*</sub> > *i*, so each *D*<sub>*i*</sub> is infinite. For 3<sup>*r*</sup> ≤ *X* < 3<sup>*r*+1</sup> and *t*<sub>0</sub> = ⌊*r*/2⌋, sup<sub>*i*</sub> #(*D*<sub>*i*</sub>∩[1,*X*]) ≤ 1 + *r* + (3<sup>*t*₀+1</sup>−3)/2 + (3<sup>*r*+1</sup>−3<sup>*t*₀+1</sup>)/(2*w*<sub>*t*₀+1</sub>). The split at *t*<sub>0</sub> charges early shells in full and late shells at one copy per full block plus the remainder, so every class has density zero uniformly in *i*. By monotonicity every index below 3*N* has a label < *w*<sub>*r*</sub>. For the cube-root schedule each fixed class has Θ(*X*/(log *X*)<sup>1/3</sup>) elements, the preceding full shell supplying the lower order. The classes are **not thin** (the method forces at least *X*/log *X* per class), so the original all-thin target is untouched. Monotonicity of *w* is essential: §4.4 records a schedule whose width falls from 3 to 1.

The checker verifies the count chain for *r* ≤ 150. On shells *r* ≤ 5 with artificial widths 2 and 3 it also checks that the labels cover the odd integers once and that every full block carries each label once.

**Why LS-42 cannot be reused unaltered.** LS-42 uses the shell [*q*<sup>*r*</sup>, *q*<sup>*r*+1</sup>) for the index of the series with radix *q*. The odd index 101 lies in [64,128), [81,243) and [25,125) for *q* = 2, 3, 5, so the three block laws interleave and there is no common permutation. With one index shell and radix-dependent observation windows a source of radix *q* sees the **same** blocks, and only its clock changes (§2).

## 2. Observations, cuts and the scale factor β

Fix *q* ∈ {2,3,5}, an integer base *b* ≥ 2 and α = log<sub>*q*</sub> *b*. Then α ≥ log<sub>5</sub> 2 ≈ 0.431. In shell *r* the observations are the integers *n* ≥ 0 with *N* ≤ *x* = α*n* < 3*N*, and there are at most 2*N*/α + 1 of them. Put

~~~math
s=\lfloor\log_q N\rfloor,\quad \beta=\frac{q^s}{N},\quad B_n=2\Bigl\lfloor\frac{x-s}{2}\Bigr\rfloor,\quad
\theta_n=x-s-B_n\in[0,2),\quad l_n=B_n-2K,\ u_n=B_n+K .
~~~

Cuts are computed exactly with integer powers. *B*<sub>*n*</sub> is the largest even *B* with *q*<sup>*s*+*B*</sup> ≤ *b*<sup>*n*</sup>, and *N* ≤ *x* < 3*N* means *q*<sup>*N*</sup> ≤ *b*<sup>*n*</sup> < *q*<sup>3*N*</sup>. Call *n* **retained** if *l*<sub>*n*</sub> ≥ *N* and *u*<sub>*n*</sub> < *E*<sub>*r*</sub>. Let *v* = *x*/*N* ∈ [1,3) and *v*<sub>*n*</sub> its value at *n*.

**Lemma 2.1** (*Paper proof*; finite checks in the checker). Assume (G<sub>*q*</sub>): *K* ≥ 3, *q*<sup>4*K*</sup> ≤ *N* and *s* ≥ *K* + 2*w*. For *q* ∈ {2,3,5} these follow from 3 ≤ *K* ≤ *r*/6, since then *s* ≥ ⌊0.68*r*⌋ ≥ 5*K*/3 ≥ *K* + 2*w*. Items 1–5, 7 and 8 do not use *q*<sup>4*K*</sup> ≤ *N*.

1. *Scale.* *q*<sup>*s*</sup> ≤ *N* < *q*<sup>*s*+1</sup>, so 1/*q* < β ≤ 1. Here β = 1 exactly when *q*<sup>*s*</sup> = 3<sup>*r*</sup>. Among *q* ∈ {2,3,5} that is exactly *q* = 3, checked for 1 ≤ *r* ≤ 3000. For other radices it can happen, for example at *q* = 9 for every even *r*. β is as close to 1/*q* as *q*β − 1 = 0.0008 (*q* = 2, *r* = 2966) and 0.0007 (*q* = 5, *r* = 1903). For *x* = *s* + θ + *B* and *m* = *B* − (2*i*+1) one has *q*<sup>*x*−*m*</sup> = β*N* *q*<sup>θ+1+2*i*</sup>. At *b* = *q* this is the integer identity *q*<sup>*n*−*m*</sup> = *q*<sup>*s*</sup>*q*<sup>θ+2*i*+1</sup>. The checker tests it at *r* = 7, 9, 12. It also tests the rational identity *b*<sup>*n*</sup>*a*<sub>*q,m*</sub>·*m*/(*c*σ<sub>*m*</sub>(1−ρ<sub>*m*</sub>)) = *q*<sup>*s*</sup>*q*<sup>θ+2*i*+1</sup> at *r* = 5, 7, including the Machin factor 1−ρ<sub>*m*</sub>. The LS-42 convention β = 1 is false for *q* = 2, 5.
2. *Parity and edges.* *N* is odd for every shell, so every shell starts at an odd index and there is **no parity shift** between shells. *l*<sub>*n*</sub> and *B*<sub>*n*</sub> are even, so (*l*<sub>*n*</sub>+1−*N*)/2 is an integer slot coordinate. A start fails *l*<sub>*n*</sub> ≥ *N* only if *x* < *N* + *s* + 2*K* + 2. It fails *u*<sub>*n*</sub> < *E*<sub>*r*</sub> only if *s* < *K* + 2*s*<sub>*r*</sub> and *x* ≥ 3*N* − *K* − 2*s*<sub>*r*</sub> + *s*. By lattice spacing α in *x*, in any prefix at most (*s*+3*K*+2+2*s*<sub>*r*</sub>)/α + 2 starts are rejected, and at most (*s*+2*K*+2)/α + 1 of them at the lower edge. Since *B*<sub>*n*</sub> ≤ *x* − *s* < 3*N* − *s*, the condition *s* ≥ *K* + 2*w* gives *u*<sub>*n*</sub> < 3*N* − 2*w* < *E*<sub>*r*</sub>, so then there is **no upper-edge rejection**.
3. *Incomplete ends.* The remainders of earlier shells lie below *N* ≤ *l*<sub>*n*</sub> and are read in the head with their deterministic labels. Only the current remainder is excluded: a retained window lies below it, since *u*<sub>*n*</sub> < *E*<sub>*r*</sub>.
4. *Fresh block.* The *K* odd indices of (*l*<sub>*n*</sub>, *B*<sub>*n*</sub>] are *m* = *B*<sub>*n*</sub>−(2*i*+1), 0 ≤ *i* < *K*, starting at slot *k*<sub>0</sub> = (*l*<sub>*n*</sub>+1−*N*)/2. Round up to a multiple *k*<sub>1</sub> ≤ *k*<sub>0</sub> + *w* − 1 of *w*. Since 2*w* − 1 ≤ *K*, the block *J*<sub>*n*</sub> at slots *k*<sub>1</sub>,…,*k*<sub>1</sub>+*w*−1 is complete. It has first index > *l*<sub>*n*</sub> and lies in (*l*<sub>*n*</sub>, *B*<sub>*n*</sub>−1] ⊂ (*l*<sub>*n*</sub>, *E*<sub>*r*</sub>). Its exponents *i* form a reversed interval *I*<sub>*n*</sub> ⊂ [0,*K*) of *w* integers. Lemma 3.1 holds for any choice of complete blocks inside (*l*<sub>*n*</sub>, *B*<sub>*n*</sub>]. Section 4 uses this deterministic choice, whose permutation is not revealed by F<sub>*l*<sub>*n*</sub></sub>. Blocks reaching toward *u*<sub>*n*</sub> do not work; see [Phase 81 §4(c)](../../phase81/Partitions/README.md#4-the-imported-hypothesis-h_a).
5. *Sign.* For *q* = 5 and *m* = *B* − 1 − 2*i*, (*m*−1)/2 = *B*/2 − 1 − *i*, so σ<sub>*m*</sub> = (−1)<sup>*B*/2−1</sup>(−1)<sup>*i*</sup> (checked for all retained *m*).
6. *Tails.* *b*<sup>*n*</sup> < *q*<sup>*s*+*B*<sub>*n*</sub>+2</sup>. For a retained start *q*<sup>*s*</sup> ≤ *N* ≤ *l*<sub>*n*</sub>+1 ≤ *u*<sub>*n*</sub>+1. Then (1.1) at *t* = *u*<sub>*n*</sub> and at *t* = *l*<sub>*n*</sub> gives

~~~math
b^n\sum_{m>u_n}|a_{q,m}|\le T_q\,q^{2}q^{-K},\qquad
b^n\sum_{m>l_n}|a_{q,m}|\le T_q\,q^{2}q^{2K}.
~~~

For a faster source *j* > *q* in the *q*-clock, *q*<sup>*s*+*B*+2</sup> = *q*<sup>*s*+2+2*K*</sup>*q*<sup>*l*<sub>*n*</sub></sup> gives *b*<sup>*n*</sup>Σ<sub>*m*>*l*<sub>*n*</sub></sub>|*a*<sub>*j,m*</sub>| ≤ *T*<sub>*j*</sub>*q*<sup>2</sup>*q*<sup>2*K*</sup>(*q*/*j*)<sup>*l*<sub>*n*</sub></sup>. The secondary 239-component is inside |*a*<sub>5,*m*</sub>| ≤ 16/(*m*5<sup>*m*</sup>). In the active block it has relative size at most ρ<sub>*N*</sub> = (5/239)<sup>*N*</sup>/4 and costs at most *c*<sub>*q*</sub>*q*<sup>3+2*i*</sup>ρ<sub>*N*</sub> per slot.

7. *Nesting.* Let *p* = ⌈(3*K*+2)/α⌉, the least integer with *b*<sup>*p*</sup> ≥ *q*<sup>3*K*+2</sup>. Then *B*<sub>*n*+*p*</sub> − *B*<sub>*n*</sub> > α*p* − 2 ≥ 3*K*, so *u*<sub>*n*</sub> < *l*<sub>*n*+*p*</sub>. This exact stride is used throughout. A fixed stride 8*K* also separates the cuts whenever 8*K*α ≥ 3*K*+2. For α = log<sub>5</sub> 2, where 3/8 < α < ½, this holds exactly for *K* ≥ 5 (checked to *K* = 5000; for instance 2<sup>48</sup> > 5<sup>20</sup> at *K* = 6). It holds eventually whenever 8α > 3 and fails eventually when 8α < 3, for example at *b* = 2 and *q* ≥ 7.
8. *Hidden blocks.* At most ⌈3*K*/(2*w*)⌉ ≤ 8 full blocks start in (*l*<sub>*n*</sub>, *u*<sub>*n*</sub>]. Equality holds at *K* = 5, and the bound is checked for 3 ≤ *K* ≤ 5000 and independent of *q*. A fixed block start *m* lies in (*l*<sub>*n*</sub>, *u*<sub>*n*</sub>] only if *m* − *K* ≤ *B*<sub>*n*</sub> < *m* + 2*K*, which confines *x* to an interval of length less than 3*K*+2. So at most ⌊(3*K*+2)/α⌋ + 1 retained starts are affected. For *q* ∈ {2,3,5}, α ≥ log<sub>5</sub> 2 > 3/7 and *K* ≥ 3 make this at most 9*K*. The bound 9*K* is special to these radices. At *q* = 16, *b* = 2, *r* = 64, *K* = 6, *w* = 2 the full block at *N*+400 is affected at **72** > 54 retained starts: the nine even centres *B* in [*m*−*K*+1, *m*+2*K*+1) carry eight observations each (checker, exact since 2<sup>*n*</sup> = 16<sup>*n*/4</sup>). The 9*K* count is not used in §§3–4.

*Finite certificate.* The checker enumerates, by incremental exact integer powers, every observation of the 144 cases given by (*r*,*K*,*w*) ∈ {(5,3,1), (5,6,2), (5,9,3), (6,12,4)}, *q* ∈ {2,3,5} and twelve bases. The first is the true schedule value at *r* = 5. The other three are artificial miniatures that violate *q*<sup>2*K*</sup> ≤ √*N*, which items 2–5, 7 and 8 do not need. Over 67,023 retained starts it checks the rejection counts of item 2, the containment and parity of items 2–4, the Machin sign, nesting at the exact stride and the counts of item 8. For item 6 it checks the exact comparisons *q*<sup>*s*</sup> ≤ *N* ≤ *l*<sub>*n*</sub>+1 and *b*<sup>*n*</sup> < *q*<sup>*s*+*B*<sub>*n*</sub>+2</sup>. The two tail bounds and the faster-source tail follow from these algebraically and are not measured separately. At *r* = 5, *K* = 6, *w* = 2 the busiest block is affected at 18, 29, 42 retained starts (*q* = 2, 3, 5 at *b* = 2), never beyond 9*K* (worst measured ratio 8.00*K*).

## 3. The moving-block lemma

For a retained *n* and a real ξ ≠ 0 put

~~~math
M_n(\xi)=\frac1w\sum_{m\in J_n}e\bigl(\xi\,b^n a_{q,m}\bigr),\qquad e(t)=e^{2\pi it}.
~~~

For a real ξ, *M*<sub>*n*</sub>(−ξ) is the complex conjugate of *M*<sub>*n*</sub>(ξ).

**Lemma 3.1** (*Paper proof*; constants explicit). Fix *q* ∈ {2,3,5} (or any integer *q* ≥ 2 with its constants, §4.4), an integer *b* ≥ 2, 0 < δ ≤ *D*<sub>\*</sub> and α = log<sub>*q*</sub> *b*. Put *D*<sub>δ</sub> = *q*² + 2/δ, *U* = 2π*c*<sub>*q*</sub>*q*/(*q*²−1), *C*<sub>1</sub> = 18*qD*<sub>δ</sub> + 18 and

~~~math
C_3=C_1+(\alpha+4)\bigl(4Uq^2(1+\ln q)D_*+3\bigr).
~~~

Assume (G<sub>*q*</sub>) and *N* ≥ α. Take any ξ with δ ≤ |ξ| ≤ *D*<sub>\*</sub>, the same for the whole shell. Take any choice of one complete block *J*<sub>*n*</sub> inside (*l*<sub>*n*</sub>, *B*<sub>*n*</sub>] for each retained *n*. The bound is deterministic, so it holds for every realized sequence of such blocks:

~~~math
\frac1N\sum_{n\ \mathrm{retained}}|M_n(\xi)|
\le \frac{60+26\sqrt{C_3}}{\alpha}K^{-1/8}+\frac3\alpha E_1+\frac{\#\{\text{non-retained}\}}{N},
~~~

~~~math
E_1=\frac{2\pi D_*c_qq^3\,(q^{2K}-1)}{w\,(q^2-1)}\Bigl(\frac{s+2K+1}{N}+\rho_N\Bigr).
~~~

Under (G<sub>*q*</sub>), *w* ≥ *K*/5 gives *E*<sub>1</sub> ≤ 10π*D*<sub>\*</sub>*c*<sub>*q*</sub>*q*<sup>3</sup>(*s*+2*K*+1+*N*ρ<sub>*N*</sub>)/((*q*²−1)*K*√*N*) → 0. So the right side tends to 0 as *K* → ∞. For each fixed *q* and observation base *b* the bound is **uniform in ξ ∈ ±[δ,*D*<sub>\*</sub>], in β, in the shell and in the choice of blocks**.

*Proof.* **(a) Model phase.** For *m* ∈ *J*<sub>*n*</sub>, *b*<sup>*n*</sup>*a*<sub>*q,m*</sub> = *c*σ<sub>*m*</sub>(1−ρ<sub>*m*</sub>)*q*<sup>*x*−*m*</sup>/*m* = *c*σ<sub>*m*</sub>(1−ρ<sub>*m*</sub>) β*N* *q*<sup>θ+1+2*i*</sup>/*m* by Lemma 2.1(1). Replace 1/*m* by 1/*x*. Since *m*, *x* ≥ *N* and |*x*−*m*| = *s* + θ + 2*i* + 1 ≤ *s* + 2*K* + 1, the phase moves by at most 2π|ξ|*c* *q*<sup>3+2*i*</sup>(*s*+2*K*+1)/*N*. Dropping ρ<sub>*m*</sub> ≤ ρ<sub>*N*</sub> costs 2π|ξ|*c* *q*<sup>3+2*i*</sup>ρ<sub>*N*</sub>. Averaging over *w* terms and summing the geometric series Σ<sub>*i*<*K*</sub>*q*<sup>2*i*</sup> = (*q*<sup>2*K*</sup>−1)/(*q*²−1) gives **|** |*M*<sub>*n*</sub>(ξ)| − *w*<sup>−1</sup>|*p*<sub>*I*<sub>*n*</sub></sub>(ξ*t*<sub>*n*</sub>)| **|** ≤ *E*<sub>1</sub>. Here *t*<sub>*n*</sub> = β*q*<sup>θ<sub>*n*</sub></sup>/*v*<sub>*n*</sub>. With τ<sub>*i*</sub> = 1 for *q* = 2, 3 and τ<sub>*i*</sub> = (−1)<sup>*i*</sup> for *q* = 5 (the sign (−1)<sup>*B*/2−1</sup> common to the block only conjugates the sum),

~~~math
p_I(t)=\sum_{i\in I}e\bigl(c_q\,q\,\tau_i\,q^{2i}t\bigr).
~~~

The frequencies λ<sub>*i*</sub> = *c*<sub>*q*</sub>*q*τ<sub>*i*</sub>*q*<sup>2*i*</sup> are distinct nonzero integers, since |λ<sub>*i*</sub>| = *c*<sub>*q*</sub>*q*<sup>2*i*+1</sup> increases (also checked for *K* ≤ 40). So ∫<sub>0</sub><sup>1</sup>|*p*<sub>*I*</sub>|² = |*I*| ≤ *K*, |*p*<sub>*I*</sub>| ≤ *K*, and |*p*<sub>*I*</sub>′| ≤ 2πΣ|λ<sub>*i*</sub>| < *Uq*<sup>2*K*</sup>.

**(b) Mesh.** Let *J*<sub>0</sub> = ⌊√*N*⌋ ≥ √*N*/2. Among the *J*<sub>0</sub>+1 fractional parts of *j*α/2, 0 ≤ *j* ≤ *J*<sub>0</sub>, two lie in the same one of *J*<sub>0</sub> equal bins. This gives integers 1 ≤ *k* ≤ *J*<sub>0</sub> and *a*′ with |*k*α − 2*a*′| < 2/*J*<sub>0</sub> ≤ 4/√*N*. On the progression *n* = *z* + *kj* put Δ = α*k*/*N* (the spacing in *v*), *A*′ = (α − 2*a*′/*k*)*N*/α and *c*<sub>*z*</sub> = 2*a*′*z*/*k* − *s*. Then *c*<sub>*z*</sub> + *A*′*v*<sub>*n*</sub> = *x*<sub>*n*</sub> − *s* − 2*a*′*j* ≡ *x*<sub>*n*</sub> − *s* (mod 2). So θ<sub>*n*</sub> = θ(*v*<sub>*n*</sub>) with θ(*v*) = (*c*<sub>*z*</sub> + *A*′*v*) mod 2, and *t*<sub>*n*</sub> = *T*<sub>*z*</sub>(*v*<sub>*n*</sub>) with *T*<sub>*z*</sub>(*v*) = β*q*<sup>θ(*v*)</sup>/*v*. Moreover Δ(1+|*A*′|) = α*k*/*N* + |*k*α−2*a*′| ≤ (α+4)/√*N*. On [1,3], 1/(3*q*) < *T*<sub>*z*</sub> < *q*² for **every** β ∈ (1/*q*,1]. Write *a* = |*A*′|. The line *c*<sub>*z*</sub> + *A*′*v* crosses at most *a*+1 even integers for *v* ∈ (1,3), so θ has at most *a*+1 interior resets and there are at most *a*+2 smooth pieces. If *A*′ = 0 there is no reset and a single smooth piece. On a piece *T*′ = *Tg*<sub>0</sub> with *g*<sub>0</sub> = *A*′ ln *q* − 1/*v*, and *g*<sub>0</sub>′ = 1/*v*² ∈ [1/9, 1].

**(c) Integral.** Put *G*<sub>*z*</sub>(*v*) = |*p*<sub>*I*</sub>(ξ*T*<sub>*z*</sub>(*v*))|². On a monotone piece substitute *u* = ξ*T*. The range has length at most |ξ|*q*² and is covered by at most |ξ|*q*² + 2 unit periods, so ∫ *G*<sub>*z*</sub> ≤ (|ξ|*q*² + 2)*K*/(|ξ|·min|*T*′|), with the minimum over the piece.

- If *a* ≥ 4, then |*g*<sub>0</sub>| ≥ *a* ln 2 − 1 ≥ *a*/4 and |*T*′| ≥ *a*/(12*q*). Each of at most *a*+2 ≤ 1.5*a* pieces contributes at most 12*qD*<sub>δ</sub>*K*/*a*, and the total is at most 18*qD*<sub>δ</sub>*K*.
- If *a* < 4, the set {|*g*<sub>0</sub>| < *K*<sup>−1/2</sup>} is one interval, since *g*<sub>0</sub> increases at speed at least 1/9. Its length is at most 18*K*<sup>−1/2</sup> and *G* ≤ *K*² there, so it costs at most 18*K*<sup>3/2</sup>. Removing it leaves at most six monotone pieces, counting all cuts at the at most four interior resets, with |*T*′| ≥ *K*<sup>−1/2</sup>/(3*q*). Each costs at most 3*qD*<sub>δ</sub>*K*<sup>3/2</sup>.

Hence ∫<sub>1</sub><sup>3</sup>*G*<sub>*z*</sub> ≤ *C*<sub>1</sub>*K*<sup>3/2</sup>. A floating-point midpoint-rule measurement of this integral at *q* = 2, 3 gives at most 0.4% of the bound over 24 cases. It is not a proof.

**(d) Sum against integral.** Fix a residue *z* and write *v*<sub>*j*</sub> for the samples *v*<sub>*z*+*kj*</sub> in [1,3), spaced by Δ. If this residue has no samples, then Δ ≥ 2, since a grid of smaller spacing meets every interval of length two. The sample sum is zero and the entire integral costs at most 2*K*² ≤ Δ*K*², already covered by the bound below. For a nonempty residue use the **left-sampled half-open cells** [*v*<sub>*j*</sub>, *v*<sub>*j*</sub>+Δ), clipping the last at 3. On a smooth piece |*G*′| ≤ 2*K*·*Uq*<sup>2*K*</sup>|ξ||*T*′| with |*T*′| ≤ *q*²(*a* ln *q* + 1). So the **smooth variation**, the integral of |*G*′| over the smooth part of [1,3], is at most 4*Uq*<sup>2</sup>(1+ln *q*)|ξ|*Kq*<sup>2*K*</sup>(1+*a*). Compare ΔΣ<sub>*j*</sub>*G*<sub>*z*</sub>(*v*<sub>*j*</sub>) with ∫<sub>1</sub><sup>3</sup>*G*<sub>*z*</sub>, using 0 ≤ *G* ≤ *K*²:

- the uncovered initial gap [1, *v*<sub>0</sub>) has length < Δ and costs at most Δ*K*², and the overweight of the last sample, whose cell is clipped, costs at most Δ*K*²;
- for *a* > 0 mark every cell containing a reset in [1,3), a reset at its left endpoint included. There are at most *a*+1 marked cells, each costing at most Δ*K*². A reset at a right endpoint belongs to the next cell and does not change the integral of the preceding one. This also covers a negative slope, where the value at the reset agrees with the left limit and differs from the right limit;
- every unmarked cell lies in one smooth piece and costs at most Δ times the smooth variation of *G* on that cell.

Consequently

~~~math
\Bigl|\Delta\sum_j G_z(v_j)-\int_1^3G_z\Bigr|\le\Delta\Bigl[4Uq^2(1+\ln q)D_*(1+a)Kq^{2K}+(a+3)K^2\Bigr].
~~~

With *a*+3 ≤ 3(1+*a*), *K* ≤ *q*<sup>2*K*</sup>, Δ(1+*a*) ≤ (α+4)/√*N* and *q*<sup>2*K*</sup> ≤ √*N* the right side is at most (α+4)(4*Uq*²(1+ln *q*)*D*<sub>\*</sub> + 3)*K*. Summing over the *k* residues with *k*/Δ = *N*/α, and using *K* ≤ *K*<sup>3/2</sup>,

~~~math
\sum_{N\le\alpha n<3N}|p_I(\xi t_n)|^2\le\frac N\alpha\,C_3K^{3/2}.\tag{3.1}
~~~

All starts, retained or not, are included, which only enlarges the sum.

**(e) Rounding and Cauchy–Schwarz.** Let *J*<sub>1</sub> = ⌈*K*<sup>1/8</sup>⌉ and round both ends of *I*<sub>*n*</sub> down to the grid ⌊*jK*/*J*<sub>1</sub>⌋. At most 2⌈*K*/*J*<sub>1</sub>⌉ ≤ 4*K*<sup>7/8</sup> summands change. After division by *w* ≥ *K*/5 this is at most 20*K*<sup>−1/8</sup> per start. There are at most (*J*<sub>1</sub>+1)² rounded intervals and at most 2*N*/α + 1 ≤ 3*N*/α starts. The sum over starts of the squares at the rounded intervals is at most the sum of (3.1) over all grid intervals. By Cauchy–Schwarz, Σ<sub>*n*</sub>|*p*<sub>*Ĩ*<sub>*n*</sub></sub>(ξ*t*<sub>*n*</sub>)| ≤ (*N*/α)√3 (*J*<sub>1</sub>+1)√*C*<sub>3</sub> *K*<sup>3/4</sup>. Divide by *wN* with *w* ≥ *K*/5 and use (*J*<sub>1</sub>+1)*K*<sup>−1/4</sup> ≤ 3*K*<sup>−1/8</sup>. This gives at most 15√3α<sup>−1</sup>√*C*<sub>3</sub>*K*<sup>−1/8</sup> ≤ 26α<sup>−1</sup>√*C*<sub>3</sub>*K*<sup>−1/8</sup>. The rounding error contributes at most 60α<sup>−1</sup>*K*<sup>−1/8</sup>, the model error (3/α)*E*<sub>1</sub>, and each non-retained start is charged 1. ∎

*What is proved and what is not.* (3.1) is a bound for **one fixed frequency per shell** in the annulus δ ≤ |ξ| ≤ *D*<sub>\*</sub>. A frequency chosen afresh at each observation would need another estimate. The bound is pathwise: it holds for any realized sequence of permissible blocks, including blocks chosen from the label history. Fresh permutation sampling is a separate requirement, used only in §4: the chosen block's permutation must remain uniform and unrevealed given F<sub>*l*<sub>*n*</sub></sub>. The rule of Lemma 2.1(4) provides this. The constants depend on *q*, α, δ and *D*<sub>\*</sub> only. The case β = 1 (*q* = 3) is the LS-42 estimate with shells [*N*,3*N*) instead of [*N*,*qN*), and nothing in the proof distinguishes it from β < 1.

## 4. The simultaneous marginal theorem

### 4.1 Reduction

Fix *q* ∈ {2,3,5}, integers *b* ≥ 2, *h* ≠ 0 and *H* ≥ 1, labels *u* ≠ *v* in {0,1,2,…} and a rational ε > 0. Write *P*(*H*,*u*,*v*) for the set of integer sequences *c* = (*c*<sub>*i*</sub>)<sub>*i*≥0</sub> with sup|*c*<sub>*i*</sub>| ≤ *H* and *c*<sub>*u*</sub> ≠ *c*<sub>*v*</sub>. Every bounded nonconstant integer pattern lies in one of these countably many strata. Let *r*<sub>0</sub>(*u*,*v*) be such that every *r* ≥ *r*<sub>0</sub> satisfies (G<sub>*q*</sub>) and *w*<sub>*r*</sub> > max(*u*,*v*). For such *r*, a restriction *c̄* ∈ ([−*H*,*H*]∩ℤ)<sup>*w*<sub>*r*</sub></sup> with *c̄*<sub>*u*</sub> ≠ *c̄*<sub>*v*</sub>, a net point *y*′ of *C*<sub>0</sub> and a retained *n* put

~~~math
Z_n=e\Bigl(hb^n\bigl(y'+\textstyle\sum_{m\le u_n}\bar c_{\lambda(m)}a_{q,m}\bigr)\Bigr),\qquad A_n=\mathbb E[Z_n\mid\mathcal F_{l_n}],
~~~

where F<sub>*t*</sub> reveals every permutation whose block starts at or before *t*. All labels at indices ≤ *u*<sub>*n*</sub> < 3*N* are < *w*<sub>*r*</sub>, so *Z*<sub>*n*</sub> depends on *c* through *c̄* only. By the **same law for all sources** the filtration is common, but each marginal needs only its own variables.

*Conditional mean.* For the whole shell fix, before any permutation is exposed, a modal value μ of *c̄* (the least one if several) and the least label *v*<sub>\*</sub> with *c̄*<sub>*v*<sub>\*</sub></sub> ≠ μ. The latter exists because *c̄*<sub>*u*</sub> ≠ *c̄*<sub>*v*</sub>. The value μ has multiplicity at least *w*/(2*H*+1). Put ξ = *h*(*c̄*<sub>*v*<sub>\*</sub></sub> − μ), so |*h*| ≤ |ξ| ≤ 2*H*|*h*| and ξ depends only on the restriction. The block *J*<sub>*n*</sub> is fresh at F<sub>*l*<sub>*n*</sub></sub>. Condition further on the other blocks starting in (*l*<sub>*n*</sub>, *u*<sub>*n*</sub>] and on the positions in *J*<sub>*n*</sub> of all labels except the copies of μ and *v*<sub>\*</sub>. The remaining set *S* of *d* ≥ *w*/(2*H*+1) positions is a uniform *d*-subset of *J*<sub>*n*</sub>, and *v*<sub>\*</sub> is uniform on *S*. Using μ as a baseline on *S*, the conditional mean is a unit times *d*<sup>−1</sup>Σ<sub>*m*∈*S*</sub>*e*(ξ*b*<sup>*n*</sup>*a*<sub>*q,m*</sub>). The other hidden blocks contribute factors of modulus at most 1. With inclusion probabilities *d*/*w* and *d*(*d*−1)/(*w*(*w*−1)) the second moment is |*M*|² + (*w*−*d*)(1−|*M*|²)/(*d*(*w*−1)) ≤ |*M*|² + 1/*d* for *M* = *M*<sub>*n*</sub>(ξ). Averaging over the exposures before taking the square root ([Phase 81 Lemma 3.1–Prop. 3.3](../../phase81/Partitions/README.md#3-b4a-the-finite-sampling-lemma), [LS-42 §4](../../phase84/Transfer/README.md#4-permutation-sampling-and-exposure)) gives, at every outcome,

~~~math
|A_n|\le|M_n(\xi)|+\sqrt{(2H+1)/w_r}.\tag{4.1}
~~~

The frequency ξ is fixed across the shell, so Lemma 3.1 with δ = |*h*| and *D*<sub>\*</sub> = 2*H*|*h*| bounds the sum of the first term. The first version wrote the maximum of |*M*<sub>*n*</sub>(*hd*)| over 1 ≤ |*d*| ≤ 2*H*. Lemma 3.1 alone cannot exchange that maximum with the sum over *n*. If the maximum is kept, bound its sum by the sum over the 4*H* differences, which costs a factor 4*H*.

*Martingale.* *V*<sub>*n*</sub> = *Z*<sub>*n*</sub> − *A*<sub>*n*</sub> has |*V*<sub>*n*</sub>| ≤ 2, is F<sub>*u*<sub>*n*</sub></sub>-measurable and is centred at F<sub>*l*<sub>*n*</sub></sub>. Along each residue class mod *p* of Lemma 2.1(7) it is a martingale difference sequence for the successive upper fields. A progression has at most (2*N*/α+1)/*p* + 1 ≤ 2*N*/(3*K*+2) + 2 ≤ *N*/*K* terms on late shells. If a shell prefix exceeds ε*N* in modulus, some progression prefix exceeds ε*N*/*p*. Then one of the four signed components ±Re, ±Im exceeds ε*N*/(√2 *p*). A real centred increment bounded by 2 has conditional exponential moment at most cosh(2*t*) ≤ *e*<sup>2*t*²</sup>. Hence a one-sided threshold *s* on a prefix of length *j* has probability at most exp(−*s*²/(8*j*)) (Azuma–Hoeffding, *External input*: [Zhao, MIT 18.226, Thm 9.2.8](https://ocw.mit.edu/courses/18-226-probabilistic-methods-in-combinatorics-fall-2022/mit18_226_f22_lec18-23.pdf#page=4); locator verified in the [Phase 81 Wave 2 review](../../../reviews/phase81/B-review.md) and not reopened here). Substitute *s* = ε*N*/(√2 *p*), *j* ≤ *N*/*K* and *p* ≤ (5+α)*K*/α. Then take a union over the at most 2*N*/α+1 prefix endpoints (each start ends a prefix of exactly one progression), the four components, the net and the restrictions:

~~~math
\Pr(E_r)\le4\Bigl(\frac{2N}{\alpha}+1\Bigr)\exp\Bigl(H_r+w_r\ln(2H+1)-\frac{\alpha^2}{16(5+\alpha)^2}\,\frac{\varepsilon^2N}{K_r}\Bigr).\tag{4.2}
~~~

For each fixed restriction the bound is computed first, then the union taken. Under (S<sub>*C*</sub>), *K*(*H*<sub>*r*</sub> + *w*ln(2*H*+1) + ln *N*) = o(*N*). So eventually Pr(*E*<sub>*r*</sub>) ≤ exp(−*c*ε²3<sup>*r*</sup>/(2*r*)), which is summable.

*Net, tails.* For *y* ∈ *C*<sub>0</sub> take a net point *y*′ ∈ *C*<sub>0</sub> at distance at most 5<sup>−4*N*</sup>. Since *b*<sup>*n*</sup> = *q*<sup>*x*</sup> < *q*<sup>3*N*</sup> ≤ 5<sup>3*N*</sup>, the phase moves by at most 2π|*h*|5<sup>−*N*</sup>, for **all three sources** with one net. By Lemma 2.1(6) the truncation costs at most 4π|*h*|*H*·*T*<sub>*q*</sub>*q*²*q*<sup>−*K*</sup>. Both bounds are uniform in *y* and in *c* ∈ *P*(*H*,*u*,*v*).

### 4.2 The theorem

Let Ω\* be the intersection, over *q* ∈ {2,3,5}, integers *b* ≥ 2 and *h* ≠ 0, strata (*H*,*u*,*v*) and rational ε > 0, of the events “only finitely many *E*<sub>*r*</sub> occur”. It has probability one by Borel–Cantelli and does not depend on any pattern, union or background.

**Theorem 4.1** (*Paper proof*; External inputs: Azuma–Hoeffding, the Weyl criterion, [Kuipers–Niederreiter Ch. 1 §6 Thm 6.2](https://math.rice.edu/~michael/teaching/426_Spr14/Kuipers_Nied_UD.pdf#page=64), locator verified in Phase 81). Fix *C* and the schedule before the law. Take ω ∈ Ω\*. **After** ω, choose for each *q* ∈ {2,3,5} a bounded nonconstant integer pattern *c*<sup>(*q*)</sup> (possibly different for each *q*, noncomputable, depending on ω), an integer base *b* ≥ 2, a nonzero integer *h* and a background *y* ∈ *C*<sub>0</sub>. Then

~~~math
\frac1M\sum_{n<M}e\Bigl(hb^n\bigl(y+\textstyle\sum_{m}c^{(q)}_{\lambda(m)}a_{q,m}\bigr)\Bigr)\longrightarrow0.
~~~

For each fixed (*b*,*h*) the convergence is uniform in *y* ∈ *C*<sub>0</sub> and in *c* within one stratum *P*(*H*,*u*,*v*). So *y* + Σ<sub>*m*</sub>*c*<sup>(*q*)</sup><sub>λ(*m*)</sub>*a*<sub>*q,m*</sub> is normal in every integer base. In particular, take any nonempty proper union *E*<sub>*S*</sub> of classes, chosen after λ. The three numbers *W*<sub>*q*</sub>(*E*<sub>*S*</sub>) = Σ<sub>*m*∈*E*<sub>*S*</sub></sub>*a*<sub>*q,m*</sub> (*q* = 2,3,5) are each absolutely normal, and so are all their translates by *y* ∈ *C* and the complements ln 3 − *W*<sub>2</sub>, ln 2 − *W*<sub>3</sub>, π − *W*<sub>5</sub>. Word frequencies in each base follow by trigonometric approximation, uniformly in *y*.

*Proof.* Fix ω ∈ Ω\* and the parameters. A shell prefix of Σ*Z*<sub>*n*</sub>(*y*) is bounded by five terms. The excluded starts cost at most (*s*+3*K*+2+2*s*<sub>*r*</sub>)/α + 2 = O(*r*). The tails cost 4π|*h*|*H*T<sub>*q*</sub>*q*²*q*<sup>−*K*</sup>·(2*N*/α+1), and the net term is similar. The centred sum is at most ε*N*. Finally ΣΣ|*A*<sub>*n*</sub>| = *o*(*N*) by (4.1) and Lemma 3.1 at the shell frequency. All five are uniform in *c* ∈ *P*(*H*,*u*,*v*) and *y*. For 3<sup>*R*</sup> ≤ α*M* < 3<sup>*R*+1</sup> the shells started by horizon *M* have Σ<sub>*r*≤*R*</sub>3<sup>*r*</sup> ≤ (3/2)3<sup>*R*</sup> ≤ (3/2)α*M*, and finitely many early shells cost O(1). Letting ε ↓ 0 gives the Weyl means. Normality follows from Weyl's criterion, and the arc-indicator argument of [Phase 80 A4](../../phase80/Selector/README.md#a4-centering-concentration-and-passage-to-all-points) gives frequencies. A union *E*<sub>*S*</sub> has *c* = 1<sub>*S*</sub> ∈ *P*(1,*u*,*v*) with *u* ∈ *S*, *v* ∉ *S*. The complement identity is exact by absolute convergence. ∎

*Quantifier order.* *C*, then (S<sub>*C*</sub>) and the law, then ω ∈ Ω\*, and only then the patterns, unions, backgrounds, bases and frequencies. There is no intersection over uncountably many patterns. Uniformity holds inside a fixed stratum for each fixed (*b*,*h*). Section 8 lists the uniformities that fail.

### 4.3 What the common law adds, and what the marginals do not say

The point of C is that **one** event Ω\* serves the three series at once. Nothing in Theorem 4.1 relates the three numbers *W*<sub>2</sub>(*E*<sub>*S*</sub>), *W*<sub>3</sub>(*E*<sub>*S*</sub>), *W*<sub>5</sub>(*E*<sub>*S*</sub>). Normality of the three marginals is compatible with, for example, the joint sequence (*W*<sub>2</sub>, *W*<sub>2</sub>) having its two coordinates identical. Joint normality therefore needs a separate argument for every nonzero integer character. D provides it ([§6](#6-comparison-with-d-and-the-interface)).

### 4.4 Finite and countable families

**Corollary 4.2** (*Paper proof*; any finite family). Let *Q* be a finite set of integers *q* ≥ 2. Give each the weight 2/(*mq*<sup>*m*</sup>), with (*c*,σ,ρ) = (2,1,0), *T*<sub>*q*</sub> = 2/(*q*−1) and total ln((*q*+1)/(*q*−1)). Optionally use the Machin pair at 5. Under the common schedule of §1, Theorem 4.1 holds for every *q* ∈ *Q* on one event, with these changes.

1. *Per-radix conditions.* Since *K* = o(*r*), (G<sub>*q*</sub>) holds eventually for each *q* ∈ *Q*. Lemma 3.1 and (4.2) hold with constants depending on *q* and α = log<sub>*q*</sub> *b* ≥ log<sub>*q*</sub> 2.
2. *Net radius.* Use radius *Q*<sub>max</sub><sup>−4*N*</sup>, *Q*<sub>max</sub> = max(5, max *Q*), since *b*<sup>*n*</sup> < *q*<sup>3*N*</sup>, and keep the entropy at the same radius. Choose a fixed *d* with 5<sup>3<sup>*d*</sup></sup> ≥ *Q*<sub>max</sub>. A 5<sup>−4·3<sup>*r*+*d*</sup></sup>-net is a *Q*<sub>max</sub><sup>−4*N*</sup>-net, so the log net size at radius *Q*<sub>max</sub><sup>−4*N*</sup> is at most *H*<sub>*r*+*d*</sub>. By monotonicity *K*<sub>*r*</sub> ≤ *K*<sub>*r*+*d*</sub>. Hence the entropy condition at this radius is at most *K*<sub>*r*+*d*</sub>(*H*<sub>*r*+*d*</sub>+*r*+*d*+1) = o(3<sup>*r*+*d*</sup>) = o(*N*).
3. *Incidental items of Lemma 2.1.* Two statements are special to {2,3,5} and neither enters §§3–4. First, β = 1 means *q*<sup>*s*</sup> = 3<sup>*r*</sup>, for example *q* = 9 and *r* even. Second, the count 9*K* of item 8 is replaced by ⌊(3*K*+2)/α⌋+1, which exceeds 9*K* at radix 16. The bound ⌈3*K*/(2*w*)⌉ ≤ 8, the exact stride *p*, the progression length *N*/*K* and the start count 2*N*/α + 1 are unchanged.

A schedule fixed together with the finite list may instead satisfy *q*<sup>4*K*</sup> ≤ *N* for each *q* ∈ *Q* together with the entropy condition at radius *Q*<sub>max</sub><sup>−4*N*</sup>. For *Q* ⊂ {2,3,5} the cap *K* ≤ *r*/6 suffices.

**Corollary 4.3** (*Paper proof*; countably many radices on one law). Let (*q*<sub>*j*</sub>) list countably many integers ≥ 2. Use the common schedule of §1, fixed before the law. Then Theorem 4.1 holds simultaneously for every *q*<sub>*j*</sub>, on the intersection of the countably many events indexed by (*q*,*b*,*h*,stratum,ε). Each radix uses its own net at radius max(5,*q*)<sup>−4*N*</sup>. *Proof.* Apply Corollary 4.2 to each finite set {2,3,5,*q*<sub>*j*</sub>}. Nothing in the schedule depends on the list, and a countable intersection of probability-one events has probability one. For *C* = {0} there is no entropy term and the schedule is max(3, ⌊*r*<sup>1/3</sup>⌋). ∎

*The first version and its repair.* The first version used a diagonal rule. Put *e*<sub>*q*</sub>(*r*) = ⌊inf<sub>*j*≥*r*</sub> min(*j* ln 3/(4 ln *q*), √(3<sup>*j*</sup>/(*H*<sub>*j*</sub>(*q*)+*j*+1)))⌋, with *H*<sub>*j*</sub>(*q*) the log net size at radius *q*<sup>−4·3<sup>*j*</sup></sup>. Choose *r*<sub>1</sub> < *r*<sub>2</sub> < ⋯ with *e*<sub>*q*<sub>*i*</sub></sub>(*r*) ≥ *j* for all *i* ≤ *j* and *r* ≥ *r*<sub>*j*</sub>, and put *J*(*r*) = *j* on [*r*<sub>*j*</sub>, *r*<sub>*j*+1</sub>). The first version then took *K*<sub>*r*</sub> = max(3, min<sub>*i*≤*J*(*r*)</sub> *e*<sub>*q*<sub>*i*</sub></sub>(*r*)) and asserted that *K* is nondecreasing because each *e*<sub>*q*</sub> is. That inference is **false**: a minimum over a growing set can fall when a radix enters. Take *C* = {0} and the list 2, 3, 5, 81 with *r*<sub>1</sub>, …, *r*<sub>4</sub> = 8, 12, 18, 64, which meet the entry thresholds. The envelopes are 24, 15, 10 at *r* = 63 and 25, 16, 10, 4 at *r* = 64. So *K* falls from 10 to 4 and *w* from 3 to 1 (checker, exact integer powers). At *r* = 64 the labels 1 and 2 of earlier shells are no longer current labels, so Theorem 1.1 and the restriction step of §4.1 both fail. The repaired diagonal *K*<sub>*r*</sub> = max(3, *J*(*r*)), with *J* = 0 before *r*<sub>1</sub>, is nondecreasing and tends to infinity. Once *J*(*r*) ≥ max(*i*,3) it is at most *e*<sub>*q*<sub>*i*</sub></sub>(*r*), because *r* ≥ *r*<sub>*J*(*r*)</sub>. This gives *q*<sub>*i*</sub><sup>4*K*</sup> ≤ *N*, *s*<sub>*q*<sub>*i*</sub></sub> ≥ 4*K* ≥ *K* + 2*w*, and *K*(*H*<sub>*r*</sub>(*q*<sub>*i*</sub>)+*r*+1) ≤ √(*N*(*H*<sub>*r*</sub>(*q*<sub>*i*</sub>)+*r*+1)) = o(*N*) for each fixed *i*. The checker confirms monotonicity and these bounds for the example up to *r* = 3000. Either schedule serves the countable list. The common schedule is preferred because it is D's law.

Both corollaries are marginal statements. They say nothing about joint behaviour across ratios.

## 5. Nonlinear and rational images, per series

### 5.1 Which inequalities of LS-42 change

[LS-42 §§2, 4–6](../../phase84/Transfer/README.md) prove the single-source nonlinear transfer on LS-42's own law. Its probability-one events live on other sample spaces and **cannot be intersected** with Ω\*. The tests are therefore run again on the common law. Before the law, fix a countable real field *F* containing ln 3, ln 2 and π. Take LS-42's countable family of total templates. These are the polynomials over *F* and the spliced quotients *P g*<sub>ρ</sub>(*Q*) for rational ρ > 0, each with integers *d*, *H* ≥ 1, a witness pair of labels and a positive rational threshold η for the derivative gap. For each template and each *q* ∈ {2,3,5} the centred estimate (4.2) holds on the common law with two changes. The restriction cost is the **vector** cost *dw* ln(2*H*+1), and the modal multiplicity is at least *w*/(2*H*+1)<sup>*d*</sup>. Intersect these countably many events with Ω\* to obtain Ω\*<sub>5</sub> **before** any columns are chosen. Write *D* = *H*√*d*, and let *G*, *J* bound the gradient and Hessian operator norm of the test on a neighbourhood of the box [−*HT*<sub>*q*</sub>, *HT*<sub>*q*</sub>]<sup>*d*</sup>. The shell enters only in the following places.

| LS-42 inequality | Common-law derivation |
| --- | --- |
| ‖*X*−*R*‖, ‖*L*<sub>*n*</sub>−*R*‖+‖*Y*<sub>*n*</sub>‖ ≤ *DT*<sub>*q*</sub>*q*<sup>1−*N*</sup>/*N*, with *R* = *X*<sub>*N*−1</sub> | the absolute tail beginning **at** index *N*, (1.1) at *t* = *N*−1 |
| *b*<sup>*n*</sup>‖*Y*<sub>*n*</sub>‖ ≤ *DT*<sub>*q*</sub>*q*²*q*<sup>2*K*</sup> | Lemma 2.1(6) at the lower cut, *q*<sup>*s*</sup> ≤ *N* ≤ *l*<sub>*n*</sub>+1 |
| *b*<sup>*n*</sup>\|*f*(*X*)−*f*(*X*<sub>*u*<sub>*n*</sub></sub>)\| ≤ *GDT*<sub>*q*</sub>*q*²*q*<sup>−*K*</sup> | Lemma 2.1(6) at the upper cut |
| *b*<sup>*n*</sup>\|*f*(*X*<sub>*u*<sub>*n*</sub></sub>)−*f*(*L*<sub>*n*</sub>)−∇*f*(*R*)·*Y*<sub>*n*</sub>\| ≤ *JD*²*T*<sub>*q*</sub>²*q*<sup>3−*N*</sup>*q*<sup>2*K*</sup>/*N* in turns, before the character | Taylor's formula keeping the intercept *f*(*L*<sub>*n*</sub>) = *f*(*X*<sub>*l*<sub>*n*</sub></sub>) exact and freezing only the slope at *R*; product of the first two rows |
| oscillation estimate on a moving block | **Lemma 3.1** replaces LS-42 §3 (constants *C*<sub>1</sub>, *C*<sub>3</sub>, β-uniform) |
| separated-derivative sampling | a fixed positive separation η of the frozen derivative along *v*<sub>*u*</sub>−*v*<sub>*v*</sub> gives, for the whole shell, a witness label at gap at least η/4 from the modal column (LS-42 §4) |
| stride, union bound | Lemma 2.1(7) and (4.2), with 2*N*/α+1 starts instead of (*q*−1)*N*/α+1 and entropy *H*<sub>*r*</sub> + *dw* ln(2*H*+1) |

*Descent on this law.* Choose integers *d*, *H* ≥ 1 and integer columns *v*<sub>*i*</sub> ∈ ([−*H*,*H*]∩ℤ)<sup>*d*</sup> after ω. Put *X*<sub>*q*</sub> = Σ<sub>*i*</sub>*v*<sub>*i*</sub>*W*<sub>*q,i*</sub> with *W*<sub>*q,i*</sub> = Σ<sub>λ(*m*)=*i*</sub>*a*<sub>*q,m*</sub>, *V*<sub>*q*</sub> = span{*v*<sub>*i*</sub>−*v*<sub>0</sub>} and *A*<sub>*q*</sub> = *S*<sub>*q*</sub>*v*<sub>0</sub> + *V*<sub>*q*</sub>. Suppose *k* = dim *V*<sub>*q*</sub> > 0. A basis of *k* column differences has a rational left inverse, giving coordinates *t* with *X*<sub>*q*</sub> = *S*<sub>*q*</sub>*v*<sub>0</sub> + *U*<sub>0</sub>*t*. Take a nonzero polynomial relation over *F* at *t* of least degree. It has a nonzero formal partial of smaller degree, nonzero at *t* by minimality. The lifted relation then has nonzero derivative at *X*<sub>*q*</sub> along that column difference. The regular-point estimate at *b* = 2, *h* = 1, *y* = 0 forces a vanishing Weyl mean, while the relation makes every phase 1. So *t* is algebraically independent over *F*. Consequently a denominator nonzero as a polynomial on *A*<sub>*q*</sub> stays nonzero at *X*<sub>*q*</sub>. In characteristic zero a reduced fraction nonconstant on *A*<sub>*q*</sub> has a nonzero partial by coprimality and degree, and its numerator is nonzero at *t*. Choose a dyadic cutoff ρ strictly below |*Q*(*X*<sub>*q*</sub>)|. The splice *g*<sub>ρ</sub> of LS-42 §6 then gives a total C² test agreeing with *P*/*Q* near *X*<sub>*q*</sub>. Rank zero leaves *A*<sub>*q*</sub> a point and no nonconstant test. These are the steps of LS-42 §6, now applied with the events of Ω\*<sub>5</sub>. The [C review §2](../../../reviews/phase85/C-review.md#2-extensions-and-required-restrictions) reconstructed them on this law (cross-model review, not independent human peer review).

**Verdict C5** (*Paper proof* by transfer of LS-42 §§4–6 with the inequalities above). Fix *C*, the common schedule and the countable real field *F* ∋ ln 3, ln 2, π before the law. On Ω\*<sub>5</sub>, for each *q* ∈ {2,3,5} separately, choose after ω integers *d*, *H* ≥ 1, integer columns *v*<sub>*i*</sub> ∈ [−*H*,*H*]<sup>*d*</sup> and *f* = *P*/*Q* with *P*, *Q* polynomials over *F*. Require *Q* to be nonzero as a polynomial on *A*<sub>*q*</sub> and *f* to be nonconstant on *A*<sub>*q*</sub>. Then *Q*(*X*<sub>*q*</sub>) ≠ 0, and *y* + *f*(*X*<sub>*q*</sub>) is absolutely normal for every *y* ∈ *C*<sub>0</sub>. This is a marginal statement for each *q* separately.

*Why each restriction is needed.* **Integer columns.** Real columns, literally allowed by the first version, break the conclusion. At radix 2 put *v*<sub>0</sub> = *W*<sub>2,1</sub>, *v*<sub>1</sub> = −*W*<sub>2,0</sub> and *v*<sub>*i*</sub> = 0 for *i* ≥ 2 (*d* = 1). Both class sums are positive and below 2, so *v*<sub>1</sub> − *v*<sub>0</sub> ≠ 0 and *A*<sub>2</sub> is the whole line. Yet *X*<sub>2</sub> = *W*<sub>2,1</sub>*W*<sub>2,0</sub> − *W*<sub>2,0</sub>*W*<sub>2,1</sub> = 0, so the identity test *f*(*x*) = *x* fails at zero background. **Prescribed backgrounds.** Unrestricted translations would allow *y* = −*f*(*X*<sub>*q*</sub>). **A fixed field.** The coefficient field and the template family must be countable and fixed before the event. **Nonconstant on *A*<sub>*q*</sub>.** A test constant on *A*<sub>*q*</sub> returns a fixed number, for which nothing is claimed.

### 5.2 The all-ones diagonal and constant rows

The pattern *c* ≡ 1 returns *S*<sub>*q*</sub>. Take nonempty complementary unions *E*<sub>*S*</sub>, *E*<sub>*S*<sup>*c*</sup></sub> and the pair (*W*<sub>*q*</sub>(*E*<sub>*S*</sub>), *W*<sub>*q*</sub>(*E*<sub>*S*<sup>*c*</sup></sub>)). An equal-coefficient row (*k*,*k*) gives the character *kS*<sub>*q*</sub>. An unequal row (*k*<sub>1</sub>,*k*<sub>2</sub>) gives the nonconstant integer pattern *k*<sub>1</sub>1<sub>*S*</sub> + *k*<sub>2</sub>1<sub>*S*<sup>*c*</sup></sub>, which cancels on Ω\* by Theorem 4.1. So **on the common event, for nonempty complementary unions**, joint uniform distribution of the pair in base *b* is equivalent to normality of *S*<sub>*q*</sub> in base *b*. For an arbitrary partition only one direction holds: the equal rows show that joint uniformity implies normality of *S*<sub>*q*</sub>. The converse needs the cancellation of every unequal row. Theorem 4.1 excludes constant patterns for this reason.

### 5.3 Joint distributions

Not proved in C. [Mixed](../Mixed/README.md) proves the joint statements on the same law: fixed-label triples, shared proper unions, separate patterns, and polynomial and rational images on the product affine space. It derives its own moving-block estimate in Mixed §3, including the filtered periodic version, and its conditional moment and kernel arguments in Mixed §§4–5. Lemma 3.1 supplies explicit constants for one block, but D does not depend on it. The interface was checked in the [blind D challenge](../../../reviews/phase85/D-independent.md), the [D review](../../../reviews/phase85/D-review.md) and [C review §3](../../../reviews/phase85/C-review.md#3-the-actual-mixed-interface).

## 6. Comparison with D and the interface

D's note was read **after** §§1–4 were derived. The comparison below is against the repaired Mixed text, at the selector revision d3ed4abe and the scope and control revision 9dea859c, following [C review §3](../../../reviews/phase85/C-review.md#3-the-actual-mixed-interface).

**Law and event.** At the same *K*<sub>*r*</sub> both notes give index 1 label zero. They use identical slots, one shared uniform permutation per full block, the same deterministic remainder and revelation of a whole permutation at its first slot. With the common schedule of §1 the law is identical **for every compact *C***, not only for *C* = {0}. Probability-one events of the two notes are intersected only after the law has been identified in this way. The first version's general schedule, built with min(*j*/6, ·), is a different law for general *C* and is withdrawn.

| Item | C (this note) | D ([Mixed §§1–3](../Mixed/README.md)) | Comparison |
| --- | --- | --- | --- |
| Shells, slots | [*N*,3*N*), *N* = 3<sup>*r*</sup>, *N* odd, slots *N*+2*k* | same | identical |
| Blocks and remainder | *w* = max(1,⌊*K*/3⌋), *Q* = ⌊*N*/*w*⌋, *s*<sub>*r*</sub> = *N* − *Qw*, *E*<sub>*r*</sub> = 3*N*−2*s*<sub>*r*</sub> | *w* the same, remainder *t* = *N* mod *w*, *E*<sub>*r*</sub> = 3*N* − 2*t* | identical (*t* = *s*<sub>*r*</sub>) |
| Schedule | (S<sub>*C*</sub>) with the common schedule of §1 | (S): *q*<sup>2*K*</sup> ≤ √*N* per source, *K*(*H*<sub>*r*</sub>+*r*+1) = o(*N*), *K* = o(*r*) for all lists; the same formula | **identical schedule**. The cap *K* ≤ *r*/6 in (S<sub>*C*</sub>) is only a sufficient condition, strictly stronger than D's per-source condition at *q* = 5 (⌊0.17*r*⌋ meets D's and eventually exceeds *r*/6) |
| Net radius | 5<sup>−4*N*</sup> (*Q*<sub>max</sub><sup>−4*N*</sup>) | 5<sup>−4*N*</sup> (*Q*<sup>−4*N*</sup>) | identical |
| Clock | *s* = ⌊log<sub>*q*</sub>*N*⌋, *B* = 2⌊(*x*−*s*)/2⌋, *l* = *B*−2*K*, *u* = *B*+*K* | same, for *L* = *K* | identical |
| Retention | *l* ≥ *N*, *u* < *E*<sub>*r*</sub>; at most (*s*+3*K*+2+2*s*<sub>*r*</sub>)/α+2 rejections; no upper rejection once *s* ≥ *K*+2*w* | same retention; at most (*s*+3*L*+2+2*t*)/α+2 rejections | identical at *L* = *K* |
| Scale, range of *T* | β ∈ (1/*q*,1], *T* ∈ (1/(3*q*),*q*²) | same | identical |
| Mesh | pigeonhole on *J*<sub>0</sub> = ⌊√*N*⌋ bins: \|*k*α−2*a*′\| < 2/*J*<sub>0</sub> | \|*k*α−2*a*\| ≤ 4/√*N* | same consequence Δ(1+\|*A*′\|) ≤ (α+4)/√*N* |
| Integral and variation constants | explicit *C*<sub>1</sub>, *C*<sub>3</sub>, cell convention of §3(d) | O(·), with D's own proof in Mixed §3 | C adds explicit constants for one block; the proofs are independent |
| Martingale stride | *p* = ⌈(3*K*+2)/α⌉, exponent α²/(16(5+α)²) | same stride, “*c*<sub>*q,b*</sub> > 0” | identical |
| Block rule | one complete block inside (*l*,*B*] (Lemma 2.1(4)) | ordinary *L* = *K*; periodic tests with the first *M* complete blocks, residue filters and *L* = *MK* | Lemma 3.1 covers the ordinary case. **Mixed §3 proves the periodic and filtered version itself**, needing *K* = o(*r*) for each fixed *M*. D chooses its blocks deterministically |
| Faster-source tail | Lemma 2.1(6) | (1) of D §2 | identical |
| Computable selector | Exhaustive (§7.3) and marginal potential (§7.4) | Mixed §6: its own list (ordinary *L* = *K* and periodic *L* = *MK*, minimum assigned radix as clock, grid ⌊*j*′*A*/*r*⌋ for 0 ≤ *j*′ ≤ *r*, precision with *K*<sup>3*N*</sup>) | different algorithms. Mixed §6's ordinary list contains every fixed C-marginal test eventually, with an onset depending on the encoded test. C's lists contain no periodic tests. Identity of the labels is unproved ([C complexity §§6–7](../../../reviews/phase85/C-complexity.md#6-coverage-under-revised-d-6-and-cd-compatibility)) |

**Pinned interface for D** (*Paper proof*, §3). For each *q* ∈ {2,3,5}, integer *b* ≥ 2 and 0 < δ ≤ *D*<sub>\*</sub>, **(H<sub>C,ℝ</sub>)** states lim<sub>*r*→∞</sub> sup<sub>δ≤|ξ|≤*D*<sub>\*</sub></sub> *N*<sup>−1</sup>Σ<sub>*n*∈R<sub>*r*</sub>(*q*,*b*)</sub> |*M*<sub>*n*</sub>(ξ)| = 0, one frequency per shell, with the rate *O*(*K*<sub>*r*</sub><sup>−1/8</sup>) + O(*r*/√*N*) and the explicit constants of Lemma 3.1. **(H<sub>C,ℤ</sub>)** restricts ξ to the integers in the same fixed annulus. The supremum is over frequencies held fixed through the shell, as in Lemma 3.1.

**Status at the repaired Mixed text.** The [blind D challenge](../../../reviews/phase85/D-independent.md) predates both builders and identified this premise as missing at dispatch. Mixed §3 now proves the same estimate, its (2), including the filtered periodic version. Neither the one-block nor the periodic premise is open in D, and D's proof does not depend on accepting C §7. The first version of this section listed both as open for D. That was wrong and is withdrawn. Lemma 3.1 is in any case pathwise in the choice of blocks (§3). [C review §3](../../../reviews/phase85/C-review.md#3-the-actual-mixed-interface) reconstructs the periodic mechanism. For a fixed period and *M*, with *L* = *MK*, the same rounding admits every residue filter, and *w* is comparable to *L* for fixed *M*. Each of the *M* fresh factors loses at most 1 − 1/*p*, plus errors summing to o(*N*) over the starts. The product bound follows by telescoping with factors bounded by one. The limsup is taken for each fixed *M* before *M* → ∞, on the same true sums. These mesh bounds at arbitrary fixed *M* need *K* = o(*r*). The common schedule supplies this, but the linear schedule *K* = max(3, ⌊*r*/6⌋) of the exhaustive search in §7 does not.

**The five blind objections and D review R1–R5.** C review §3 finds each objection of the blind D challenge answered in Mixed §§2–5. Formally absent variables are removed after affine restriction and reduction, so (*x*<sub>2</sub>*x*<sub>3</sub>)/*x*<sub>2</sub> uses clock 3 off its pole. A zero derivative at one point does not drop *x*<sub>2</sub>² from *x*<sub>2</sub>² + *x*<sub>5</sub>. The joint restriction counts every source, the intercept includes all faster heads through *l*, and constant rows remain exact translations in the field. The row (1,−1,1) on the 2-clock costs at most 4·2<sup>2*K*</sup>((2/3)<sup>*l*</sup> + 4(2/5)<sup>*l*</sup>) for the two faster tails, by Lemma 2.1(6). A zero first entry switches this example to clock 3. Repeated coordinates can give the zero character value and unit phases. Coefficients in *F*(*C*) use finitely many compact parameters after clearing denominators, with the net cost multiplied by the parameter dimension. At 9dea859c the [D review](../../../reviews/phase85/D-review.md) objections R1–R5 no longer block the interface. The ordinary paired weight needs no radix-239 input.

**Interface verdict.** The C/D law interface passes ([C review](../../../reviews/phase85/C-review.md)). Mixed supplies the stronger random theorem and a separate zero-background algorithm. C contributes the identical law and schedule, explicit one-block constants and the marginal corollaries of §4.4.

## 7. Computable common construction

Zero background, shared law and cube-root schedule *K*<sub>*r*</sub> = max(3, ⌊*r*<sup>1/3</sup>⌋) (hence the A and D §6 schedule), unless said otherwise.

*Revision.* This section replaces the text read by the [independent complexity review](../../../reviews/phase85/C-complexity.md) (reviewed commit `7e1bd0b8`). That review accepted the exponent *m*<sup>7+*o*(1)</sup> for a *completed* ordinary C-marginal selector, found the written §7.4 ("run A's greedy selector with the combined list") incomplete, and found two sentences of §7.2 unsupported. §7.4 now writes the C-marginal selector in full, with every cut, weight, endpoint, precision rule and cost. §7.2 compares it with A and with the current D §6 and separates *selectors* from *outputs*. The [cost recheck](../../../reviews/phase85/C-complexity-recheck.md) accepts that count. For coverage use the stage-216 counterexample below, which supersedes the stagewise comparison in that report. Sections 1–6 incorporate the separate analytic repairs.

### 7.1 Interface: any labelling of the common shape

**Proposition 7.1** (*Paper proof*). Let λ be **any** labelling of the shells in the block shape of §1, in particular one produced by a deterministic selector. Fix a source, base, nonzero integer frequency *h*, positive height bound *H* and centre zero. For a scalar integer restriction of height at most *H* with two distinct values among labels below *w*, let *Z*<sub>*n*</sub> be the truncated phase and *A*<sub>*n*</sub> = E[*Z*<sub>*n*</sub> | frozen past through *l*<sub>*n*</sub>] the finite average over the uniform completions of the blocks starting in (*l*<sub>*n*</sub>, *u*<sub>*n*</sub>] (the lower straddler stays fixed in full, the upper one is permuted in full and read through *u*<sub>*n*</sub>). Then at every shell prefix

~~~math
\Bigl|\sum_{n<t}Z_n\Bigr|\le\Bigl|\sum_{n<t}(Z_n-A_n)\Bigr|+\sum_n|A_n|,\qquad
\sum_n|A_n|\le N\Bigl(\text{Lemma 3.1 bound with }(\delta,D_*)=(|h|,2H|h|)\Bigr)+\#\text{obs}\sqrt{\tfrac{2H+1}{w}},
~~~

The second sum is *o*(*N*) uniformly over these restrictions, histories and prefixes. For an infinite nonconstant pattern, fix two labels with different values. The estimate applies once the width exceeds both indices. There is no common onset over all patterns. Constant restrictions may be scored but do not admit this restoration argument. For example, with the zero restriction all phases and conditional means equal one and the centered sum vanishes. Nonlinear restoration requires the separated derivative stratum of §5.

### 7.2 Three selectors, their lists, and what is claimed

Three different *selection rules* share the schedule, the shells and the block shape of §1. A selector is an algorithm; its **output** is the label function it computes. The table compares the algorithms as written at the reviewed commit (A: [Efficient](../Efficient/README.md) §§1–4; D: [Mixed](../Mixed/README.md) §6; C: §7.4 below).

| Item | A (Efficient) | C-marginal (§7.4) | D (Mixed §6) |
| --- | --- | --- | --- |
| Series | ln 2 only, weights 2/(*m*3<sup>*m*</sup>) | ln 3, ln 2, π (*q* = 2, 3, 5), **one source per test** | inputs of any radix in [2,*K*], mixed rows, periodic totals |
| Clock | *q* = 3, *s* = *r*, α = log<sub>3</sub> *b* > ½ | source *q*, *s*<sub>*q*</sub> = ⌊log<sub>*q*</sub> *N*⌋, α ≥ log<sub>5</sub> 2 | minimum assigned radix, *s* = max{*i* : *q*<sup>*i*</sup> ≤ *N*} |
| Window | *l* = *B*−2*K*, *u* = *B*+*K* | same | ordinary the same; periodic *L* = *MK* in *l* = *B*−2*L*, *u* = *B*+*L* |
| Hidden blocks per start | ≤ 8 | ≤ 8 | ≤ 8 ordinary; 27 in D's own example (*r* = 216, *M* = *K* = 6) |
| Scan, starts per test | *n* < 6*N*, ≤ 4*N*+1 | *n* < 7*N*, < 5*N* | 0 ≤ *n* ≤ 3*NK* |
| Changed starts per block, test | 8*K* | 9*K* | 4*K*<sup>3</sup> |
| Potential step, final bound | 1024*T*′*K*², 5120*T*′*NK* | 1296*T*′*K*², 6480*T*′*NK* | 256*T*′*K*<sup>6</sup>, 16*K*<sup>3</sup>√(*NT*′) per grid sum |
| Grid | 32*r*+1 lengths | 32*r*+1 | *r*+1 |
| Precision | *D* ≥ 4096*r*; cutoff 3<sup>*t*</sup> ≥ *Dr*3<sup>3*N*</sup>(1+*G*) | same *D*; cutoff *q*<sup>*t*</sup> ≥ *T*<sub>*q*</sub>*Dr q*<sup>3*N*</sup>(1+*G*) | same *D*; *K*<sup>3*N*</sup>2<sup>−*h*</sup>, *B*<sub>lip</sub>, box 16*K* |
| Endpoints | ℓ = ln 2 | ln 3, ln 2, π (Machin pair whole) | codes (0,*h*), (1,5), (2,*h*,*p*′,*a*′) |
| Cost status | *N*<sup>7+*o*(1)</sup>, accepted ([A review](../../../reviews/phase85/A-complexity.md)) | *N*<sup>7+*o*(1)</sup> by §7.4.8, [cost accepted](../../../reviews/phase85/C-complexity-recheck.md) | polynomial by the [separate D recheck](../../../reviews/phase85/D-complexity-recheck.md) |

**Relation of A to C.** The *q* = 3 third of the C-marginal list is A's list, test for test: the same cuts (*s*<sub>3</sub> = *r*), weights, templates, box radius *R*<sub>3</sub> = *K*, grid, *D* and cutoff. A's selector is therefore the potential selector of §7.4 restricted to that third. The C-marginal selector adds the *q* = 2 and *q* = 5 thirds to the potential, with the box radii and clocks of §7.4.3–7.4.4. A's restoration (Efficient §§5–6, the ternary mesh) is replaced by Lemma 3.1 for each source. The [A method review](../../../reviews/phase85/A-review.md): at `7e1bd0b8` it accepts the A method with minor revisions. That verdict covers the ternary algorithm and not the other two thirds.

**Coverage.**

- A's list contains no test for *q* = 2 or *q* = 5.
- The C-marginal list contains every fixed test of one source (*q*, *b*, *h*, template, bounded pattern), eventually in *r*.
- D §6 eventually represents each fixed marginal test by assigning all inputs to its source, encoding the source endpoint, choosing the signed-pair convention for Machin and absorbing the integer character into the numerator. The fixed code eventually enters the list and the growing caps admit its base, dimension and height. This says nothing about equality of scores at a particular stage.
- **Stage 216 is a counterexample to stagewise coverage.** Here *K* = 6 and *w* = 2. Common already scores the projection at *q* = *b* = 5, *h* = 1, *d* = 1, with columns (0,1). Mixed takes the first 216 binary strings in length order, of length at most seven. A nonzero template needs two nonempty polynomials because the reciprocal splice vanishes at zero. Each needs at least two bits for a positive term count, one for a coefficient and one for an exponent. The endpoint count and cutoff require two more bits. Even this ten-bit lower bound exceeds seven. Thus all Mixed templates at that stage are zero. See the [independent recheck](../../../reviews/phase85/C-recheck-1.md).
- The C-marginal list contains no mixed row and no periodic test. It does not assign a minimum-radix clock to a mixed assignment, and it has no window *L* = *MK*. **C §7.4 does not score periodic windows.** Scoring it leaves D's mixed and periodic tests uncontrolled (Mixed §7 records the same interface: marginal scores do not supply the mixed-lift hypothesis).

**Withdrawn.** The sentence "A's selector extended to D's list is, in effect, D §6" is false against the actual Mixed note. D §6 uses windows of width *MK*, a grid of *r*+1 lengths, the precision *K*<sup>3*N*</sup>2<sup>−*h*</sup>, completions (*w*!)<sup>*O*(*K*)</sup> and 4*K*<sup>3</sup> changed starts, and its own scores. At *r* = 216, *M* = *K* = 6 a periodic window has width 36, and the retained interval contains 27 block starts. A's eight-block bound is not available there.

**Selectors versus outputs.** The three potentials are different functions of different lists, and the three selectors use different clocks, windows, grids, precision rules and scores. Different rules do not exhibit an index at which the labels differ, and **identity of the three label functions is neither proved nor refuted.** What is known: through *r* = 215 every permutation is the identity, so all three selectors give label 0 on every odd *m* < 3<sup>216</sup>. At *r* = 216 block 1 is the identity for the C-marginal selector, because every retained start has *l*<sub>*n*</sub> ≥ *N* and so *s*<sub>*n*</sub> ≥ 1, and every first-step forecast vanishes (§7.4.3(4), §7.4.5). Any difference of labels starts at block 2 or later. Nothing here computes a genuine label at *r* = 216. The miniature of §7.5 is an artificial finite comparison of three toy lists. It is not a computation of A, C or D.

**One partition serving C and D.** D §6 eventually covers each fixed test in both families, and its [revised cost proof](../../../reviews/phase85/D-complexity-recheck.md) passed independent review. The C-marginal selector of §7.4 is **not** that selector, and its count *N*<sup>7+*o*(1)</sup> is not a count for D §6.

### 7.3 (a) Exhaustive search on the marginal list

**Proposition 7.2** (*Paper proof*; extends [LS-39 §§1–3](../../phase84/Computable/README.md)). Take *K*<sub>*r*</sub> = max(3, ⌊*r*/6⌋) and *w* = ⌊*K*/3⌋ (so *q*<sup>2*K*</sup> ≤ √*N* for *q* ≤ 5; the LS-39 value ⌊*r*/4⌋ violates this at *q* = 5), identity permutations for *r* < 18, and at each stage the LS-39 search over **all** (*w*!)<sup>*Q*</sup> tuples of current blocks, for the finite test list of LS-39 (bases ≤ *r*, |*h*| ≤ *r*, dimension ≤ *r*, heights ≤ *r*) with **all inputs of a test on one source**, that is, three copies of the list. A mixed assignment of inputs to clocks would need a clock rule and a mixed mean bound that C does not supply (§7.2). The checker's majorant below carries the larger factor 3<sup>*d*</sup> and so bounds three copies *a fortiori*. Use the templates, cuts and rational phase surrogates of §§7.4.2–7.4.4 with zero centre, replacing the dimension and height caps by *r* and using radius *T*<sub>*q*</sub>*r* for the derivative bound. Keep the present window parameter *K*. For each tuple compute the exact rational centered surrogate sums over all retained prefixes by averaging over all completions at the lower cut. Use the maximum squared modulus over tests and prefixes as the score, taking zero for an empty list. Choose the lexicographically first minimizing tuple in slot order. Then for every frozen past all true centered sums have modulus at most 2*N*/*r* from stage 18.

*Proof.* On the finite product of current permutations, apply (4.2) to the true centered phases with the source-specific stride from Lemma 2.1(7) and ε = 1/*r*. Since α ≥ log₅ 2 > 3/7, the exponent is at least *N*/(2600*Kr*²). There are at most *Pᵣ* = 4(5*N*+1)*Tᵣ* events, where *Tᵣ* counts the three copies of the finite family. Bounding each dimension by its largest term and using *w* ≤ *r*/18 and log(2*r*+1) ≤ *r*/4 gives

~~~math
\log P_r\le\log 48+2r\log 3+4\log r+r^3/72
< r^3/40 < N/(2600Kr^2).
~~~

Indeed the first three terms sum to less than 3.2*r* at 18 and their ratio to *r* decreases. For the last inequality use *K* ≤ *r*/6, 240·3¹⁸ > 2600·18⁶ and the increase of 3ʳ/*r*⁶. Thus some tuple has every true centered sum bounded by *N*/*r*. By §7.4.4 each surrogate costs at most 13/*D* per phase and twice that after centering. Over fewer than 5*N* starts this costs at most 130*N*/*D*. Compare the chosen tuple to the good one using the rational score and allow this error twice. Since *D* ≥ 4096*r*, the resulting bound is below 2*N*/*r*. Proposition 7.1 restores the means on the stated nonconstant strata. ∎

*Cost.* As LS-39: Θ(*N* log *w*) bits in the exponent, exp(Θ(*m* log log *m*)) bit time at the odd index *m*. This **is** the exhaustive strategy the dispatch asks to test against, and the slower fallback of §7.4.

*Verdict.* There is a total algorithm giving **one** labelling that controls the centered sums of every listed test on the three clocks. Restoration gives Theorem 4.1 at zero background for every bounded nonconstant integer pattern once its disagreement is visible. Nonlinear restoration needs the derivative separation in §5. Constant tests receive only centered control. Its eventual schedule *K* = ⌊*r*/6⌋ does not meet the sublinear growth condition for D’s periodic tests. It does not use A.

### 7.4 (b) The potential selector on the C-marginal list

This subsection is the algorithm. Every decision is an exact integer or rational comparison, and the angle is rounded to a multiple of 1/*D* by an exact floor. "Source *q*" means *q* ∈ {2,3,5}.

**Proposition 7.3** (*Paper proof*, resting on [A §§2–3](../Efficient/README.md#3-selection-and-all-prefixes), whose method is accepted with minor revisions by [A-review](../../../reviews/phase85/A-review.md) and whose bit cost is accepted by [A-complexity](../../../reviews/phase85/A-complexity.md); the transfer to this list is what §7.4.1–7.4.8 supply, and the [complexity recheck](../../../reviews/phase85/C-complexity-recheck.md) accepts this cost). The algorithm of §7.4.6 is total and deterministic. For every shell *r* ≥ 216 and every frozen past, every centered surrogate grid sum of every test has modulus at most √(6480*T*′*KN*), and every prefix of every test has centered sum at most *Ne*<sub>*r*</sub> with *e*<sub>*r*</sub> < 2/*r*. For *r* < 216 every centered term vanishes. Its stage costs *N*<sup>7+*o*(1)</sup> bit operations and *O*(*N*²*P*<sub>*r*</sub>) bits of workspace. A query *λ*(*m*) costs *m*<sup>7+*o*(1)</sup> bit operations from a cold start and *m*<sup>2+*o*(1)</sup> workspace. The cost is polynomial in the numerical index, exponential in its binary length, and not claimed for the binary length.

#### 7.4.1 Shell data

For *r* ≥ 1 put *N* = 3<sup>*r*</sup>, *K* = max(3, ⌊*r*<sup>1/3</sup>⌋) by integer cubes, *w* = ⌊*K*/3⌋, *Q* = ⌊*N*/*w*⌋, *s*<sub>*r*</sub> = *N* − *Qw*, *E* = 3*N* − 2*s*<sub>*r*</sub> = *N* + 2*Qw*, and *D* = the least power of two at least 4096*r*. Block *j* (1 ≤ *j* ≤ *Q*) has first slot *m*<sub>*j*</sub> = *N* + 2*w*(*j*−1) and slots *m*<sub>*j*</sub>, *m*<sub>*j*</sub>+2, …, *m*<sub>*j*</sub>+2(*w*−1). Slot 1 has label 0. The remainder slot *E*+2*k* has label *k* (0 ≤ *k* < *s*<sub>*r*</sub>) and is excluded from the current shell’s observations. Later shells read it as part of the stored history. If *w* = 1 (exactly 1 ≤ *r* < 216) the shell is *N* zeros. At *r* = 216: *K* = 6, *w* = 2, *D* = 2<sup>20</sup>, *Q* = ⌊3<sup>216</sup>/2⌋.

*Weights and endpoints.* For odd *m*, *a*<sub>*q,m*</sub> is the weight of §1 (both Machin factors at the same index for *q* = 5, with the sign (−1)<sup>(*m*−1)/2</sup>). Put *c*<sub>2</sub> = *c*<sub>3</sub> = 2, *c*<sub>5</sub> = 16, *T*<sub>*q*</sub> = *c*<sub>*q*</sub>/(*q*−1), so (*T*<sub>2</sub>, *T*<sub>3</sub>, *T*<sub>5</sub>) = (2, 1, 4), and *R*<sub>*q*</sub> = *T*<sub>*q*</sub>*K*. The endpoints are ℓ<sub>2</sub> = ln 3, ℓ<sub>3</sub> = ln 2, ℓ<sub>5</sub> = π. By (1.1), Σ<sub>*m*>*t*</sub>|*a*<sub>*q,m*</sub>| ≤ *T*<sub>*q*</sub>*q*<sup>−*t*</sup>/(*t*+1), and in particular Σ<sub>*m*</sub>|*a*<sub>*q,m*</sub>| ≤ *T*<sub>*q*</sub> and |ℓ<sub>*q*</sub>| ≤ *T*<sub>*q*</sub>.

#### 7.4.2 The test list

A **test** is a tuple (*q*, *b*, *h*, *d*, *e*, *V*) with the following ranges.

- the source *q* ∈ {2,3,5};
- the base 2 ≤ *b* ≤ *r*, and the frequency *h* with 1 ≤ |*h*| ≤ *r* (both signs);
- the dimension 1 ≤ *d* ≤ *K*, and the template index 1 ≤ *e* ≤ *r*;
- the restriction *V* = (*v*<sub>0</sub>, …, *v*<sub>*w*−1</sub>) with every *v*<sub>*i*</sub> ∈ [−*K*,*K*]<sup>*d*</sup> ∩ ℤ<sup>*d*</sup>, including constant restrictions. Labels in earlier shells are also < *w*, by monotonicity of *w*.

The centre is *y*′ = 0. The template *e* = 1 is the projection *f* = *x*<sub>1</sub>. For *e* ≥ 2 take the (*e*−1)-th finite binary string in order of length, then lexicographically with 0 < 1, starting with the empty string, and parse it **exactly as in [Efficient §1](../Efficient/README.md#1-the-finite-family)**: a natural *k* is 1<sup>*k*</sup>0, a signed *c* is the natural 2*c* if *c* ≥ 0 and −2*c*−1 otherwise, a polynomial is a term count followed by a signed coefficient and *d*+1 natural exponents in (*z*, *x*<sub>1</sub>, …, *x*<sub>*d*</sub>) for each term, then two polynomials *P*, *Q* and a natural *j* are read in order, and any failure replaces the template by zero. With *a* = 2<sup>−*j*</sup> put *f*(*z*,*x*) = *P*(*z*,*x*)·*g*<sub>*a*</sub>(*Q*(*z*,*x*)), where *g*<sub>*a*</sub>(*t*) = 1/*t* for |*t*| ≥ *a*, and *g*<sub>*a*</sub>(*t*) = (3*v* − 3*v*<sup>3</sup> + *v*<sup>5</sup>)/*a* with *v* = *t*/*a* for |*t*| < *a*. The two branches agree through second order at |*t*| = *a*. The variable *z* stands for the endpoint ℓ<sub>*q*</sub> of the test's source. The algorithm never tests an identity over a field. The strings have length at most ⌊log<sub>2</sub> *r*⌋, so term counts, degrees, coefficients and *j* are at most *r*, and 1/*a* ≤ *r*.

*Count.* With *S*<sub>1</sub> = Σ<sub>*d*=1</sub><sup>*K*</sup> (2*K*+1)<sup>*dw*</sup> and one centre,

~~~math
T_r=3\cdot 2r\,(r-1)\cdot r\cdot S_1=6r^2(r-1)S_1 .
~~~

A purely marginal list is three copies of the one-source family: the factor is 3, not the factor 3<sup>*d*</sup> of the previous text, which assigned each of *d* inputs to a clock without a clock rule for mixed assignments. At *r* = 216 the two sums are 3*S*<sub>1</sub> = 70310292601770 and Σ 3<sup>*d*</sup>(2*K*+1)<sup>*dw*</sup> = 17017869872577756, a ratio 242.04. Tests are streamed by a mixed-radix counter in the order *q*, *b*, *h*, *d*, *e*, *V*.

#### 7.4.3 Cuts, retained starts and block counters

For a pair (*q*, *b*) scan the integers *n* = 0, 1, 2, … while *b*<sup>*n*</sup> < *q*<sup>3*N*</sup>, keeping those with *q*<sup>*N*</sup> ≤ *b*<sup>*n*</sup> (this is *N* ≤ *x* < 3*N* for *x* = *n* log<sub>*q*</sub> *b*). Since *b*<sup>*n*</sup> ≥ 2<sup>*n*</sup> and *q* ≤ 5, the scan ends before *n* = 3*N* log<sub>2</sub> 5 < 7*N*. Put *s*<sub>*q*</sub> = max{*i* ≥ 0 : *q*<sup>*i*</sup> ≤ *N*} (so *s*<sub>3</sub> = *r*) and let *B*<sub>*n*</sub> be the largest even *B* ≥ 0 with *q*<sup>*s*<sub>*q*</sub>+*B*</sup> ≤ *b*<sup>*n*</sup>. Put *l*<sub>*n*</sub> = *B*<sub>*n*</sub> − 2*K* and *u*<sub>*n*</sub> = *B*<sub>*n*</sub> + *K*. The start *n* is **retained** iff *l*<sub>*n*</sub> ≥ *N* and *u*<sub>*n*</sub> < *E*. Order the retained starts increasingly, let *L* be their number, and put

~~~math
s_n=\Bigl\lfloor\frac{l_n-N}{2w}\Bigr\rfloor+1,\qquad
t_n=\Bigl\lfloor\frac{u_n-N}{2w}\Bigr\rfloor+1,
~~~

the numbers of blocks starting at or below *l*<sub>*n*</sub> and *u*<sub>*n*</sub>. Then 1 ≤ *s*<sub>*n*</sub> ≤ *t*<sub>*n*</sub> ≤ *Q* because *N* ≤ *l*<sub>*n*</sub> < *u*<sub>*n*</sub> < *E*. The table of (*s*<sub>*n*</sub>, *t*<sub>*n*</sub>) is computed once per (*q*, *b*) by exact integer powers, and stored in *O*(*N* log *N*) bits. Every integer comparison is exact. The following bounds are independent of α = log<sub>*q*</sub> *b* ≥ α<sub>min</sub> = log<sub>5</sub> 2:

1. **Starts.** *L* ≤ 2*N*/α<sub>min</sub> + 1 < 5*N* for *N* ≥ 3.
2. **Hidden blocks.** Block starts are 2*w* apart and (*l*<sub>*n*</sub>, *u*<sub>*n*</sub>] has length 3*K*, so *t*<sub>*n*</sub> − *s*<sub>*n*</sub> ≤ ⌈3*K*/(2*w*)⌉ ≤ 8, using *w* ≥ *K*/5.
3. **Affected starts.** A block with first slot *m*<sub>*j*</sub> changes the forecast of a start only if *l*<sub>*n*</sub> < *m*<sub>*j*</sub> ≤ *u*<sub>*n*</sub>. Then *m*<sub>*j*</sub> − *K* ≤ *B*<sub>*n*</sub> < *m*<sub>*j*</sub> + 2*K*, which confines *x* to an interval of length 3*K*+2. So at most (3*K*+2)/α<sub>min</sub> + 1 ≤ 9*K* starts of one test are affected by one block, for *K* ≥ 3. The stride criterion of Lemma 2.1(7) is separate from this count. For the slowest clock 2⁴⁰ > 5¹⁷ and 2⁸ > 5³, so the sufficient comparison for stride 8*K* holds from *K* = 5. Failure of that comparison for 3 and 4 does not imply failure of nesting. At *K* = 3, rounding to even centres gives a difference of at least 10, exceeding 9.
4. **First block.** Block 1 starts at *N* ≤ *l*<sub>*n*</sub>, so *s*<sub>*n*</sub> ≥ 1 on every retained start.

*Checked against the checker.* [checker.py](checker.py) enumerates these cuts by exact integer powers on 144 (*q*, *b*, *r*, *K*, *w*) cases with 67,023 retained starts, and verifies items 2–3 there (hidden blocks ≤ 8, affected starts ≤ 9*K*, worst ratio 8.00), the identity ⌈3*K*/(2*w*)⌉ ≤ 8 for 3 ≤ *K* ≤ 5000, the schedule through *r* = 3000 (first *w* = 2 at *r* = 216), and log<sub>5</sub> 2 < ½. Items 1 and 4 are the displayed inequalities and are not separately enumerated.

#### 7.4.4 The phase surrogate and its precision

Fix a test, a retained start *n*, and a labelling κ of the slots of the current shell through *u*<sub>*n*</sub> inclusively (a **completion**; the labels of earlier shells are read from the stored history). Define the exact rational coordinates

~~~math
x_k=\sum_{m\le u_n}a_{q,m}\,(v_{\kappa(m)})_k,\qquad 1\le k\le d,
~~~

the sum running over odd *m*, with κ(1) = 0. All *x*<sub>*k*</sub> and *z* lie in [−*R*<sub>*q*</sub>, *R*<sub>*q*</sub>], since the entries are at most *K*, Σ|*a*<sub>*q,m*</sub>| ≤ *T*<sub>*q*</sub> and |ℓ<sub>*q*</sub>| ≤ *T*<sub>*q*</sub> ≤ *R*<sub>*q*</sub>. The box radius is **source-dependent**: *R*<sub>2</sub> = 2*K*, *R*<sub>3</sub> = *K*, *R*<sub>5</sub> = 4*K*.

*Derivative bounds.* For a polynomial, add |*c*|*R*<sub>*q*</sub><sup>*k*</sup>(1, *k*, *k*(*k*−1)) for each term of total degree *k*, giving a triple (value, sum of absolute first partials, sum of absolute second partials). If *Q* has triple *U*, the regularized inverse has triple (7/*a*, 17*U*<sub>1</sub>/*a*², 38*U*<sub>1</sub>²/*a*³ + 17*U*<sub>2</sub>/*a*²), valid on both branches of *g*<sub>*a*</sub>. Triples multiply by (*U*<sub>0</sub>*V*<sub>0</sub>, *U*<sub>1</sub>*V*<sub>0</sub> + *U*<sub>0</sub>*V*<sub>1</sub>, *U*<sub>2</sub>*V*<sub>0</sub> + 2*U*<sub>1</sub>*V*<sub>1</sub> + *U*<sub>0</sub>*V*<sub>2</sub>), and the projection has triple (*R*<sub>*q*</sub>, 1, 0). Let *G* be the middle entry for *f*. It is a rational with denominator a power of two and *P*<sub>*r*</sub> bits.

*Endpoint cutoff.* Let *t*<sub>*q*</sub> be the least integer *t* ≥ 0 with

~~~math
T_q\,D\,r\,q^{3N}(1+G)\le q^{t},
~~~

and put *z*<sub>*q*</sub> = Σ *a*<sub>*q,m*</sub> over odd *m* ≤ *t*<sub>*q*</sub>, a rational.

Retention gives *b*<sup>*n*</sup> < *q*<sup>3*N*</sup>, and (1.1) gives |ℓ<sub>*q*</sub> − *z*<sub>*q*</sub>| ≤ *T*<sub>*q*</sub>*q*<sup>−*t*<sub>*q*</sub></sup>. Hence |*h*|*b*<sup>*n*</sup>|*f*(ℓ<sub>*q*</sub>, *x*) − *f*(*z*<sub>*q*</sub>, *x*)| ≤ *rq*<sup>3*N*</sup>*GT*<sub>*q*</sub>*q*<sup>−*t*<sub>*q*</sub></sup> < 1/*D* along the box segment. Here *t*<sub>*q*</sub> = 3*N* + *O*(log(*T*<sub>*q*</sub>*Dr*(1+*G*))) = 3*N* + *P*<sub>*r*</sub>. For the projection (*G* = 1) at *r* = 216, where *D* = 2<sup>20</sup>, the cutoffs are *t*<sub>2</sub> = 3*N*+30, *t*<sub>3</sub> = 3*N*+19 and *t*<sub>5</sub> = 3*N*+14. A linear test (*e* = 1) does not contain *z*, so its slot sum through *u*<sub>*n*</sub> is already an exact rational and the only approximation is the angle. The earlier ternary cutoff 3<sup>*t*</sup> ≥ *Dr*3<sup>3*N*</sup>(1+*G*) is **not** valid on the other two sources, since *b*<sup>*n*</sup> < *q*<sup>3*N*</sup> can be as large as 5<sup>3*N*</sup>. The 5<sup>3*N*</sup> bound would also be a valid, slightly larger, replacement.

*Rational turn and angle.*

1. The turn is τ = *h b*<sup>*n*</sup> *f*(*z*<sub>*q*</sub>, *x*), evaluated exactly in ℚ, with the outer branch 1/*Q* at |*Q*| = *a*. Reduce *y* = τ − ⌊τ⌋ ∈ [0,1), also for negative τ. The turn error against the true endpoint is below 1/*D*.
2. Let π̃ = 16 Σ<sub>*i*<*J*</sub> (−1)<sup>*i*</sup>5<sup>−(2*i*+1)</sup>/(2*i*+1) − 4 Σ<sub>*i*<*J*</sub> (−1)<sup>*i*</sup>239<sup>−(2*i*+1)</sup>/(2*i*+1) with *J* the least positive integer for which 16/((2*J*+1)5<sup>2*J*+1</sup>) + 4/((2*J*+1)239<sup>2*J*+1</sup>) ≤ 1/(2*D*) (so *J* = 5 at *r* = 216). This π̃ evaluates the *angle* of the exponential. It is independent of the endpoint ℓ<sub>5</sub> = π of the series.
3. Put ϑ = ⌊2*D* π̃ *y*⌋/*D* ∈ [0,7), take the least *k* ≥ 7 with 7<sup>*k*+1</sup>/(*k*+1)! ≤ 1/*D* (*k* = 28 at *r* = 216), evaluate Σ<sub>ν≤*k*</sub> (*i*ϑ)<sup>ν</sup>/ν! exactly, and floor its real and imaginary parts separately to multiples of 1/*D*. The result is the surrogate Ẑ<sub>*n*</sub>(κ).

Then |Ẑ<sub>*n*</sub>| ≤ 2 and |Ẑ<sub>*n*</sub> − *e*(τ<sub>true</sub>)| ≤ (8+1+1+1+2)/*D* = 13/*D*, with the five terms from the turn, the angle approximation, the angle floor, the Taylor remainder and the component floors, exactly as in Efficient §2. No transcendental comparison is needed and there is no accuracy search near a pole or a grid boundary.

#### 7.4.5 Forecasts and the potential

A **node** is the tuple of permutations chosen for blocks 1, …, *j*. For a retained start *n* of a test the forecast of *Y*<sub>*n*</sub> = *Z*<sub>*n*</sub> − *A*<sub>*n*</sub> at a node of length *j* is

| Disclosure | Forecast |
| --- | --- |
| *j* ≤ *s*<sub>*n*</sub> | 0 |
| *s*<sub>*n*</sub> < *j* < *t*<sub>*n*</sub> | mean of Ẑ<sub>*n*</sub> over the uniform completions of blocks *j*+1, …, *t*<sub>*n*</sub>, minus *A*<sub>*n*</sub> |
| *j* ≥ *t*<sub>*n*</sub> | Ẑ<sub>*n*</sub> − *A*<sub>*n*</sub> |

where *A*<sub>*n*</sub> is the mean of Ẑ<sub>*n*</sub> over the uniform completions of blocks *s*<sub>*n*</sub>+1, …, *t*<sub>*n*</sub>, with blocks 1, …, *s*<sub>*n*</sub> as in the node and every later choice of the node **undone**. A lower straddler (first slot ≤ *l*<sub>*n*</sub>) stays fixed in full. An upper straddler is permuted in full and read through *u*<sub>*n*</sub>. Blocks starting above *u*<sub>*n*</sub> are not read, and no retained start reads the remainder. Every mean is an exact rational with denominator dividing *D*(*w*!)<sup>8</sup>. Each forecast needs at most two joint averages of at most (*w*!)<sup>8</sup> surrogate evaluations.

For a test with *L* retained starts use the distinct prefix lengths ⌊*kL*/(32*r*)⌋, 0 ≤ *k* ≤ 32*r*, which include 0 and *L*. A **pair** π is a test with one of its prefix lengths *L*<sub>π</sub>. Let *T*′ be the number of pairs, so *T*′ ≤ (32*r*+1)*T*<sub>*r*</sub>. Write *F*<sub>*j,n*</sub> for the forecast of *Y*<sub>*n*</sub> at a node of length *j* (the table above) and put

~~~math
M_{j,\pi}=\sum_{n\le L_\pi}F_{j,n},\qquad \Phi_j=\sum_\pi|M_{j,\pi}|^2,
~~~

where *n* in this sum indexes positions in the ordered retained list. The computation is exact. The real and imaginary parts of each *M*<sub>*j*,π</sub> are integers over *D*(*w*!)<sup>8</sup>, and Φ<sub>*j*</sub> is an integer over *D*²(*w*!)<sup>16</sup>. Every start with *s*<sub>*n*</sub> < *j* contributes to *M*<sub>*j*,π</sub>, but only the starts with *s*<sub>*n*</sub> < *j* ≤ *t*<sub>*n*</sub> change from step *j*−1 to *j*.

#### 7.4.6 Selection

~~~text
label(m):                                      # reject unless m is positive and odd
    history = [0]                              # slot 1
    for r = 1 through floor_log_3(m):          # integer powers, shells in order
        compute N, K, w, Q, s_r, E, D          # 7.4.1
        if w == 1: append N zeros to history and continue
        node = ()
        for j = 1 through Q:
            best = infinity
            for p in permutations of 0..w-1 in lexicographic order:
                score = Phi_j(node followed by p; read-only history)   # 7.4.5
                if score < best: best = score; winner = p              # strict: first minimum wins
            extend node by winner
        append the flattened node, then 0..s_r-1, to history
    return history[(m-1)/2]                    # zero-based
~~~

`Phi_j` loops over the sources *q* = 2, 3, 5, the bases, the frequencies, the dimensions, the templates and the restrictions, then over the prefix lengths, and accumulates *M*<sub>*j*,π</sub> by scanning the first *L*<sub>π</sub> retained starts. Trials never modify their parent. History is read from the stored tape, and the recursion *λ*(·) is never called while scoring. The algorithm does not look at the queried slot except to stop after shell *R* = ⌊log<sub>3</sub> *m*⌋, so repeated queries agree.

#### 7.4.7 The potential bound and the budget

*Martingale identity.* The mean of the child forecasts over the *w*! children equals the parent forecast, by grouping equal-size sets of completions. The conditional cross terms of |*M*<sub>*j*,π</sub>|² therefore have mean zero, with no independence between tests required, and

~~~math
\mathbb E[\Phi_j\mid\mathcal F_{j-1}]=\Phi_{j-1}+\sum_\pi\mathbb E\bigl[|\Delta M_{j,\pi}|^2\mid\mathcal F_{j-1}\bigr].
~~~

By §7.4.3(3) a change at step *j* involves at most 9*K* starts per test, each changing by at most 4 (the difference of two means of surrogates of modulus ≤ 2). Hence |Δ*M*<sub>*j*,π</sub>| ≤ 36*K* and

~~~math
\mathbb E[\Phi_j\mid\mathcal F_{j-1}]\le\Phi_{j-1}+1296\,T'K^2 .
~~~

The least score is at most this average. With Φ<sub>0</sub> = 0 and *Q* ≤ *N*/*w* ≤ 5*N*/*K* (as *w* ≥ *K*/5) the selected leaf has Φ<sub>*Q*</sub> ≤ 6480*NT*′*K*, and each grid sum equals its final forecast, so it is at most √Φ<sub>*Q*</sub>.

*Budget.* For every *r* ≥ 216, with *m*<sub>*r*</sub> = 1,

~~~math
6480\,T'K r^2<N .\tag{7.1}
~~~

*Proof.* Since Σ<sub>*d*≤*K*</sub>(2*K*+1)<sup>*dw*</sup> ≤ *K*(2*K*+1)<sup>*Kw*</sup>, we have 6480*T*′*Kr*² ≤ 1283040 *r*<sup>6</sup>*K*²(2*K*+1)<sup>*Kw*</sup>. For *r* ≥ 216, *K* ≤ *r*<sup>1/3</sup> and *Kw* ≤ *r*<sup>2/3</sup>/3, so the logarithm of the right side is at most *g*(*r*) = ln 1283040 + (20/3) ln *r* + (*r*<sup>2/3</sup>/3) ln(2*r*<sup>1/3</sup>+1). Then *g*(216) = 80.7 < 216 ln 3 = 237.3, and with *y* = *r*<sup>1/3</sup>, *g*′(*r*) = (20/3)/*r* + (2/9)ln(2*y*+1)/*y* + (2/9)/(2*y*+1), which decreases in *r* and equals 0.143 < ln 3 at *r* = 216. So *g*(*r*) < *r* ln 3 for every *r* ≥ 216. ∎

*Exact values at r = 216* (*K* = 6, *w* = 2, *m*<sub>*r*</sub> = 1; exact integer arithmetic from the displayed formulas, recomputed outside the checker):

~~~math
T_r=1410570715000117881600,\quad T'=9751275352795814915500800,
~~~

~~~math
6480\,T'Kr^2=17688669951198415102322895028224000,
~~~

and *N* = 3<sup>216</sup>, so log<sub>10</sub>(lhs/*N*) = −68.81. With *m*<sub>*r*</sub> = *r*+1 the value is −66.47. The same inequality holds for every 216 ≤ *r* ≤ 2000 with *m*<sub>*r*</sub> = 1 and with *m*<sub>*r*</sub> = *r*+1, worst at *r* = 216 in both cases.

*Checked against the checker.* The checker's budget line is for the **combined** list (3<sup>*d*</sup> assignments, *m*<sub>*r*</sub> = *r*+1, 32*r*+1 prefixes, 9*K* affected starts): 6480*T*′*Kr*² < *N* for 216 ≤ *r* ≤ 2000, worst *r* = 216, log<sub>10</sub> ratio −64.1. Termwise 3 ≤ 3<sup>*d*</sup>, so the combined *T*′ is at least the marginal *T*′ (by the factor 242.04 in the sum at *r* = 216), and the checker's line implies (7.1) for 216 ≤ *r* ≤ 2000. The checker does not certify the marginal inequality for *r* > 2000. That range rests on the displayed *g*(*r*) argument.

*Every prefix.* For every retained prefix the preceding grid point is within ⌈*L*/(32*r*)⌉ starts, each increment of modulus at most 4, and replacing Ẑ by the true phase costs at most 26/*D* per increment. With *L* < 5*N* the true centered sum divided by *N* has modulus at most

~~~math
e_r=\sqrt{6480\,T'K/N}+\frac4N\Bigl\lceil\frac{5N}{32r}\Bigr\rceil+\frac{130}{D}.
~~~

By (7.1) the first term is < 1/*r*, the second is at most 5/(8*r*) + 4/*N*, and 130/*D* ≤ 130/(4096*r*). Since *N* ≥ 64*r*, *e*<sub>*r*</sub> < 2/*r*. For 1 ≤ *r* < 216 every permutation is unique, every *A*<sub>*n*</sub> equals Ẑ<sub>*n*</sub>, and all centered terms vanish.

*Consequence on the computed partition.* Every fixed linear marginal test (source, base, nonzero integer frequency, bounded nonconstant integer pattern restricted to the labels < *w*) is eventually in the list. By Proposition 7.1 and Lemma 3.1 the Weyl sum of its shell is *o*(*N*) uniformly over prefixes and patterns with a fixed height bound and a fixed witnessed disagreement on **this** partition. The passage from shell sums to normality of Σ *c*<sub>λ(*m*)</sub>*a*<sub>*q,m*</sub> uses only the deterministic steps of the proof of Theorem 4.1 (rejected starts, tails, summation over shells), as for Proposition 7.2. No onset uniform over post-selected patterns follows. This partition is the one produced by the selector of §7.4.6.

#### 7.4.8 Bit cost

Schoolbook multiplication and long division are the arithmetic model. *P*<sub>*r*</sub> denotes a fixed polynomial in *r* whose degree may increase between lines, so *P*<sub>*r*</sub> = *N*<sup>*o*(1)</sup>, and a factor *P*<sub>*r*</sub><sup>2</sup> is absorbed into *P*<sub>*r*</sub>. No queried quantity is an input to the test list.

| Work | Bound |
| --- | --- |
| Schedule, *D*, shell data | Integer powers and cubes, *P*<sub>*r*</sub> work |
| Tests | *T*<sub>*r*</sub> = 6*r*²(*r*−1)*S*<sub>1</sub>, ln *T*<sub>*r*</sub> ≤ ln(6*r*³) + ln *K* + *Kw* ln(2*K*+1) = *O*(*r*<sup>2/3</sup> log *r*) = *o*(log *N*). Mixed-radix counters, *P*<sub>*r*</sub> bits and work per increment |
| Cuts, per (*q*, *b*) | Integers *b*<sup>*n*</sup> with *n* < 7*N* have at most 7*N* log<sub>2</sub> *r* bits, hence *O*(*N* log *r*) (the scan stops at the first *b*<sup>*n*</sup> ≥ *q*<sup>3*N*</sup>, so *O*(*N*) bits suffice). Incremental multiplication by *b*, and a pointer for *B*<sub>*n*</sub> multiplying by *q*: *O*(*N*²*P*<sub>*r*</sub>) bit operations, once per pair and not per visit |
| Starts per test | < 5*N* retained, scan *n* < 7*N* |
| Grid, steps, trials | 32*r*+1 lengths; *Q* ≤ 5*N*/*K* steps; *w*! trials, generated by lexicographic successor with *P*<sub>*r*</sub> work |
| Completions | ≤ 2(*w*!)<sup>8</sup> surrogate evaluations per retained visit; log(*w*!) = *O*(*r*<sup>1/3</sup> log *r*) = *o*(log *N*) |
| Visits | ≤ 2*Q*·*w*!·*T*′·5*N*·(*w*!)<sup>8</sup> ≤ 50*N*²*T*′(*w*!)<sup>9</sup>/*K* = *N*<sup>2+*o*(1)</sup> |
| Cutoffs | *t*<sub>*q*</sub> = 3*N* + *P*<sub>*r*</sub>, found by multiplying by *q* until the test passes. *D*, *J*, *k* have *O*(1 + log *D*) = *O*(log *r*) size |
| Slot denominators | The product of slot denominators through *u*<sub>*n*</sub> < 3*N* has *O*(*N*² log(*K*+239)) bits, including both Machin factors. Through the cutoff *t*<sub>*q*</sub> = *O*(*N*) it has *O*(*N*²*P*<sub>*r*</sub>) bits. Unreduced common denominators are used, never pairwise products of unrelated ones |
| Linear observation | Exact rational slot sum, then the angle. Coefficients ≤ *K* and |*h*| ≤ *r* add *P*<sub>*r*</sub> bits |
| Nonlinear observation | *d* ≤ *K* coordinates, a polynomial of degree and term count ≤ *r*, one endpoint sum for the source of the test, the reciprocal or splice polynomial, multiplication by *hb*<sup>*n*</sup>: *O*(*N*²*P*<sub>*r*</sub>) bits |
| One observation | *O*(*NP*<sub>*r*</sub>) integer operations on integers of *O*(*N*²*P*<sub>*r*</sub>) bits, each *O*(*N*⁴*P*<sub>*r*</sub>) bit operations, so *N*<sup>5+*o*(1)</sup> |
| Scores | Denominators divide *D*²(*w*!)<sup>16</sup>. Numerators have *O*(log *N* + log *D* + log(*w*!) + log(*T*′+1)) bits since |*M*| ≤ 20*N* |
| Stage | *N*<sup>2+*o*(1)</sup> · *N*<sup>5+*o*(1)</sup> = *N*<sup>7+*o*(1)</sup> bit operations |
| Stage workspace | *O*(*N*²*P*<sub>*r*</sub>) bits, streaming tests, prefixes and completions. No table of all nodes or tests |
| Earlier labels | *O*(*N* log(*r*+1)) bits |
| Cold query | Shells 1 through *R* = ⌊log<sub>3</sub> *m*⌋ with *N* ≤ *m*. For each ε > 0 the stage costs are at most (3<sup>*r*</sup>)<sup>7+ε</sup> from some *r* on, so the geometric sum gives *m*<sup>7+*o*(1)</sup> time and *m*<sup>2+*o*(1)</sup> workspace |

At *r* = 216 the visit bound is about 10<sup>234.7</sup> = *N*<sup>2.28</sup>, so the *o*(1) is not small at the first nontrivial stage. **No practical runtime, digit extraction or Lean verification is claimed.** The exhaustive search of §7.3 is the slower fallback on the same marginal tests.

#### 7.4.9 Scope of the replay

[checker.py](checker.py) does **not** implement this selector. It certifies finite controls only: the schedule, the cut geometry above, the weights, the budget line for the combined list, and the artificial miniatures of §7.5. It does not evaluate a genuine shell at *r* = 216, does not implement the cutoff rule, the surrogate, the forecast table or the potential on the real list, and does not prove the asymptotic bit bound. The next test is to implement §7.4 on an artificial shell with three clocks, *w* = 2 and a nontrivial remainder, comparing every local forecast with exhaustive completion, and to freeze the syntactic tally of the marginal list in a checker whose only claim is the finite count.

### 7.5 Toy test against the exhaustive strategy

[Checker](checker.py) §I builds the shared law on the shell *N* = 27 with *K* = 6, *w* = 2 (13 full blocks, remainder 1). This is an **artificial miniature**: it violates *q*<sup>2*K*</sup> ≤ √*N*, only blocks 1–6 are free (two orders each, 64 candidates; block 0 starts at *N* and is always in the lower field), and the tests are linear: the three marginal sources at bases 2 and 3 (list **C**), the single source *q* = 3 (list **A**), and the list **CD** = C plus D's mixed rows (1,−1,1) on the 2-clock and (0,−1,1) on the 3-clock. Scores are the maximum over tests and prefixes of |Σ(*Z*<sub>*n*</sub>−*A*<sub>*n*</sub>)| (absolute, not normalized) with *Z* from exact rational turns reduced mod 1 and then floating point. The child comparison uses tolerance 10<sup>−9</sup> times one plus the first child’s score.

| List | Exhaustive minimizer (bits = swapped blocks 1–6) and score | Greedy potential | Score on CD of the exhaustive / greedy winner |
| --- | --- | --- | --- |
| A (*q* = 3) | 011010, 3.444 | 011010 | 8.441 / 8.441 |
| C (*q* = 2,3,5) | 111001, 5.700 | 011010 | 5.700 / 8.441 |
| CD | 111001, 5.700 | 001100 | 5.700 / 7.532 |

*Reading.* (i) The exhaustive winners differ between the lists A and C, and the greedy winner differs between C and CD, but the **greedy winners for the lists A and C coincide** (both 011010). On this miniature, adding the sources *q* = 2, 5 to the list does not move the greedy winner, and adding two mixed rows does. The A-list winner has score 8.441 on CD against the best 5.700, so a winner of a smaller list need not control a larger one. This is a statement about what the lists control. It exhibits no index at which the labels of two selectors differ: the toy A list is not Package A's algorithm (the toy uses common-law cuts, floating point and a maximum prefix score instead of the quadratic potential and the ternary precision rule), the toy C list is not §7.4, and the toy CD list is not D §6. (ii) The greedy selection is not the exhaustive minimizer (C and CD). It is not asked to be: it is bounded by the potential inequality and the budget of §7.4.7, not by optimality. (iii) The martingale identity E[Φ<sub>*j*</sub>|F<sub>*j*−1</sub>] = Φ<sub>*j*−1</sub> + E|Δ*M*|² holds at all 63 internal nodes with |Δ*M*| ≤ 4 × the 42 affected starts. (iv) There were three tolerance ties, all at the first decision. The two centered child forecasts there are negatives and hence have equal squared norm. The toy takes the first child in each tie. The toy supports the combinatorics only. It establishes no asymptotic fact and does not compute λ<sub>A</sub>, λ<sub>C</sub> or λ<sub>D</sub> at a genuine stage.

## 8. Limits and first open steps

- *Thinness.* The classes have counts of order *X*/log *X* at best and cannot be made thin by this method ([Phase 81 §2.4](../../phase81/Partitions/README.md#24-method-floors)). Nothing is claimed about the original all-thin problem ([BA-335](../../../docs/barriers.md#ba-335)).
- *Unchanged numbers.* The all-ones pattern returns ln 3, ln 2, π. Nothing is said about their digits or their joint behaviour.
- *Uniformities.* Theorem 4.1 is uniform in *y* ∈ *C*<sub>0</sub> and in *c* within one stratum for each fixed (*b*,*h*), hence for any fixed finite menu. As in [Phase 81 §5](../../phase81/Partitions/README.md#5-b4b-the-reduction-theorem), three separate mechanisms defeat the unrestricted uniformities, each already at *y* = 0. (i) *Late label disagreement.* Over all nonconstant patterns, or over witness pairs that are not fixed, take *c* = 1<sub>{*L*}</sub> with *L* late. No index of class *L* occurs before the first shell with *w* > *L*, so *b*<sup>*n*</sup>*W*<sub>*q,L*</sub> stays near 0 for every *n* below a fixed horizon and the Weyl mean stays near 1. (ii) *Simultaneous approximation.* For unbounded height with (*u*,*v*) fixed, or unbounded frequency, Dirichlet's theorem gives an integer multiple *k* with ‖*kb*<sup>*n*</sup>*W*<sub>*q,u*</sub>‖ small for all *n* below the horizon. (iii) *Polynomial equidistribution in the base.* Over all bases with a fixed pattern and frequency, the vector (*bz*, *b*²*z*, …) is equidistributed as *b* varies for irrational *z* (*External input*: Kuipers–Niederreiter Ch. 1 Thms 3.2 and 6.2), and rational *z* is handled by divisible bases. These arguments use only a fixed real class sum and apply on this law.
- *Compact backgrounds.* Fixed in advance of the law. A set rebuilt after the selection is outside the quantifiers.
- *Rates.* No effective onset uniform over post-selected patterns, and no rate uniform in the base.
- *Evidence level.* Lemma 3.1, Theorem 4.1 and Corollaries 4.2–4.3 are paper proofs with cross-model review only ([C review](../../../reviews/phase85/C-review.md)). Cross-model review is not independent human peer review. Section 5 is a paper proof by transfer of LS-42 §§4–6 with the displayed inequalities. The statements of §7 are revised separately against [C review §4](../../../reviews/phase85/C-review.md#4-deterministic-selection-is-a-separate-claim) and [C complexity §9](../../../reviews/phase85/C-complexity.md#9-hidden-assumptions-and-precise-repairs). The [A method review](../../../reviews/phase85/A-review.md) now exists.
- *History of the open steps.* The first version asked an independent reviewer to recompute the sum-against-integral step of Lemma 3.1(d). C review §1 did so, passed the constants and asked for the explicit cell convention now written in §3(d). The first version also named a multiple-block form of Lemma 3.1 for D's periodic extension. Mixed §3 supplies it (§6). Two printed claims of the first version are corrected here: the Corollary 4.3 schedule was not monotone, and the general compact schedule was not D's.
- *First open steps.* (1) A Lean statement of Lemma 2.1(1), (2), (7) and (8), which involve integer power comparisons only, including the radix-16 count as a negative control. (2) Explicit constants for the periodic estimate of Mixed §3, if a quantitative version is wanted.

## 9. Replay

From this folder, Python 3 standard library only. The checker contains no `assert`, so `-O` performs the same checks.

```sh
python3 -I -B checker.py > plain; echo $?      # 0
python3 -I -B -O checker.py > opt; echo $?     # 0
cmp plain expected_output.txt && cmp opt expected_output.txt
```

`expected_output.txt` is LF (24 lines, 4,907 bytes, pinned by the folder `.gitattributes`). Both modes perform 698,862 checks. The checker certifies finite statements only. It does not implement §7.4 or prove any limit. Its combined-list budget majorizes the three marginal families.

**What the printed lines certify.**

- *Schedule and countable radices.* Exact integer roots and powers. They cover the cube-root schedule to *r* = 3000 and the equality of the common schedule with max(3, ⌊*r*<sup>1/3</sup>⌋) at *C* = {0}. The stage 63→64 counterexample to the first Corollary 4.3 schedule is exact, with envelopes 24/15/10 and 25/16/10/4 and the fall of *K* from 10 to 4 and of *w* from 3 to 1. The same lines check the repaired diagonal and the entry stages of (G<sub>*q*</sub>) for *q* = 2, 3, 5, 16, 81, 239.
- *Scale and weights.* The power identity at *b* = *q*, and the rational weight identity including 1−ρ<sub>*m*</sub>. They also give the rule β = 1 iff *q*<sup>*s*</sup> = 3<sup>*r*</sup> for radices other than 2, 3, 5. The endpoint residuals at 260 digits lie between half the first omitted term and the tail bound, at about 6.8·10<sup>−82</sup>, 2.8·10<sup>−128</sup> and 8.7·10<sup>−186</sup> against the tails 2.06·10<sup>−81</sup>, 1.13·10<sup>−127</sup> and 5.66·10<sup>−185</sup>. The first version printed 80-digit residuals near 5·10<sup>−79</sup> and called them “below the certified tail bound”. They were decimal rounding, larger than the tails, and that wording is withdrawn.
- *Geometry.* 144 cases, (*r*,*K*,*w*) ∈ {(5,3,1),(5,6,2),(5,9,3),(6,12,4)} × three sources × twelve bases. Over 67,023 retained starts they test the rejection counts, cuts, block geometry, sign, stride and counts of Lemma 2.1. They also test the two exact comparisons from which the tail bounds follow. The tail bounds and the faster-source tail are proved in §2, not measured. The stride line checks that 8*K* separates the cuts at *q* = 5, *b* = 2 exactly for *K* ≥ 5. The radix-16 line exhibits 72 > 9*K* affected starts.
- *Controls.* The zero restriction has centred sums 0 but Σ|*A*<sub>*n*</sub>| equal to the retained count (3.09*N* and 4.55*N* at *r* = 5), so restoration needs a witnessed disagreement. On the 5-clock at *b* = 5 the retained start *n* = 3*N*−1 has 5<sup>*n*</sup> > 3<sup>3*N*</sup>, so a ternary precision 3<sup>3*N*</sup> is too coarse there. Both are finite controls for the §7 repairs.
- *Mesh and integral.* The 135 mesh examples (80-digit decimals) and 24 midpoint measurements are finite illustrations. They do not certify the quadrature inequality of §3(d) or any frequency outside the sample.
- *Budgets and toy.* These lines serve §7. The toy uses an artificial shell with six free blocks, floating-point complex phases and a relative tolerance 10<sup>−9</sup> in the child comparison. Its three tolerance ties all occur at the first decision. There the two child potentials are equal in exact arithmetic, because the two centred child forecasts are negatives, which the checker confirms numerically. The martingale identity is checked numerically at the 63 internal nodes for the list CD. The toy does not certify exact minimizers of any actual selector.

**Hail receipt.** On 22 December 2026 at 09:40 UTC the LF checker blob (git object `173e87dc3c4d0ebaf25bf943bfdb746eaf0e3148`) was streamed over `ssh -o BatchMode=yes hail` on standard input into a fresh `mktemp -d /tmp/p85-Crepair.XXXXXXXX` directory under umask 077, never WSL. An exit trap removed the directory, and `ls -d /tmp/p85-Crepair.*` then found nothing. No checkout, fixture or upload was used. Hail reported Linux 7.0.0-43-generic and Python 3.14.4, and the SHA-256 of the received file matched the table. `python3 -I -B checker.py` and `python3 -I -B -O checker.py` both exited 0 with empty standard error (13.3 s and 12.8 s wall). Their outputs were byte-identical, 24 LF lines and 4,907 bytes without a carriage return, with SHA-256 equal to that of the committed `expected_output.txt`. A local Windows run of both modes gives the same bytes after carriage returns are removed.

| File | LF bytes | SHA-256 (LF blob) |
| --- | --- | --- |
| `checker.py` | 39,502 | `5e21820a3e405e022aaa0f5f4b0c0fd28d407fa19b4d113ce80d804ea936343e` |
| `expected_output.txt` | 4,907 (24 lines) | `c5ee98c6164cca66a8dafcc081404d940d51d6d6a8f8ed6b6dbe0e8581f454ca` |

*Earlier receipts.* The first version's blobs, checker `0fa26122…65fc` and output `70df03d5…3360` (591,604 checks, 20 lines, 3,152 bytes), were replayed on Hail by the builder on 22 December 2026, by [C review §5](../../../reviews/phase85/C-review.md#5-isolated-hail-replay-and-next-checks) and by [C complexity §8](../../../reviews/phase85/C-complexity.md#8-hail-replay-of-the-c-checker). They are superseded by the blobs above.
