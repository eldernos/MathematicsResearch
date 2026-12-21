# Phase 81 · Wave 2 · Independent adversarial review of Package A

*Review of [notes/phase81/Selector/](../../notes/phase81/Selector/README.md) (`README.md`, `checker.py`, `inputs.json`, `expected_output.txt`). The builder commit is `4cd450bd716f34f637830eeefb65d87a01e25530`. I reviewed it at `140aaadf921b76795fe7d739f2a651676f3b1e1f` (tree `ff3e571e0d3411d57bbfbd153f803a9898545c1a`), where `git diff 4cd450bd 140aaadf -- notes/phase81/Selector` is empty. Inputs: [the dispatch](../../docs/phase81-dispatch.md#a--one-selection-per-block), [the block packet](../../docs/phase81-blocks.md), [the Wave 1 independent A report](A-independent.md), [the independent B report](B-independent.md), [Phase 80 Selector](../../notes/phase80/Selector/README.md) (LS-25/LS-26), [Phase 80 Costs](../../notes/phase80/Costs/README.md) (LS-27, BA-315) and [Phase80SelectorWindow.lean](../../NormalityChecker/Phase80SelectorWindow.lean). The reviewer was Anthropic Opus 5.5 running in Claude Code. It also wrote the Wave 1 report, so this review is not blind to that report. It is blind to any later builder response.*

***Cross-model review is not independent human peer review.*** *Nothing below is kernel-verified. The Hail replay in §9 is a **Finite certificate** of the checker's finite identities only. It certifies no limit, no almost-sure event and no normality statement. No benchmark status changes.*

## 0. Verdict

**Overall: ACCEPT WITH MINOR REVISIONS.** Every claim reconstructs. I found no step that fails, no missing hypothesis that changes a conclusion and no quantifier or limit-order error. The required revisions are expository or interface clarifications (§8). The critical target, the §5 conditional second-moment argument and its consequence Θ(*X*/(*L*√log *L*)) = *o*(*X*/*L*) on Ψ and the carry-over image, **survives** a line-by-line reconstruction (§4 below). It supersedes the "ω(*X*/*L*) on Ψ" method floor of the Wave 1 report. That floor was derived only under (S). The hypothesis *K* = *o*(*r*) in (S′) cannot be weakened to *K* ≤ *cr* if all bases are to be covered (exact witness in §4.2). The Wave 1 traps are all handled: 8*K* spacing, never 3*K*; whole-block filtration; constants uniform in the interval; the exact coupling offset δ<sub>0</sub>; and *g* nondecreasing for Ψ under (S).

### 0.1 Main theorem: moving block, filtration, *C*<sub>γ</sub> cost

| # | Claim (locator) | Verdict | Earliest failure | Strongest surviving conclusion |
|---|---|---|---|---|
| M-1 | Law, cuts, drops and room for a block (§2, ll. 54–101) | **ACCEPT** | None. At most 2(*r*+3*K*+2+2*w*)+2 starts are dropped, and the kept starts are consecutive | As stated. One complete block lies in (*l*<sub>*n*</sub>, *B*<sub>*n*</sub>) because 2*w*−1 ≤ *K* |
| M-2 | Truncated tail ≤ 18*H*·3<sup>−*K*</sup> (§2, ll. 103–112) | **ACCEPT** | None | Uniform in *b*, the history and *y* once *u*<sub>*n*</sub>+1 ≥ *N*/2 |
| M-3 | 1/*m* → 1/*x* linearization, factor 6 (§3, ll. 135–145) | **ACCEPT** | None | Error ≤ 108π*D*<sub>0</sub>(*r*+2*K*+2)(9<sup>*K*</sup>−1)/(8*wN*) |
| M-4 | Fixed-interval second moment, ternary and all-base mesh (§3, ll. 147–201) | **ACCEPT** | None. Every constant depends only on *b*, through α | Σ\|*P*<sub>*I*</sub>(*t*<sub>*n*</sub>)\|² ≪<sub>*b*</sub> *N*(*K*<sup>3/2</sup> + *D*<sub>0</sub>*K*9<sup>*K*</sup>/√*N*), uniformly in *I* ⊆ [0,*K*), empty *I* included |
| M-5 | Moving endpoints, bound (1), *J* = ⌈*K*<sup>1/8</sup>⌉ (§3, ll. 203–224) | **ACCEPT** | None | Σ\|*M*<sub>*n*</sub>(*d*)\| = *O*<sub>*b*</sub>(*NK*<sup>−1/8</sup>) uniformly over 1 ≤ \|*hd*\|9<sup>*K*</sup> ≤ √*N*, over any complete retained block and over the choice per start |
| M-6 | Block filtration, measurability, factorization (§4, ll. 228–246) | **ACCEPT** | None | \|*A*<sub>*n*</sub>(*y*)\| ≤ \|*M*<sub>*n*</sub>(−1)\| on every history atom and at every *y* |
| M-7 | Nesting at 8*K*, Azuma–Hoeffding bound (2) (§4, ll. 248–279) | **ACCEPT** | None. 3*K* spacing is **not** used anywhere | (2) holds for every *b* ≥ 2 and conditionally on any earlier shells |
| M-8 | Net extension, tails, Borel–Cantelli, prefixes, shell summation, uniform word frequencies (§4, ll. 281–308) | **ACCEPT** | None | Uniform in *y* ∈ *C* for each fixed (*b*,*h*); no uniformity in unbounded *b* or *h* |
| M-9 | Theorem of §1 under (S) | **ACCEPT** | None | As stated |
| M-10 | All-prefix count (4) (§6, ll. 390–410) | **ACCEPT** | None | Deterministic for every outcome, given nondecreasing widths |
| M-11 | *C*<sub>γ</sub>: Θ(*X*/log *X*) at every real cutoff, one selector for all bases (§6, ll. 412–433) | **ACCEPT** | None | The count holds surely; normality holds almost surely on one event |
| M-12 | Comparison with LS-23 and BA-315 (§6, ll. 426–433) | **ACCEPT** | None | There is no contradiction, because *K*·(1/*w*) is bounded |

### 0.2 §5 and the grouped images (adversarial target, kept separate)

| # | Claim (locator) | Verdict | Earliest failure | Strongest surviving conclusion |
|---|---|---|---|---|
| S-1 | E(*Y*<sub>*P*</sub>² \| ℱ<sub>*l*<sub>*p*</sub></sub>) ≤ *V*<sub>*P*</sub> with unequal upper cuts (ll. 332–341) | **ACCEPT** | None (§4.1) | Holds for every history, every fixed *y* and every chunk |
| S-2 | Σ<sub>*P*</sub>*V*<sub>*P*</sub> ≪<sub>*b*</sub> (*N*/*K*)*K*<sup>−1/8</sup> for growing multipliers *b*<sup>*j*</sup>−1 (ll. 343–354) | **ACCEPT WITH MINOR REVISIONS** | None. The onset of \|*h*\|*b*<sup>*K*</sup>9<sup>*K*</sup> ≤ √*N* depends on (*b*,*h*), and the text says "eventually" without naming it | Holds for each fixed (*b*,*h*) from *r* ≥ *r*<sub>0</sub>(*b*,*h*), with a constant depending on *b* only |
| S-3 | Exponential bound (3) (ll. 356–386) | **ACCEPT WITH MINOR REVISIONS** | None. The iteration uses the fact that *V*<sub>*P*</sub> is **deterministic**, which the text never says | 9exp(*H*<sub>*r*</sub> − ε*N*log*K*/(288*K*) + *O*<sub>*b*</sub>((*N*/*K*)*K*<sup>−1/32</sup>)) for every earlier history, controlling every shell prefix up to *K* |
| S-4 | Theorem under (S′) (ll. 382–384) | **ACCEPT** | None | As stated. (S′) is **incomparable** with (S), not weaker: it allows more entropy by a factor log *K* but needs *K* = *o*(*r*) |
| S-5 | *H*<sub>*r*</sub> = Θ(*N*/*L*(*N*)) for Ψ and the carry-over image (ll. 435–466) | **ACCEPT** | None | Matches LS-27 §3.3 and Prop. 5.6 |
| S-6 | Ψ under (S): Θ(*Xg*(*L*)/*L*), and ω(*X*/*L*) is forced (ll. 481–485) | **ACCEPT** | None. The Wave 1 gap is repaired by "*g* nondecreasing" | As stated |
| S-7 | Ψ and carry-over under (S′): **Θ(*X*/(*L*√log *L*)) = *o*(*X*/*L*)**, also Θ(*X*/(*L*(log *L*)<sup>η</sup>)) for 0 < η < 1, also for the union of the two images (ll. 486–499) | **ACCEPT WITH MINOR REVISIONS** | None. State that this overturns the Wave 1 method floor for Ψ, which holds only under (S), and that Phase 80 Prop. 3.6(b) and §5.6 concern A's independent-bit family under (S) and are unaffected | As stated. The admissible budget *L*(*X*), disjointness and regrouping after selection stay open |

### 0.3 Coupling, interface, effectiveness, replay, Lean

| # | Claim (locator) | Verdict | Earliest failure | Strongest surviving conclusion |
|---|---|---|---|---|
| C-1 | Label-zero coupling, δ<sub>0</sub> = 2/3 + Σ*a*<sub>ρ<sub>*r*</sub></sub> (§6, ll. 501–511) | **ACCEPT** | None | Full blocks agree. *U*(*D*<sub>0</sub>) = *U*(*D*) + *U*(*R*), with *R* deterministic for a fixed schedule |
| C-2 | Exact compatibility with B's (H<sub>A</sub>) (§3, ll. 116–133, against B-independent §2) | **ACCEPT WITH MINOR REVISIONS** | B's good set keeps *l*<sub>*n*</sub> = *N*−1 (since *l*<sub>*n*</sub>+1 ≥ *N*). A drops those starts (since *l*<sub>*n*</sub> ≥ *N*) | (H<sub>A</sub>) holds, at the cost of at most 4 extra starts per shell (§5) |
| E-1 | Deterministic extraction (§7, ll. 515–527) | **ACCEPT** | None | As stated |
| E-2 | Rates ε<sub>*r*</sub>, *O*(*r*<sup>−1/8</sup>) and *O*((log *M*)<sup>−1/8</sup>) on *C*<sub>γ</sub> (§7, ll. 529–547) | **ACCEPT** | None. The linearization term of (1) is omitted from the displayed rate but is dominated by *K*<sup>−1/8</sup> | As stated, for that extraction, with no numerical onset |
| E-3 | Computability from certified rational covers, including nonmonotone schedules (§7, ll. 549–568) | **ACCEPT** | None | As stated, with no complexity claim |
| E-4 | Negative controls (§7, ll. 570–582) | **ACCEPT** | None | They distinguish mechanisms only |
| F-1 | Finite controls and replay (§8) | **ACCEPT** | None. Two of the controls are tautological. On a Windows checkout, `expected_output.txt` arrives CRLF and `cmp` fails (§9) | Byte-identical on Hail in `-I -B` and `-I -B -O` |
| L-1 | Four candidate Lean signatures (§8, ll. 614–648) | **ACCEPT WITH MINOR REVISIONS** | None mathematically: all four statements are true (§7). `hi` and `hj` are unused hypotheses | Remain **Open**, untypechecked |

## 1. Main claims M-1 to M-3: cuts, room and linearization

* **Cuts.** *B*<sub>*n*</sub> = 2⌊(*x*−*r*)/2⌋ is even and nondecreasing in *n*, with *x* − *r* − 2 < *B*<sub>*n*</sub> ≤ *x* − *r*. Hence *l*<sub>*n*</sub> ≥ *N* − *r* − 2*K* − 2 ≥ *N*/2 eventually, and *u*<sub>*n*</sub> < 3*N* − *r* + *K* < 3*N*. The kept set {*l*<sub>*n*</sub> ≥ *N*} ∩ {*u*<sub>*n*</sub> < *E*} intersects an up-set with a down-set, so it is an interval of integers.
* **Dropped starts.** If *l*<sub>*n*</sub> < *N*, then *x* < *N* + *r* + 2*K* + 2, which allows at most 2(*r*+2*K*+2)+1 integers *n* since α > 1/2. If *u*<sub>*n*</sub> ≥ *E* = 3*N* − 2*s*, then *x* ≥ 3*N* − 2*s* − *K* + *r*, which allows at most 2(2*w*+*K*)+1 integers *n* since *s* < *w*. The sum is 2(*r*+3*K*+2+2*w*)+2, as claimed. On the rapid schedule *u*<sub>*n*</sub> < *E* never fails for *r* ≥ 12. The checker tests 3*N* − *r* + *K* < *N* + 2*Q*<sub>0</sub>*w*, which follows from 2*s* < 2*K*/3 ≤ *r* − *K*.
* **Room.** The retained slots *a*, …, *a*+*K*−1 contain the first multiple *qw* ≥ *a*, which is at most *a*+*w*−1. Then (*q*+1)*w* − 1 ≤ *a* + 2*w* − 2 ≤ *a* + *K* − 1 iff 2*w* − 1 ≤ *K*, and this holds for *w* = max(1,⌊*K*/3⌋) and every *K* ≥ 1. Also *q* < *Q*<sub>0</sub>, because (*q*+1)*w* ≤ *a* + *K* ≤ *Q*<sub>0</sub>*w*. This is the exact threshold of Wave 1 A-3.
* **Tail.** Σ<sub>*m*>*u*</sub> 2/(*m*3<sup>*m*</sup>) ≤ 3<sup>−*u*</sup>/(*u*+1) (Lean `tailSum_bounds`). Here 3<sup>*x*−*u*<sub>*n*</sub></sup> = *N*3<sup>θ−*K*</sup> < 9*N*3<sup>−*K*</sup> and *u*<sub>*n*</sub>+1 ≥ *N*/2. Hence 18*H*3<sup>−*K*</sup>.
* **Linearization.** 3<sup>*x*−*m*</sup> = 3*N*3<sup>θ</sup>9<sup>*i*</sup> for *m* = *B* − (2*i*+1). The phase difference is 6*D*<sub>0</sub>9<sup>*i*</sup>3<sup>θ</sup>*N*\|*x*−*m*\|/(*mx*) ≤ 54*D*<sub>0</sub>9<sup>*i*</sup>(*r*+2*K*+2)/*N*, using *m*, *x* ≥ *N* on kept starts and *x* − *m* ≤ *r* + 2*K* + 1. Multiplying by 2π gives the stated 108π. The factor 6 is 2 (Taylor) × 3 (odd exponent). The checker verifies 2/3<sup>*m*</sup> = 6·9<sup>*i*</sup>/3<sup>*B*</sup> exactly on every toy start.

## 2. Main claims M-4 and M-5: the common moving-block lemma

I rederived every constant.

* **Orthogonality.** The frequencies 6*hd*9<sup>*i*</sup> are distinct nonzero integers, so ∫<sub>0</sub><sup>1</sup>\|*P*\|² = \|*I*\| and ∫<sub>1/3</sub><sup>9</sup>\|*P*\|² ≤ 9\|*I*\|. This is independent of *D*<sub>0</sub>.
* **Ternary.** θ ∈ {0,1} by the parity of *n* − *r*. With *t* = 3<sup>θ</sup>/*v*, \|*dv*/*dt*\| = *v*²/3<sup>θ</sup> ≤ 9. The *v*-grid of each parity has step 2/*N* and samples a left endpoint or a midpoint. Hence *O*(*NK* + *D*<sub>0</sub>*K*9<sup>*K*</sup>).
* **Mesh.** Pigeonhole gives \|*q*α − 2*a*′\| < 2/*Q* with 1 ≤ *q* ≤ *Q* = ⌊√*N*⌋. Then Δ\|*A*\| = (α*q*/*N*)·\|*q*α−2*a*′\|*N*/(*q*α) ≤ 2/*Q* ≤ 4/√*N* and Δ ≤ α/√*N*, so Δ(1+\|*A*\|) ≤ (α+4)/√*N*. The identity *c* + *Av*<sub>*n*</sub> = *x* − *r* − 2*a*′*k* holds exactly, so θ(*v*) is the representative mod 2. Resets number at most \|*A*\|+2. For *b* = 3<sup>*k*</sup>, α is an integer and one may take *A* = 0. For other *b*, α is irrational.
* **\|*A*\| ≥ 2.** \|*g*\| ≥ \|*A*\|ln3 − 1 ≥ \|*A*\|/2, so *T* is monotone between resets with \|*T*′\| ≥ \|*A*\|/6. Each piece costs at most (6/\|*A*\|)·9*K*, and there are at most \|*A*\|+2 ≤ 2\|*A*\| pieces, so *O*(*K*).
* **\|*A*\| < 2.** *g*′ = 1/*v*² ≥ 1/9, so {\|*g*\| < *K*<sup>−1/2</sup>} is one interval of length at most 18*K*<sup>−1/2</sup>. Charged at *K*², it costs at most 18*K*<sup>3/2</sup>. Off this interval there are at most 6 monotone pieces with \|*T*′\| ≥ *K*<sup>−1/2</sup>/3, costing *O*(*K*<sup>3/2</sup>). This holds uniformly in *c*, even at a stationary point.
* **Variation.** \|*P*′\| ≤ 2π·6*D*<sub>0</sub>Σ<sub>*i*∈*I*</sub>9<sup>*i*</sup> ≤ 12π*D*<sub>0</sub>(9<sup>*K*</sup>−1)/8. This uses the largest **absolute** exponent, never min *I*. With \|*T*′\| ≤ 9(\|*A*\|ln3+1), \|*G*′\| ≪ *D*<sub>0</sub>*K*9<sup>*K*</sup>(1+\|*A*\|). The mesh error over all residues is *q*·(TV + 3*K*²) ≤ ((α+4)√*N*/α)·*O*(*D*<sub>0</sub>*K*9<sup>*K*</sup> + *K*²). The *K*²√*N* part is absorbed by *NK*<sup>3/2</sup>. This gives the display at l. 199, with a constant depending only on *b*.
* **Rounding.** Rounding both endpoints down to grid points ⌊*jK*/*J*⌋ gives *c* ≤ *d*, with *a* − *c* and *b* − *d* each below ⌈*K*/*J*⌉. The symmetric difference is at most (*a*−*c*) + (*b*−*d*). This also holds when *d* < *a*, where the difference equals (*d*−*c*) + (*b*−*a*), which is smaller. At most (*J*+1)² rounded intervals occur, the empty one included. Cauchy–Schwarz over at most 4*N*+1 starts, with *w* ≥ *K*/5 (true for all *K* ≥ 3), gives (1).
* **Uniform form used by §5.** If *D*<sub>0</sub>9<sup>*K*</sup> ≤ √*N*, the first term of (1) is at most (*r*+2*K*+2)/(*w*√*N*) and the last is at most (*J*+1)(*K*<sup>−1/4</sup> + *K*<sup>−1/2</sup>). With *J* = ⌈*K*<sup>1/8</sup>⌉ the whole of (1) is *O*<sub>*b*</sub>(*K*<sup>−1/8</sup>). **The implied constant does not depend on *D*<sub>0</sub>.** This is the single-frequency statement at ll. 129–133, and it is correct.

The packet's demand that no constant depend on the moving left endpoint is met. A full-window mean is never used to infer short-interval cancellation.

## 3. Main claims M-6 to M-12: filtration, concentration, costs

* **Filtration.** ℱ<sub>*t*</sub> reveals whole blocks with first index at most *t*. *Z*<sub>*n*</sub> is ℱ<sub>*u*<sub>*n*</sub></sub>-measurable, since a selected *m* ≤ *u*<sub>*n*</sub> lies in a block starting at or below *m*. The fresh blocks in (*l*<sub>*n*</sub>, *u*<sub>*n*</sub>] factor by independence. A straddling upper block enters only through its slots up to *u*<sub>*n*</sub>. The distinguished block contributes *M*<sub>*n*</sub>(−1). This matches Wave 1 §4.1, including its two negative controls (index-wise revelation, and overlapping cuts).
* **Nesting.** In base 3, *B*<sub>*n*+8*K*</sub> = *B*<sub>*n*</sub> + 8*K*. In general ⌊*y* + 4*K*α⌋ ≥ ⌊*y*⌋ + 2*K* for α > 1/2. This is Lean `windowBase_step` and `windowBase_cut_nesting`. **The note uses 8*K* in every base and 8*K*+1 between chunks. It never uses 3*K*.** The Wave 1 trap (3*K* fails for odd *K* with even *B*) therefore does not arise.
* **Azuma–Hoeffding.** E e<sup>λ*X*</sup> ≤ cosh(2λ) ≤ e<sup>2λ²</sup> for centered \|*X*\| ≤ 2. With λ = *a*/(4*j*) the bound is exp(−*a*²/(8*j*)). Here *a* = ε*N*/(8√2*K*) from 8*K* progressions and two components, and *j* ≤ *N*/*K*. Hence ε²*N*/(1024*K*). The union runs over at most *m*<sub>*b*</sub> progression prefixes (one per last term), 2 signs, 2 components and *e*<sup>*H*<sub>*r*</sub></sup> centres, giving (2) exactly.
* **Restoration.** Mean terms cost at most Σ\|*M*<sub>*n*</sub>(−1)\|. Tails cost 2π\|*h*\|·18·3<sup>−*K*</sup> per term, and the net costs 2π\|*h*\|·3<sup>−*N*</sup> (Lean `norm_phase_net_le_of_scale`). Omissions cost *O*(*r*+*K*+*w*). The shell sum is at most δΣ<sub>*r*≤*R*</sub>3<sup>*r*</sup> ≤ (3/2)δα*M*. Fejér kernels and ramps give the uniform word frequencies without an uncountable intersection over *C*.
* **Count (4).** Shells *t* < *p* contribute at most (3<sup>*p*</sup>−3)/2 < 3<sup>*p*</sup> ≤ √*X*. Shells from *p* on contribute at most *X*/(2*w*<sub>*p*</sub>) + 2 ≤ *X*/*w*<sub>*p*</sub> + *r*. The lower bound comes from the complete shell *r*−1. B's classes add at most one remainder slot per shell, and index 1. The phrase "up to an additive constant" is accurate because (4) already carries +*r* and a factor-2 slack.
* ***C*<sub>γ</sub>.** The description matches Phase 79 §3.1 (*P* = 16, 16³, …, places 5*P*² and *P*³). The bound γ<sub>*k*</sub> < 2·3<sup>−*k*²</sup> holds because 3<sup>−5*P*²</sup> < 3<sup>−*k*²</sup> for *k* < 2*P*. The tail after *j* = ⌈2√*N*⌉ bits is at most 3<sup>1−(*j*+1)²</sup> ≤ 3<sup>−4*N*</sup>. Then *H*<sub>*r*</sub> ≤ *j* ln 2, and *K*<sub>*r*</sub> = max(3,⌊*r*/4⌋) satisfies (S) and is nondecreasing. Since *w*<sub>*p*</sub>, *w*<sub>*r*−1</sub> ≍ *r*, the cost is Θ(*X*/log *X*) for every outcome.

## 4. §5 reconstructed line by line (S-1 to S-7)

Fix *b*, *h*, a shell and a centre *y*. The kept starts form an interval. Chunks *P* = {*p*, …, *p*+*K*−1} are consecutive and disjoint, and there are at most (2*N*/α+1)/*K* ≤ 5*N*/*K* of them.

### 4.1 The conditional second moment (S-1)

Expand

~~~math
Y_P^2=\frac1{K^2}\Bigl(K+2\,\mathrm{Re}\sum_{j=1}^{K-1}\ \sum_{n,\,n+j\in P} Z_n\overline{Z_{n+j}}\Bigr).
~~~

Then

~~~math
Z_n\overline{Z_{n+j}}=e\bigl(h(b^n-b^{n+j})y\bigr)\prod_{m\ \mathrm{selected}}e\Bigl(h\,a_m\bigl(b^{n+j}\mathbf 1_{m\le u_{n+j}}-b^n\mathbf 1_{m\le u_n}\bigr)\Bigr).
~~~

Given ℱ<sub>*l*<sub>*p*</sub></sub>, the blocks starting at or below *l*<sub>*p*</sub> give a known unit phase, and every other block is independent and uniform. The block *J*<sub>*n*</sub> lies in (*l*<sub>*n*</sub>, *B*<sub>*n*</sub>) ⊆ (*l*<sub>*p*</sub>, *u*<sub>*n*</sub>], because *l* is nondecreasing and *n* ≥ *p*. So *J*<sub>*n*</sub> is unrevealed. Every slot of *J*<sub>*n*</sub> satisfies *m* ≤ *u*<sub>*n*</sub> ≤ *u*<sub>*n*+*j*</sub>, so both indicators equal 1 and its factor is (1/*w*)Σ<sub>*m*∈*J*<sub>*n*</sub></sub>*e*(*h*(*b*<sup>*j*</sup>−1)*b*<sup>*n*</sup>*a*<sub>*m*</sub>) = *M*<sub>*n*</sub>(*b*<sup>*j*</sup>−1). Every other fresh block gives an average of unit phases, which has modulus at most 1. This covers blocks straddling *u*<sub>*n*</sub>, blocks in (*u*<sub>*n*</sub>, *u*<sub>*n*+*j*</sub>] and *J*<sub>*n*+*j*</sub>. Hence \|E(*Z*<sub>*n*</sub>*Z̄*<sub>*n*+*j*</sub> \| ℱ<sub>*l*<sub>*p*</sub></sub>)\| ≤ \|*M*<sub>*n*</sub>(1−*b*<sup>*j*</sup>)\|, and E(*Y*<sub>*P*</sub>² \| ℱ<sub>*l*<sub>*p*</sub></sub>) ≤ *V*<sub>*P*</sub>.

**Attacks that fail:**
1. *Unequal upper cuts.* They only affect blocks other than *J*<sub>*n*</sub>, which are bounded by 1.
2. *A distinguished block revealed by an earlier observation of the chunk.* Conditioning happens at *l*<sub>*p*</sub>, before the chunk, and nothing in the chunk is exposed.
3. *J*<sub>*n*</sub> *meeting a remainder.* Kept starts exclude this.
4. *Dependence on y.* The modulus bound is uniform.

The checker's `chunk()` verifies the expansion exactly on a 6-observation, 6-block toy with nondecreasing cuts, including the common-slot identity (phase × (1−*b*<sup>lag</sup>)).

### 4.2 Growing multipliers and the hypothesis *K* = *o*(*r*) (S-2)

The lag-*j* frequency is *D*<sub>0</sub> = \|*h*\|(*b*<sup>*j*</sup>−1) ≤ \|*h*\|*b*<sup>*K*−1</sup>. This is nonzero for every *b* ≥ 2 and *j* ≥ 1, and for *b* = 2, *j* = 1 it equals \|*h*\|. The uniform lemma of §2 needs \|*h*\|*b*<sup>*K*−1</sup>9<sup>*K*</sup> ≤ √*N*, that is,

~~~math
r\ \ge\ 4K+2(K-1)\log_3 b+2\log_3|h| .
~~~

Under *K* = *o*(*r*) this holds for *r* ≥ *r*<sub>0</sub>(*b*,*h*), and the constant then depends on *b* only. For each lag every *n* lies in at most one chunk. So Σ<sub>*P*</sub>*V*<sub>*P*</sub> ≤ 5*N*/*K*² + 2*K*<sup>−2</sup>Σ<sub>*j*<*K*</sub>Σ<sub>*n*</sub>\|*M*<sub>*n*</sub>(1−*b*<sup>*j*</sup>)\| ≪<sub>*b*</sub> (*N*/*K*)*K*<sup>−1/8</sup>, and Cauchy–Schwarz gives Σ√*V*<sub>*P*</sub> ≪<sub>*b*</sub> (*N*/*K*)*K*<sup>−1/16</sup>.

**Witness that *K* = *o*(*r*) cannot be relaxed to *K* ≤ *cr*.** The display forces *r*/*K* ≥ 4 + 2log<sub>3</sub>*b* − *o*(1), which is unbounded in *b*. These are exact integer thresholds (least *r* with (*b*<sup>*K*−1</sup>9<sup>*K*</sup>)² ≤ 3<sup>*r*</sup>, *h* = 1), computed in this review:

| *b* | *K* = 3 | 6 | 10 | 20 | 40 |
|---|---|---|---|---|---|
| 2 | 15 | 31 | 52 | 104 | 210 |
| 3 | 16 | 34 | 58 | 118 | 238 |
| 10 | 21 | 45 | 78 | 160 | 324 |
| 27 | 24 | 54 | 94 | 194 | 394 |

So for any schedule with *K* ≥ *cr*, the §5 lemma fails for every base with 4 + 2log<sub>3</sub>*b* > 1/*c*. In particular it fails at the cap *K* = *r*/4 for every *b* ≥ 2: at *b* = 2, *K* = 40 needs *r* ≥ 210 > 160. The rapid schedule therefore stays under (S), as the note says. Its control *r* = 24, *K* = 6, *b* = 10 is one instance. All bases survive under (S′) only because *r*<sub>0</sub>(*b*,*h*) may depend on (*b*,*h*), and the countable intersection over (*b*,*h*) is taken after each Borel–Cantelli step.

### 4.3 The exponential bound and the log *K* gain (S-3)

Chunks *c* and *c*+9 are 8*K*+1 observations apart, last to first. The nesting at 8*K* and the monotone cuts give ℱ<sub>*u*(last of *c*)</sub> ⊆ ℱ<sub>*l*(first of *c*+9)</sub>. *Y*<sub>*P*</sub> is ℱ<sub>*u*<sub>*p*+*K*−1</sub></sub>-measurable. Convexity on [0,1] and conditional Jensen give E(e<sup>λ*Y*<sub>*P*</sub></sup> \| ℱ<sub>*l*<sub>*p*</sub></sub>) ≤ 1 + (e<sup>λ</sup>−1)√*V*<sub>*P*</sub>.

***V*<sub>*P*</sub> is a deterministic number.** It is built from the deterministic *M*<sub>*n*</sub>. That is exactly what lets the tower iteration pull each factor out:

~~~math
\mathbb E\,e^{\lambda\sum_{P\in\pi}Y_P}\le\exp\Bigl(e^{\lambda}\sum_{P\in\pi}\sqrt{V_P}\Bigr).
~~~

This holds for each of the 9 progressions π and for any earlier history.

With λ = (ln *K*)/32, *e*<sup>λ</sup>Σ√*V* ≪<sub>*b*</sub> (*N*/*K*)*K*<sup>−1/32</sup>. The threshold ε*N*/(9*K*) gives λ*a* = ε*N*ln*K*/(288*K*). This reproduces (3) exactly. A prefix uses complete chunks plus fewer than *K* terms, and *Y*<sub>*P*</sub> ≥ 0, so one event controls every prefix and no maximal inequality is needed.

**Does the exponent truly gain log *K*?** Yes, for each fixed ε. A heuristic check, not used in the proof: each chunk has Y ≥ ε with probability at most *V*<sub>*P*</sub>/ε² ≈ *K*<sup>−1/8</sup>/ε². A fraction ε of the roughly *N*/*K* chunks being bad then costs about exp(−(*N*/*K*)ε ln(ε²*K*<sup>1/8</sup>)). That has the same order ε*N*ln*K*/*K*. The gain comes from the mean being small (*K*<sup>−1/16</sup> on average), not from a variance of order *N*log*K*/*K*. Under (S′), *H*<sub>*r*</sub> = *o*(*N*ln*K*/*K*) and the *O*<sub>*b*</sub> term is *o*(ε*N*ln*K*/*K*). So the exponent is eventually at most −ε*N*ln*K*/(576*K*), which is summable because *N*/*K* ≫ 3<sup>*r*</sup>/*r*.

**Measurability and hidden dependence.** I found no leak. Each conditioning field is a block field ℱ<sub>*t*</sub>. Every quantity bounded is either deterministic (*V*<sub>*P*</sub>, *M*<sub>*n*</sub>) or measurable at the next field. The proof uses no independence between progressions and no independence between shells.

### 4.4 Costs on the grouped images (S-5 to S-7)

* **Entropy.** The upper count log<sub>2</sub>*Y* + *u* + 2 + (*Y*+1)/(2(*u*−1)) at *Y* = 4*N* matches LS-27 §3.3, and its derivation holds verbatim for the carry-over rule (Phase 80 Prop. 5.5(2)). The lower count uses at most *O*(*u*²) marks through 2*N*, at most *u* elements per group and the 7*a*<sub>*m*</sub>/8 separation, valid since 7·3<sup>2*N*</sup> > 16*N*. So *H*<sub>*r*</sub> = Θ(*N*/*L*(*N*)) for both images, and log 2 more for their union.
* **Schedule.** *K*<sub>*r*</sub> = max(3,⌊*f*(*L*(3<sup>*r*</sup>))⌋) is nondecreasing because *L* and *f* are. *L*(3<sup>*r*</sup>) = *O*(log *r*) gives *K* = *o*(*r*). For *f*(*t*) = *t*√ln*t*, *KH*<sub>*r*</sub>/(*N*ln*K*) ≍ √ln*t*/ln*t* → 0. Jumps of *L* move *K* by the factor *f*(*t*+1)/*f*(*t*) → 1.
* **Cost.** *L*−1 = *L*(log<sub>2</sub>*X*) ≤ *L*(3<sup>*p*</sup>) holds once 3<sup>⌊*r*/2⌋</sup> ≥ 1.59(*r*+1). Also *L*(3<sup>*r*−1</sup>) ≤ *L*(*X*). Then (4) gives *d*<sub>*D*</sub>(*X*) between *X*/(3*f*(*L*)) − 1 and (3+*o*(1))*X*/*f*(*L*−1) + √*X* + *r*. So the count is **Θ(*X*/(*L*√log *L*)) = *o*(*X*/*L*)**, surely given the schedule, with normality almost surely. The η-family and the union statement follow in the same way.
* **Scope.** This is an existence result for a selector fixed after the image. It is not disjoint from the groups and not admissible (its cost exceeds *L*(*X*)). The note says all of this. *X*/(*L*log*L*) only saturates (S′); no lower bound for arbitrary selectors follows.

**Required clarification.** The Wave 1 report ([A-independent §6.4 and §8 item 7](A-independent.md#64-grouped-residual-image-ψ-and-the-carry-over-image-a-15)) calls ω(*X*/*L*) on Ψ a floor of "the method". That floor is correct only under (S) and is **overturned under (S′)** by this note. [Phase 80 Prop. 3.6(b)](../../notes/phase80/Costs/README.md#36-floors-of-the-a-route-and-comparison-with-ls-23) and the [§5.6 Consequence](../../notes/phase80/Costs/README.md#56-an-entropy-floor-for-every-thin-layout) concern A's **independent-bit** family under the entropy relation (S). They remain valid as stated. The note should say this in one sentence near l. 495, so that integration does not keep the superseded floor in Results or in the registry.

## 5. Coupling and the B interface (C-1, C-2)

* **Coupling.** In a uniform permutation of *w* labels, label 0 sits at each position in (*w*−1)! of the *w*! permutations, independently across blocks. So A's law is exact. B's class 0 also contains 1 and the first slot *E* of each nonempty remainder, since remainders take labels 0…*s*−1 in order. Hence δ<sub>0</sub> = 2/3 + Σ*a*<sub>ρ<sub>*r*</sub></sub>, exactly the Wave 1 value. Shells with *w* = 1 have no remainder and agree identically. **No circularity:** *R* depends on the schedule, but the schedule depends on *C* only through *H*<sub>*r*</sub>. *H*<sub>*r*</sub> is invariant under *y* ↦ *y* − *U*(*R*) and *y* ↦ −*y* − *U*(*R*), so the same schedule serves the translated and reflected inputs. The note implies this ("unchanged size"). It should say it explicitly.
* **(H<sub>A</sub>).** B ([B-independent §2](B-independent.md#2-exact-interface-with-a)) keeps cuts with *l*<sub>*n*</sub>+1 ≥ *N* and *u*<sub>*n*</sub> < 3*N* − 2*t*, chooses the earliest complete block, and uses *M*<sub>*n*</sub>(*d*) = *w*<sup>−1</sup>Σ*e*(*hd b*<sup>*n*</sup>*a*<sub>*m*</sub>), which is the same function as A's. The upper conditions coincide (*E* = 3*N* − 2*s*). The lower conditions differ: *l*<sub>*n*</sub> is even and *N* is odd, so A's set lacks exactly the starts with *l*<sub>*n*</sub> = *N*−1. These have *B*<sub>*n*</sub> fixed, so *x* lies in an interval of length 2, which contains at most ⌊2/α⌋+1 ≤ 4 integers. Their lowest retained slot is *N*, so §3 even applies to them verbatim. Either way (H<sub>A</sub>) follows for B's good set, for every fixed *b*, *h* and finite list of nonzero *d*, at the cost of *O*(1) per shell. "Earliest block" is one of the choices §3 allows. **Correction:** state this offset at ll. 126–128, which currently say only "on dropped starts one may charge 1".

## 6. Effectiveness and negative controls (E-1 to E-4)

* **Extraction.** Tests with *b*\|*h*\| > *T* have weighted score at most (4*N*+1)/(*Nb*\|*h*\|) ≤ 5/*T*. For a fixed finite list, (2) with §3 or (3) bounds the failure probability uniformly in earlier choices. So min score ≤ max(ε, 5/*T*) eventually, and a 1/*r*-minimizer also tends to 0.
* **Rate.** There are 2*r*² tests. The bound 2*r*²·4(4*N*+1)*m*<sub>*r*</sub>*e*<sup>−ε²*N*/(1024*K*)</sup> equals 1/2 at the stated ε<sub>*r*</sub>. The progression-length and observation-count constants hold uniformly over α ≥ log<sub>3</sub>2. The displayed rate omits (1)'s term *D*<sub>0</sub>(*r*+*K*)9<sup>*K*</sup>/(*wN*) ≤ *D*<sub>0</sub>*r*/√*N*, but that term is *o*(*K*<sup>−1/8</sup>) under (S). So *O*<sub>*b,h*</sub>(*r*<sup>−1/8</sup>) on *C*<sub>γ</sub> and *O*<sub>*b,h*</sub>((log *M*)<sup>−1/8</sup>) after splitting at *R*/2 stand.
* **Computability.** Only integer comparisons of *b*<sup>*n*</sup> with 3<sup>*k*</sup> (*n* < 3*N*/α < 6*N*), rational phases and certified approximations to within 1/(4*r*) are needed. The nonmonotone current-entry schedule keeps *K* → ∞ and the entropy relation, and only §6's (4) needs monotonicity, which the note excludes. This is consistent with LS-26's effective variant.
* **Negative controls.** The LS-26 obstruction uses points *y*<sub>*i*</sub> = *U*(*D*<sub>*i*</sub>) − *U*<sub>*i*</sub>(*D*<sub>*i*</sub>) in [0, 3<sup>−*i*</sup>], at most *j*+1 centres at radius 3<sup>−*j*</sup>. Next comes the diagonal singleton against a fixed first-slot rule, with the schedule independent of the singleton. Finally (1−2/*K*)<sup>*K*</sup> → *e*<sup>−2</sup> for Bernoulli(1/*K*) bits. All three are correct and are stated as limitations of mechanisms only.

## 7. Lean proposals (L-1)

These were not typechecked, and their status remains **Open**. Each statement is true:

* `slot_partition`: the forward direction gives *i* < (*q*+1)*w* ≤ (*N*/*w*)*w*. The converse takes *q* = *i*/*w*, which is unique. `hi` is unused.
* `complete_block_retained`: take *q* = ⌈*a*/*w*⌉. `hstart` forces *N* + 2*a* to be odd, because `windowBase` is even (`windowBase_even`). Slots *a* … *a*+*K*−1 map to *N*+2*a* … *B*−1, which lie in `retained B K` = odd integers in (*B*−2*K*, *B*]. `hk` (2*w* ≤ *K*+1) and `ha` give *q* < *N*/*w*.
* `grid_endpoints`: take the largest grid indices below *a* and below *b*. The step bound is ⌈*K*/*J*⌉ = (*K*+*J*−1)/*J*, and *i* ≤ *j* follows from *a* ≤ *b*.
* `selected_prefix`: blocks with (*q*+1)*w* ≤ *j* are counted. Counted blocks have *qw* < *j*. `hj` is unused.

**Correction:** drop or use `hi` and `hj`, or the unused-variables linter will report them. No signature covers §3 or §5. The note says so ("no formal coverage of either probabilistic argument").

## 8. Required revisions (all minor; no conclusion changes)

1. **§5, l. 343.** Name the onset: \|*h*\|*b*<sup>*K*</sup>9<sup>*K*</sup> ≤ √*N* holds for *r* ≥ *r*<sub>0</sub>(*b*,*h*), and the constant in (3) depends on *b* only. Add the remark that *K* ≤ *cr* fails for bases with 4 + 2log<sub>3</sub>*b* > 1/*c* (§4.2 witness).
2. **§5, ll. 360–369.** State that *V*<sub>*P*</sub> is deterministic, and that this is what allows the iteration.
3. **§5, l. 317.** State that (S′) is incomparable with (S), not weaker. The rapid schedule *K* = ⌊*r*/4⌋ satisfies (S) but not (S′). The log *N* term in (S′) is not used by (3).
4. **§6, near l. 495.** Add one sentence: the *o*(*X*/*L*) cost supersedes the Wave 1 "ω(*X*/*L*) method floor", which holds only under (S). Phase 80 Prop. 3.6(b) and §5.6 concern the independent-bit family under (S) and are unaffected.
5. **§3, ll. 126–128.** Record the B offset: B's good set adds the starts with *l*<sub>*n*</sub> = *N*−1, at most 4 per shell, whose lowest retained slot is *N*.
6. **§6 Coupling.** Say explicitly that the schedule depends only on *H*<sub>*r*</sub>, which is translation- and reflection-invariant, so the dependence of *R* on the schedule creates no circularity.
7. **§8 Lean.** Remove the unused hypotheses `hi` and `hj`.
8. **§8 replay text.** Tell Windows readers that `core.autocrlf=true` checks out `expected_output.txt` with CRLF endings, so a working-tree `cmp` fails. Replay from `git -c core.autocrlf=false archive`, or have the coordinator add an `eol=lf` attribute. Describe `controls()`'s "growing frequency slack" (equivalent to *b* ≤ 3<sup>*b*</sup>) and "exposure control" (a slot count) as descriptive checks, not decisive ones.

**Strongest surviving conclusions.** Under (S) the theorem holds as stated, and on *C*<sub>γ</sub> the cost is Θ(*X*/log *X*) at every cutoff, for every outcome and in every base. Under (S′) the theorem holds with concentration exponent ε*N*log*K*/*K*. On Ψ, on its carry-over variant and on their union this gives cost Θ(*X*/(*L*√log *L*)) = *o*(*X*/*L*). The common lemma holds uniformly in frequencies with *D*<sub>0</sub>9<sup>*K*</sup> ≤ √*N*. Optimal costs, the admissible budget and disjoint selection remain **Open**.

## 9. Hail replay receipt (Finite certificate)

I sent the committed blobs from `140aaadf` with `git -c core.autocrlf=false archive --format=tar HEAD notes/phase81/Selector`. The tar travelled as base64 inside a script piped to `ssh -o BatchMode=yes hail 'bash -s'`. The script ran `umask 077; T=$(mktemp -d /tmp/p81a.XXXXXXXX); trap 'rm -rf -- "$T"' EXIT`. I did not use WSL. Environment: Hail, `Linux 7.0.0-43-generic`, Python 3.14.4, 2026-12-21 03:51 UTC.

~~~sh
sha256sum checker.py inputs.json expected_output.txt README.md
python3 -I -B checker.py > plain 2> err1      # exit 0, 4.64 s wall
python3 -I -B -O checker.py > opt 2> err2     # exit 0, 4.71 s wall
cmp plain expected_output.txt                 # identical
cmp opt expected_output.txt                   # identical
cmp plain opt                                 # identical
wc -lc plain err1 err2                        # 27 lines, 1130 bytes; both stderr empty
find . -name __pycache__                      # none
~~~

| File (as run, LF) | SHA-256 |
|---|---|
| `checker.py` | `fb882680e2222dd94a7fba54235977e561674372d2f3ae68d4f1fecc3afed84c` |
| `inputs.json` | `5cbabea56de4928fcdfc72b52bcc93cb29ecf5937aac3d010d757b537b2ad296` |
| `expected_output.txt` = `plain` = `opt` | `608c74ce49962e708a288024af3d02acfb18eff77762ac1fc54c4ffb67ca8bad` |
| `README.md` | `5afb319c4326555185bc911b3132afa3aa003bc759ac09358463f655718d80f9` |

These equal `git show 140aaadf:<path> | sha256sum` locally. Afterwards `ls -d /tmp/p81a.*` on Hail reported no such directory. `~/wave3b-timing` was not entered or modified. A single read-only `ls -ld` showed it unchanged (mtime 19 December).

**Transport trap, disclosed.** My first attempt used plain `git archive` on this Windows worktree with `core.autocrlf=true`. That shipped CRLF copies (`expected_output.txt` hash `891f7baf…`), so `cmp` failed at byte 32, even though the checker's output already hashed to the committed LF blob `608c74ce…`. The rerun above with `core.autocrlf=false` is the receipt.

**What the replay covers.**
* `grid()`: 33,741 rounded intervals for 3 ≤ *K* ≤ 64 and *J* ≤ 23, 2,200 of them empty.
* `toy()`: shells *r* = 3, 4, 5 with *K* = 6, 9, 12, deliberately above the *r*/4 cap, in bases 2, 3, 4, 5, 9, 10 and 27. It checks the centre bracket, the scaled tail, 8*K* nesting, the dropped-start bound, consecutive kept starts, the first complete block, the exact model numerator and 9-chunk nesting.
* `counts()`: the rapid schedule through shell 320 at 1,530 prefixes, plus permutations of width at most 6.
* `conditional()`: all three outcomes of a straddling old block, single and paired.
* `chunk()`: 2,304 ordered terms.
* `controls()`.

These are finite facts. They bear on no limit and no almost-sure statement.
