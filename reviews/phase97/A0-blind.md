# A0 · Three timed costs for one real (blind derivation)

**Evidence level: `Paper proof`, independent blind analysis.** Not Lean-verified, not cross-model reviewed, not human peer-reviewed. No finite certificate accompanies this file, no literature priority is claimed, and no benchmark status changes.

- **Base receipt verified:** `git rev-parse HEAD` returned `3b7889feed0bd25e56f1c399d6e5b43615994bb8` before any work.
- **Inputs used:** [Phase 96 Resources (`GF-696`)](../../notes/phase96/Resources/README.md), [Phase 96 Description](../../notes/phase96/Description/README.md), [Phase 95 Index](../../notes/phase95/Index/README.md), [Phase 93 Frontier](../../notes/phase93/Frontier/README.md), [Phase 93 Selection](../../notes/phase93/Effective/Selection.md). The opening of the [Phase 96 B0 pass](../phase96/B0-blind.md) was viewed for report format.
- **Not used:** any Phase 97 dispatch, candidate note or other current review. No outside text was opened. Counting, Chernoff bounds, Weyl equidistribution and Borel–Cantelli are used as standard facts or through the notes above.

## 1. Verdict

**Yes.** One computable absolutely normal real has three different costs for the same test, simultaneously for all four scans.

| Resource at input *N* | Concrete case, tolerance 1/2 (Corollary B) | General case, tolerance ε (Theorem A) |
|---|---|---|
| clock below *aN* (limsup *t*/*N* < *a*) | +∞ eventually | +∞ eventually |
| clock too short to print the planted base | *t* = *N*²: rate *a*(1/2) ≈ 0.7679 | rate *a*(ε) |
| clock long enough to print it | *t* = 2^*N*: rate 1/16 | any prescribed rational rate 0 < ρ < *a*(ε) |
| no clock | bounded, so rate 0 | bounded, so rate 0 |

**Mechanism.** Plant at each *N* a failing base 2^*d* whose exponent *d* is named by about ρ*N* bits but whose binary expansion has *d*+1 digits. A clock below *d*+1 cannot write that base down, however short its name.

**Obstruction that shapes the statement.** The two gaps have different causes.

- Full versus intermediate is a **printing** gap. It comes from the length of the output.
- Intermediate versus unrestricted is a **search** gap. For a computable real it cannot be a printing gap, because one fixed program prints the *least* failing base, which has only (*a*+o(1))*N* bits (§3).

Hence an output-bit cap does not replace a clock for a computable witness.

## 2. Model and quantifiers

**Tests.** For integer *b* ≥ 2 the samples are {*b*^*i* *x*}, 0 ≤ *i* < *M*, with terminating expansions. Discrepancy uses half-open intervals. Failure is strictly above the tolerance and equality passes. The scans are instantaneous star S and extreme E (*M* = *N*), and persistent PS and PE (some *M* ≥ *N*, same base, same tolerance). S implies E and PS, and each of these implies PE. So

~~~math
C^{PE}\le \min(C^{E},C^{PS})\le \max(C^{E},C^{PS})\le C^{S}.
~~~

Every upper bound below is proved for S and every lower bound for PE. The conclusions therefore hold for the four scans together, and for each one separately.

**Machine.** *U*(*p*,*N*) is the `GF-696` reference machine: deterministic, multitape, optimal plain, at most one output bit per step. The number *N* is given free in ordinary binary. The program *p* pays for all its bits and may change with *N*. The literal branch prints an *L*-bit word with *L*+1 program bits in at most *L*+2 steps. There is no oracle for *x*, no advice and no free table. The tolerance belongs to the success test and is not an input.

**Costs.** *C*(*N*) is the least length of a halting program that prints exactly one failing base. *C*^*t*(*N*) also requires halting within *t*(*N*) steps, output included. *C*^\[*B*\](*N*) has **no** time limit but requires at most *B*(*N*) output bits. Empty minima are +∞. Put *a*(ε) = *I*(ε)/ln 2, where

~~~math
I(\varepsilon)=\inf_{0<p<1-\varepsilon}D(p+\varepsilon\,\|\,p),\qquad
D(q\|p)=q\ln\frac qp+(1-q)\ln\frac{1-q}{1-p}.
~~~

**Theorem A.** Fix rational 0 < ε < 1 and rational 0 < ρ < *a*(ε). For every total computable *t*₀ there is a total computable *t*₁, depending on ε, ρ, *t*₀ and *U*, such that for every total computable *T* ≥ *t*₁ there is a computable absolutely normal *x* in (0,1) with the following properties, for each of the four scans.

1. *C*(*N*,ε′) = O(1) for every real 0 < ε′ < 1. A single program serves all large *N*.
2. If *t* ≤ *t*₀ eventually and liminf *t*(*N*)/*N* > *a*(ε′), then *C*^*t*(*N*,ε′)/*N* → *a*(ε′), for every real 0 < ε′ < 1.
3. If *t*₁ ≤ *t* ≤ *T* eventually, then *C*^*t*(*N*,ε)/*N* → ρ. More generally, for every real 0 < ε′ < 1,

~~~math
\lim_{N\to\infty}\frac{C^{t}(N,\varepsilon')}{N}
=\min\Bigl\{a(\varepsilon'),\ \frac{\rho\,\varepsilon'}{\varepsilon}\Bigr\}.
\tag{1}
~~~

The functions *t* in (2) and (3) need not be computable. The order is ε, ρ, *t*₀, then *t*₁, then *T*, then *x*, then ε′, *t* and the onset.

**Where the plateau exists.** Since *I* is strictly convex with *I*(0) = 0, *a*(ε′)/ε′ is strictly increasing. So (1) is strictly below *a*(ε′) exactly above one crossover tolerance, and that crossover is smaller than ε. Below it this witness has only two levels.

**Corollary A′.** Take *t*₀ to be a total computable function eventually dominating every primitive-recursive function. Then every primitive-recursive clock with liminf *t*/*N* > *a*(ε) costs the full rate, a later computable clock costs ρ, and no clock costs O(1).

**Corollary B.** At tolerance 1/2 there is one computable absolutely normal *x* with

~~~math
\frac{C^{N^2}(N)}N\to a(1/2),\qquad
\frac{C^{2^N}(N)}N\to\frac1{16},\qquad
C(N)=O(1).
~~~

The first limit holds for every clock with liminf *t*/*N* > *a*(1/2) and *t*(*N*) ≤ 2^(*N*^(1/4)) eventually.

Corollary B depends on `GF-696` §4. Theorem A does not depend on that section.

## 3. What a clock can print

**Without a program cap.** Let ‖*b*‖ be the binary length of *b*. On the reference machine

~~~math
\{b:\|b\|\le t(N)-2\}\ \subseteq\ \{\text{bases printable by time }t(N)\}\ \subseteq\ \{b:\|b\|\le t(N)\}.
~~~

**With a program cap.** At most 2^(ℓ+1) − 1 bases can be printed by programs of length at most ℓ. Both restrictions matter. The base 2^*d* can have a name of length O(log *d*) but always takes at least *d*+1 steps.

**An output cap alone does not separate.** Let *x* be computable and irrational, with ε rational. For each *b* the sorted-sample formula compares numbers *i*/*N* ± {*b*^*j* *x*} with ε. These are irrational, so equality never occurs and strict failure in S is decidable. A fixed program can test *b* = 2, 3, … and print the least failing base *F*(*N*). At the witness of Theorem A, ‖*F*(*N*)‖/*N* → *a*(ε). Therefore

~~~math
C^{[B]}(N)=O(1)\ \text{ if }\ \liminf B(N)/N>a(\varepsilon),\qquad
C^{[B]}(N)=+\infty\ \text{ eventually if }\ \limsup B(N)/N<a(\varepsilon).
~~~

So "cannot print within *t*₀ steps" may be replaced by "has more than *t*₀(*N*) digits" only when explaining why the *planted* bases are unavailable. The full lower rate at *t*₀ also needs the time bound, because it makes the set of possible outputs computable before *x* is chosen.

**No universal intermediate clock.** For computable *x* the O(1) program has a total computable running time. No computable *x* can keep a positive rate under all total computable clocks, so the ceiling *T* in Theorem A cannot be removed.

## 4. The random source

Enlarge *t*₀ to be nondecreasing with *t*₀(*N*) ≥ *N*³. Set *P*(*M*) = *M* *t*₀(*M*) + 3*M*². For *k* ≥ *k*₀ put

~~~math
l_k=\lfloor\rho k\rfloor,\quad q_k=\lfloor\varepsilon k\rfloor+2,\quad
h_k=\lceil\log_2(4k)\rceil,\quad d_k=S(k)+u_k,\ \ 0\le u_k<2^{l_k}.
~~~

Choose *S* computable and increasing with

~~~math
S(k)\ge 2^k+2^{l_k},\qquad S(k)\ge P((k+1)^4),\qquad S(k+1)\ge 8(k+3)2^kS(k).
\tag{2}
~~~

The *u*_*k* are independent uniform *l*_*k*-bit words. An independent fair binary expansion supplies the background. In it, force zeros at positions *j* *d*_*k* + 1, …, *j* *d*_*k* + *h*_*k* for 1 ≤ *j* ≤ *q*_*k*. The result is *x*.

**Few forced bits are visible at short scales.** By (2), *S*(*k*) ≤ *P*(*M*) forces *k* < *M*^(1/4). Hence at most *H* ≤ *M*^(3/4) bits are forced through position *P*(*M*), for all large *M* and uniformly in the *u*_*k*. Each binary word of length *P*(*M*) has probability at most 2^*H* times its fair probability.

**Hull transfer.** Let *E* be a union of finitely many intervals with *n* endpoints. The level-*P* dyadic cells that meet *E* have total length at most |*E*| + 2*n*2^(−*P*). So

~~~math
\Pr(x\in E)\le 2^{H}\bigl(|E|+2n2^{-P}\bigr).
\tag{3}
~~~

For one base with ‖*b*‖ ≤ *t*₀(*M*), the exact partition in the Selection note gives log₂ *n* ≤ *M* *t*₀(*M*) + O(log *M*) for the failure set at length *M*. The endpoint term in (3) is then at most 2^(−*M*²) after multiplication by 2^*H* and by any exp(O(*M*)) number of bases. The same holds for the event that all bases in a shell of size exp(O(*M*)) pass.

This step avoids any claim that discrepancy is stable when a sample moves across zero.

## 5. Full rate under the short clock

**Lower bound.** Fix rational ε′ and *r* < *a*(ε′). At observation length *M* take all outputs of programs of length at most *rM* on **every** input *N* ≤ *M* within *t*₀(*N*) steps. This is a computable set of at most *M*2^(*rM*+1) bases, each with at most *t*₀(*M*) bits.

Phase 93 Frontier (1) bounds the Lebesgue measure of extreme failure at *M* by

~~~math
g^2k_b\exp\bigl(-I(d)\lfloor M/k_b\rfloor\bigr),\qquad d<\varepsilon',\quad r\ln2<I(d),
~~~

with *k*_*b* = 1 for all *b* ≥ *b*₀ and no upper cutoff in *b*. The finitely many smaller bases contribute an exponentially small total. By (3) the full sum is at most exp(−*cM* + O(*M*^(3/4))), which is summable. Avoiding these events from some point on excludes a program run at *N* whose base fails only later, so the bound holds for PE.

**Upper bound.** Let *s* > exp(*I*(ε′)). The Selection note bounds the Lebesgue probability that every base in [*H*_*N*, 2*H*_*N*), *H*_*N* = ⌈*s*^*N*⌉, passes S by a polynomial times a geometric term. Apply (3). The term stays summable, so eventually some failing base has at most *N* log₂ *s* + O(1) bits, and the literal branch prints it. This proves Theorem A(2) for rational tolerances and rational slack.

**Real tolerances and normality.** Monotonicity in the tolerance and continuity of *I* extend the law to every real ε′. For each fixed base and rational tolerance the same transfer gives eventual passage, hence absolute normality.

## 6. Intermediate rate: upper bound

Let the program contain a decoder and exactly *l*_*N* payload bits. The decoder reads *N*, computes *S*(*N*), and prints 1 followed by *d*_*N* zeros. With *b* = 2^(*d*_*N*), the samples at times 1, …, *q*_*N* lie in [0, 2^(−*h*_*N*)). Thus the star excess is at least

~~~math
\frac{\lfloor\varepsilon N\rfloor+2}{N}-\frac1{4N}>\varepsilon .
~~~

Here *q*_*N* ≤ *N* − 1 for all large *N*. The cost is ρ*N* + O(1).

At another rational tolerance ε′ use index *k* = ⌈(ε′*N* + *c*)/ε⌉ with a fixed large *c*. There are at least ε′*N* + *c* forced hits before time *N*, and the interval length costs at most *N*/(4*k*) ≤ ε/(4ε′) hits. This costs ρε′*N*/ε + O(1) bits.

Define *t*₁(*N*) as *t*₀(*N*) plus the maximum running time of these decoders over the first *N* rational tolerances, all their payloads and the needed index. It is total computable. It uses *S* but neither *x* nor the correct payload.

## 7. Intermediate rate: lower bound

A base may collect planted zeros from an index *k* < *M* and complete a failure at *M* by chance. This is the main risk, and the next lemma prices it.

**Interference lemma.** Let 0 < *e* < 1. For every 0 < *p* < 1 − *e* there is λ > 0 such that, with Λ = ln(1 − *p* + *p*e^λ),

~~~math
A:=\lambda(p+e)-\Lambda\ge I(e),\qquad B:=\lambda p-(1-e)\Lambda\ge0 .
~~~

*Proof.* Let *q* = *p* + *e*.

*Case p ≥ (1−e)/2.* Take the usual tilt λ = ln(*q*(1−*p*)/(*p*(1−*q*))). Then *A* = *D*(*q*‖*p*) ≥ *I*(*e*). Also *B* = *g*(*p*) − *g*(1−*q*) with *g*(*u*) = *u* ln(1+*e*/*u*). This *g* is increasing and *p* ≥ 1 − *q*, so *B* ≥ 0.

*Case p < (1−e)/2.* The function *B* is strictly concave in λ, vanishes at zero with slope *pe* > 0, and tends to −∞. Take its positive zero λ. Put *r* = *p*/(1−*e*) < 1/2, *z* = *r*λ and *w* = (1−*r*)λ. Then Λ = *z* and *A* = *ew*. With *E*(*u*) = (e^*u* − 1)/*u*, the equation *B* = 0 becomes

~~~math
\ln E(z+w)-\ln E(z)=\ln\frac1{1-e}.
~~~

The derivative ψ(*u*) = 1/(1−e^(−*u*)) − 1/*u* of ln *E* is positive and increasing. So *w* decreases when *z* increases on this curve. In 1 − *e* = *E*(*r*λ)/*E*(λ), the right side increases in *r* and decreases in λ, so λ and *z* both increase with *r*. Hence *w* is at least its value at *r* = 1/2, which is ln((1+*e*)/(1−*e*)). Therefore *A* ≥ *e* ln((1+*e*)/(1−*e*)). That is exactly *D*(*p*+*e*‖*p*) at *p* = (1−*e*)/2, hence at least *I*(*e*). ∎

**Consequence.** Suppose *c* = γ*M* samples are free hits, 0 ≤ γ ≤ *e*. The Chernoff exponent per sample at tilt λ is affine in γ:

~~~math
\lambda(p+e-\gamma)-(1-\gamma)\Lambda
=\Bigl(1-\frac{\gamma}{e}\Bigr)A+\frac{\gamma}{e}B
\ \ge\ \Bigl(1-\frac{\gamma}{e}\Bigr)I(e).
\tag{4}
~~~

A free hit saves no more than its proportional share of the entropy. For uniformity, fix η > 0. At *p* = 0 and *p* = 1 − *e* a large finite λ gives *A* > *I*(*e*) − η and *B* > −η. By continuity and compactness finitely many λ suffice for all *p* in a neighborhood of [0, 1−*e*], with loss η.

**Trials.** Fix rational *e* = ε′ and *r* below the right side of (1). At length *M* take all outputs on all *N* ≤ *M* by programs of length at most *rM* within *T*(*N*) steps. Those with at most *t*₀(*M*) bits are covered by §5, since *r* < *a*(*e*). For the others *L* = log₂ *b* ≥ *t*₀(*M*) − 1.

**Blocks.** Put *s* = ⌈log₂ *M*⌉ + 4 and *n*_*i* = ⌊*iL*⌋. The bit blocks (*n*_*i*−*s*, *n*_*i*+*s*], 1 ≤ *i* < *M*, are disjoint. Call a block touched if it contains a forced position. Condition on the schedule *u*. In an untouched block, reveal the prefix through *n*_*i*−*s*, then the 2*s* fair bits. The dyadic cell meets a given arc of length *v* with conditional probability at most *v* + 6·2^(−*s*) ≤ *v* + 1/*M*. This uses scaled parent length at least 2^*s* and child length at most 2^(1−*s*). Count every touched block and time zero as a hit. Previous decisions depend only on earlier bits, so the conditional moment product is valid without independence of the samples. A fixed fine arc grid adds arbitrarily small loss.

**At most one large index touches.** If *k* touches, then for some *i* < *M* and *j* ≤ *q*_*k*,

~~~math
|n_i-jd_k|\le s+h_k .
\tag{5}
~~~

This gives *L*/(2(*k*+3)) ≤ *d*_*k* ≤ 2*ML* for large *M*. If *k* < *k*′ both touch, then *S*(*k*+1) ≤ *d*_*k*′ ≤ 4*M*(*k*+3)*d*_*k* ≤ 8*M*(*k*+3)*S*(*k*). By (2), 2^*k* ≤ *M*. So all touching indices except possibly the largest are at most log₂ *M*, and together they touch O(log² *M*) blocks. A forced run cannot touch two blocks. If the largest index is *k*, the number of free hits is at most

~~~math
c\le \varepsilon k+O(\log^2M).
~~~

**Price of a touch.** For fixed *b*, *i*, *j*, inequality (5) allows at most 2(*s*+*h*_*k*)+1 values of *u*_*k*. So index *k* touches with probability at most

~~~math
M q_k(2s+2h_k+1)\,2^{-l_k}.
\tag{6}
~~~

**Sum.** By (4) and (6), the failure probability of one long base at *M* is at most

~~~math
e^{(\eta+o(1))M}\Bigl[e^{-I(e)M}+\sum_{k}\mathrm{poly}(M,k)\,2^{-\rho k}
\exp\bigl(-(1-\tfrac{\varepsilon k}{eM})_+I(e)M\bigr)\Bigr].
~~~

For *k* ≤ *eM*/ε the exponent is linear in *k*, so its minimum is at an endpoint. Those endpoints give *a*(*e*)*M* and (ρ*e*/ε)*M* in bits. For larger *k* the factor 2^(−ρ*k*) alone suffices and the sum is geometric. Hence the bound is 2^(−min{*a*(*e*), ρ*e*/ε}*M*) up to a factor exp((η+o(1))*M*). Multiplying by the *M*2^(*rM*+1) programs leaves a summable term for small η.

There is no upper restriction on *L*, so *T* may be any computable function. Avoiding these events proves the lower bound in (1) for PE. At *e* = ε the minimum is ρ because ρ < *a*(ε).

## 8. One computable point

List the rows: short-clock lower tests, natural-winner tests, normality tests and long-clock lower tests, over rational tolerances and rates. Each row has a computable summable tail. Give row *m* an onset with total mass below 2^(−*m*−2), so the overall sum is below 1/2.

Each event is a finite union of cylinders in the source bits (background and *u*_*k*). Timed output sets are finite and computable, §5 uses hulls at level *P*(*M*), and §7 uses rational cells and finitely many schedule indices. Reveal source bits in a computable order. At each step dovetail rational upper bounds and choose a child whose conditional **sum** stays below 1/2. The parent sum is the average of the two child sums, so a child exists. Entering a forbidden cylinder would make a term equal to one.

The source is computable, hence so is *x*. It is absolutely normal and therefore irrational. The box-search program of Phase 96 Description §3 gives Theorem A(1). This completes Theorem A.

**Proof of Corollary B.** Use the `GF-696` §4 source and keep all its forbidden events. Add the rows of §5 with short clock 2^(*N*^(1/4)) in place of *t*₀, enlarged to at least *N*³ where needed. `GF-696` (5) gives *H*(*P*) = O((1+log *P*)³) = O(*M*^(3/4)) at *P* = *M*2^(*M*^(1/4)) + O(*M*⁴), so (3) applies. The added tails are summable. Start them late enough to keep the total below 1/2 and select as above. The `GF-696` argument still gives 1/16 at clock 2^*N*. Its planted base has at least 2^⌊*N*/16⌋ digits, so the short clock cannot print it.

## 9. A noncomputable companion

For almost every source point of §4 the argument of §7 works with **all halting programs** and no time limit. Counting needs only that the output sets are fixed before sampling, not that they are computable. So almost surely, at tolerance ε,

~~~math
\frac{C(N)}N\to\rho,\qquad \frac{C^{[t_0]}(N)}N\to a(\varepsilon).
~~~

For these noncomputable points an output cap alone separates two levels, and unrestricted time removes nothing further. This isolates the two mechanisms: planted long outputs produce ρ, and computability of *x* produces the drop from ρ to zero.

## 10. Objections checked

1. **"The short clock cannot print the winner, so the full rate follows."** This does not suffice. A short clock may print other bases, planted bases of small index, or bases failing only at later lengths. §5 counts all of them.
2. **"Planted zeros make nearby lengths cheap."** They do reduce the entropy cost. By (4) the reduction is at most proportional, while naming the index costs ρ*k* bits. The condition ρ < *a*(ε) makes the trade unprofitable.
3. **Persistence.** At length *M* the trial set contains outputs from all *N* ≤ *M*. Testing only programs run on input *M* would be insufficient.
4. **Many planted indices at once.** Only one index above log₂ *M* can touch, by the growth in (2).
5. **Bases that are not powers of two.** They are included. §7 uses the real number log₂ *b* and never assumes that a touched sample is actually forced.
6. **Choosing the right payload.** The decoder does not find it. The program is charged for it, and the minimum over programs only needs existence.
7. **Change of machine.** For a different optimal machine, include its timed outputs in the trials before selection. Rates are unchanged when the clock classes absorb the simulation overhead. No same-clock invariance is claimed.

## 11. Exact limits and missing steps

- **Transition region.** For a clock between *t*₀ and *t*₁ no limit is proved. If the clock admits only planted indices *k* ≤ δ*M* with δ < 1, the union bound of §7 gives only the lower rate *a* − δ(*a* − ρ) at tolerance ε, against the upper rate *a*. For Corollary B this leaves clocks 2^(θ*N*), 0 < θ < 1/16, open. A sharper proof must show that touched samples of unplanted bases are usually not hits.
- **Critical clocks.** Nothing is claimed when liminf *t*/*N* equals *a*(ε), or at the first step where a planted base becomes printable.
- **More than one intermediate level.** Several lists with decreasing payload rates and widely separated digit lengths should give any finite descending staircase. The separation of the lists and the combined selection have not been written out.
- **Fine errors.** The proofs give errors o(*N*). They do not give an additive window or a useful numerical onset.
- **Feasibility.** The witness is computable by a search with no feasible running time. No claim is made for a polynomial-time real or a named constant.
- **Uniformity.** Onsets depend on *x*, the tolerance, the rate and the clock. None is uniform over all clocks below *t*₀.
- **Verification still needed.** An independent check should concentrate on the interference lemma, the conditional moment step with touched blocks, the hull transfer (3), and the added rows in Corollary B. A throwaway floating-point scan at seven tolerances agreed with the interference lemma up to grid and rounding error. It is not evidence for the theorem and is not archived.
- **Formal interface.** The affine identity (4), the word count, the two-index separation and the printing inclusion are finite statements suitable for Lean. Nothing here has been formalized.
