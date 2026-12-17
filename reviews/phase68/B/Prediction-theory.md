# Workstream B · Prediction, entropy and collisions: audit of B1–B3

Dated 2026-12-13. Pin: `2637db3b8255e4ab45e32ef093d5310ae35d345d` (Phase 67), read-only. Scope: brief §§1–4, 11–12. S1–S2, Lambert and every other workstream are out of scope.
Evidence labels follow the project: everything below is **Paper proof** unless marked **Finite certificate** (exact enumeration in [collisions.py](collisions.py), output [collisions.out.txt](../Verification/run1.log)) or **Finite measurement**. This is internal AI review. It is not independent human review.

Read [the corrected threshold summary](../Prediction.md) and [the sharp lag proof](Lags.md) before the calculations below. The earliest draft inferred periodicity from zero density of defects, which fails for sparse changes of regime.

## 1. Sources actually read

| Source | What it proves | Difference from B1–B3 |
|---|---|---|
| Rauzy 1976, "Une généralisation du développement en base b" (**not accessed; summarized only through Becher–Carton–Figueira**) | Binary. β̲ and β̄ are error rates of the best predictor of memory ℓ, with values in [0, 1/2]. The maximum characterizes Borel-normal binary sequences. The minimum 0 characterizes the sequences that preserve normality under addition. | Binary only. Normalized error rate rather than correct count. Forward (window after) and backward (window before) versions. liminf and limsup of the prefix value. |
| [Becher–Carton–Figueira, arXiv 2406.18383](https://arxiv.org/abs/2406.18383), full text read | Defines Rauzy's two predictor functions with min over *f*: *B*^ℓ → *B*. Relates them to non-aligned block entropy by sharp bounds. Proves subadditivity of the block entropy. Lemma 2 gives the Markov-chain bound β̄(*x*) ≤ Σ π_i min(p_{i,0}, p_{i,1}) and *conjectures* equality. Lemma 3 treats a sequence in which all (ℓ+1)-word frequencies exist. | Alphabet {0,1} throughout. No base-*b* statement, no missing-symbol implication, no recurrence statement, no sparse or collision statement. **Do not attribute B1 (base *b*), B2 or B3 to this paper.** The convention "optimum tends to 1/*b* for each fixed *r* iff normal" is the binary Rauzy maximum transposed to base *b* by the elementary row argument below. |
| Phase 46 note A5–A6 (`git show 2637db3b:notes/phase46/w1-a-digit-recurrence-sol.md`, lines 95–130) | Aligned block-entropy characterization of lower finite-state dimension (external: Bourke–Hitchcock–Vinodchandran, Kozachinskiy–Shen). Theorem 10 gives the threshold log_*b*(*b*−1) for one missing digit and notes that a uniform source on the surviving digits attains it. | Lower finite-state dimension at positive density. It carries no O(log *N*) count and no rare-digit statement. |

The repository file is cited by pinned `git show` path, not by a link, so the note stays portable.

Not searched: Schnorr–Stimm, Agafonov, Dai–Lathrop–Lutz–Mayordomo and the Cantor-set literature. Absence of a citation is not a priority claim.

## 2. B1 audit

### 2.1 Statement

For a word *s* ∈ *A*^*N*, |*A*| = *b*, and *r* ≥ 0, use the starts *i* = *r*,…,*N*−1 (*N*−*r* guesses) and
*P*_*r*(*s*) = Σ_{*w*∈*A*^*r*} max_{*d*} *C*(*wd*).

**Theorem B1 (accepted, Paper proof; finite checks in collisions.py).**
(a) *P*_*r* is nondecreasing in *r* on common starts, and *P*_*r* ≥ (*N*−*r*)/*b*.
(b) For a row *w* with total *R*_*w* and excess *e*_*w* = max_*d* *C*(*wd*) − *R*_*w*/*b* ≥ 0: |*C*(*wd*) − *R*_*w*/*b*| ≤ (*b*−1)*e*_*w* for every *d*.
(c) Along any set of cuts *N*_*t* → ∞, *P*_*r*(*N*_*t*)/*N*_*t* → 1/*b* holds iff every word of length ≤ *r*+1 has frequency *b*^(−length) along those cuts. Hence "for every fixed *r*" is exactly normality, and "for *r* = *R*" is exactly equidistribution of all words of length ≤ *R*+1.

*Proof.*
(b) Σ_*d* *C*(*wd*) = *R*_*w*. Since *C*(*wd*) ≥ *R*_*w* − (*b*−1)max, we get *C*(*wd*) ≥ *R*_*w*/*b* − (*b*−1)*e*_*w*. Also *C*(*wd*) ≤ max = *R*_*w*/*b* + *e*_*w*.
(a) Merge rows: a memory-(*r*+1) predictor can ignore its oldest symbol. Compare on the common starts *i* ≥ *r*+1. The lower bound is that max ≥ average.
(c) Σ_*w* *e*_*w* = *P*_*r* − (*N*−*r*)/*b*, so *P*_*r*/*N* → 1/*b* iff Σ *e*_*w* = *o*(*N*). By (b) this gives *C*(*wd*) = *R*_*w*/*b* + *o*(*N*) for all *w*, *d* (finitely many).
Induct on length. For *r* = 0, *R* = *N*, giving all digit frequencies 1/*b*. Step: *R*_*w* is the number of occurrences of *w* in the first *N*−1 positions' windows, which equals *C*(*w*) in the prefix up to a boundary term ≤ 1. By induction *C*(*w*)/*N* → *b*^(−*r*), so *C*(*wd*)/*N* → *b*^(−*r*−1). The converse direction: finitely many frequencies, so each max is *Nb*^(−*r*−1) + *o*(*N*). By (a), *P*_*R* → 1/*b* forces *P*_*r* → 1/*b* for *r* < *R*. ∎

Boundary losses: the *r* skipped starts and the one-position shift in *R*_*w* are bounded by *r* + 1 words, hence O(*b*^*r*) of the count, which is *o*(*N*) for fixed *r*. Deterministic, and no limit assumption is needed for the one-sided statements.

**Verdict B1 (forward and converse): accepted.** The statement is not found in this form in BCF (binary, error-rate normalization). Source-checked for binary only, with the elementary argument above for base *b*.

### 2.2 Recurrence consequence (accepted)

For ternary counts, min_*d* *C*_*d* ≥ *N* − 2*M*, with equality iff the two largest counts are equal. Exhaustive: all ternary words *N* ≤ 9, base 4 and 5 smaller. In general min_*d* *C*_*d* ≥ *N* − (*b*−1)*M*.
Since counts are monotone in *N*, if *N*_*t* − 2*M*(*N*_*t*) is unbounded along cuts then every digit occurs infinitely often. A uniform gap *M* ≤ (1/2 − ε)*N* gives min_*d* *C*_*d* ≥ 2ε*N*. For a fixed target digit *d*: *C*_*d* ≥ *N* − (*b*−1) max_{*e*≠*d*} *C*_*e*, which is at least as strong.

### 2.3 What higher memory adds (new, elementary)

**Memory *r* ≥ 1 adds nothing to detection of an omitted digit.** If *d* is absent after cut *A*, then *P*_*r* ≥ *P*₀ ≥ (*N*−*A*)/(*b*−1) for every *r*. The matching worst case is a normal sequence on the other *b*−1 digits, for which *P*_*r*/*N* → 1/(*b*−1) for every fixed *r*. So no memory-*r* statistic can certify a digit by being *larger* than the omission lower bound. The only usable direction is *smaller*, and then *P*₀ is the strongest.
Higher memory is needed for the opposite question, nonnormality of balanced sequences. Example: period 012 has equal counts, *P*₀ = *N*/3, and *P*₁ = *N*−1.

**Exact identity (new bookkeeping).** If *C*₁ ≤ max(*C*₀, *C*₂), then *N* − 2*M* = *C*₁ − |*C*₀ − *C*₂|. Thus the all-symbol excess is positive on a prefix exactly if that inequality holds under this premise. Recurrence follows if the excess is unbounded. A digit of density zero is invisible unless |*C*₀ − *C*₂| is held below *C*₁. The zero-frequency example in §5 has maximum excess 1 over all prefixes *N* ≤ 2¹⁴.

## 3. B2 audit

### 3.1 Width-one threshold

The bound *H* ≤ *h*₂(*p*) + (1−*p*)log₂(*b*−1) is correct, with equality for a uniform spread over the other *b*−1 digits. Near *p* = 0 the excess over log₂(*b*−1) is *p* log₂(1/*p*) + *O*(*p*). A fixed entropy excess ε > 0 on arbitrarily long prefixes gives lower frequency ≳ ε/log(1/ε). This agrees with Phase 46 Theorem 10 and its threshold log_*b*(*b*−1). It is Phase 46 plus bookkeeping and I make no priority claim.

### 3.2 The boundary: a sharp Θ(log *N*) count

**Proposition B2 (accepted).** Let *s* ∈ {0,1,2}^*N* have *k* ones and counts (*C*₀, *k*, *C*₂), with *D* = *C*₀ − *C*₂.
(i) The number of such words is at most Σ_{*i*≤*k*} C(*N*,*i*) 2^(*N*−*i*) ≤ (*N*+1)^*k* 2^*N*. Checked exactly for (*N*,*k*) = (20,1), (30,2), (40,3).
(ii) Multinomial(*N*; *C*₀, *k*, *C*₂) ≤ 2^(*N*−*k*) C(*N*,*k*). Exhaustive for *N* < 25.
(iii) Hence the empirical width-one entropy satisfies *N*·*H*₁ ≤ *N* − *k* + log₂ C(*N*,*k*) + 2log₂(*N*+1) (standard type-class bound, quoted from memory).
(iv) For *k* ≪ *N*, up to lower-order terms,
*N*(*H*₁ − 1) ≈ *k* log₂(*N*/*k*) + 0.44*k* − *D*²/(2*N* ln 2).

**Consequence.** If the digit is absent after cut *A* (so *k* ≤ *A*), the total entropy excess over *N* bits is at most about *A* log₂ *N*. **Recurrence needs limsup *N*(*H*₁ − 1)/log₂ *N* = ∞, not merely a positive excess.** This is the O(log *N*) boundary the brief mentions, and it is sharp: *A* arbitrary insertions into a {0,2} string supply exactly that many bits. The statement I can prove is Θ(*k* log *N*) for fixed *k* and balanced other counts. I cannot sharpen the O(1) inside.

**Why short substrings all different does not help.** *n*+1 distinct words of length *n* (Morse–Hedlund minimum) is far below 2^*n*. To force a third symbol you need strictly more than 2^*n* distinct length-*n* words in a late window, which is a pigeonhole fact. Hence *n* < log₂ *N* and more than 2^*n* of the ≈ *N* windows must be first occurrences. The first-repetition theorem (R4, G) works on the opposite side, excluding certain early repetitions, and cannot reach this regime. This matches B3's remark about the diagonal.

**GF-110, GF-133, GF-141, GF-190, GF-202 and the Phase 67 binary repetition examples:** I opened the Phase 46 note only. The comparison to those other rows is **deferred**; I do not claim it.

## 4. B3 audit and new thresholds

### 4.1 Dense collision test, exponential-sum form (accepted, plus new exact forms)

With *E* = Σ *C*_*d*² and *C* = *E*/*N*², the brief's inequality *C*_*d* ≥ *N*(1/2 − *C*) is correct. A sharper form follows from *C* ≥ 1/2 − *p* + 3*p*²/2 and gives *p* ≥ (1 − √(6*C* − 2))/3.
**Exponential-sum identity (Finite certificate for all count vectors with *N* < 40; the algebra is elementary).** With *T* = Σ_{*j*<*N*} ω^{*d*_*j*}, ω = *e*^(2π*i*/3):
3*E* = *N*² + 2|*T*|², so *C* < 1/2 ⇔ |*T*| < *N*/2.
So **B3 at width one is the statement that the ternary character sum falls below *N*/2.** The omitted-digit case gives the exact minimum |*T*| = *N*/2 (alternating 02 attains it).

**Exact tolerance formulas (Finite certificate for *N* < 60 and all splits).** For counts (*C*₀, *k*, *C*₂), *D* = *C*₀ − *C*₂:
*N*² − 2*E* = 2*Nk* − 3*k*² − *D*², and 4|*T*|² = (*N* − 3*k*)² + 3*D*².

| Test | Detects digit 1 present iff | Tolerance for the 0/2 imbalance |
|---|---|---|
| B1, memory 0 (target not a strict plurality) | *k* > \|*D*\| | \|*D*\| < *k* |
| B3, width 1 | *D*² < 2*Nk* − 3*k*² | \|*D*\| < ≈ √(2*Nk*) |
| B2, width 1 (needs ω(log *N*) margin) | roughly *D*² < 2 ln 2 · *N*(*k* log₂(*N*/*k*) + 0.44*k*) | one more factor ≈ √(ln(*N*/*k*)), but the margin must be ω(log *N*), and the formula is asymptotic |

B3 detects whenever B1 does, provided 1 is not the plurality digit (exhaustive, *N* < 80). The converse is false. Counts (500, 100, 400): B1 gives excess 0 while *N*² − 2*E* > 0.
Under omission after cut *A* (*k* ≤ *A*), *N*(1/2 − *C*) = (*N*² − 2*E*)/(2*N*) ≤ *k* ≤ *A*, so an unbounded *N*(1/2 − *C*) suffices. In the *T* form, *k* ones with *C*₀ = *C*₂ give |*T*| = *N*/2 − 3*k*/2 exactly, so *N*/2 − |*T*| ≤ 3*k*/2 is sharp.

**Why this matters.** The test needs only that the number of equal-label pairs among *N* positions stay below *N*²/2 − *gN*. An equidistributed ternary orbit has ≈ *N*²/3, so the slack is a constant factor 3/2, not a vanishing error. The price is control of **all** *N*² pairs, equivalently of Fejér-weighted lag collisions over lags up to *N*.

### 4.2 Finite lags: where an adversary survives (new, elementary)

**Lag lemma (Finite certificate for windows *n* ≤ 12; the proof for all *n* is the same count).** For any window of length *n* on the alphabet {0,2}, the number of ordered equal-label pairs (diagonal included) is ≥ *n*²/2. Equivalently, the Fejér-weighted average of the lag-*k* equality frequencies *P*_*k* over lags 1,…,*n*−1, with weights *n* − *k*, is ≥ 1/2 − 1/(2(*n*−1)).
**Sharp:** equality for every balanced window (0202…, 0^*k*2^*k*, 0022 0022…).
**Consequences.**
1. A test using only lags up to *K* cannot push the weighted average below 1/2 − 1/(2*K*) on an omitted-digit sequence. Anything weaker than that cannot refute omission.
2. **Lags 1 and 2 are spoofable.** The periodic word 002 has *P*₁ = *P*₂ = 1/3, the iid-uniform ternary value, and no 1. A period-3 word on {0,2}: witness `220` (written 220220…).
3. **Three lags are possible asymptotically.** A search through period 12 is only a finite observation. Mix long stretches of 0022 and 02 in time proportions two to one. The three limits equal 1/3. Four lags are impossible on a two-letter alphabet by the five-window bound. See [the exact minimax proof](Lags.md).

### 4.3 Sparse collisions with the diagonal (accepted; sharp)

**Brief's inequality (Finite certificate: exhaustive for small (*b*,*r*,*M*)).** If *B* of *M* sampled words contain *d*, then (*M*−*B*)² ≤ (*b*−1)^*r*·Coll, where Coll counts ordered equal pairs including the diagonal. Equivalent to 1 − *B*/*M* ≤ √((*b*−1)^*r* *C*_*r*). I checked it exhaustively for (3,1,*M*≤6), (3,2,*M*≤5), (4,1,*M*≤5), (3,3,*M*≤4). The Cauchy–Schwarz proof is exactly the pigeonhole on the non-*d* words.
**The diagonal alone gives Coll ≥ *M*, so (*b*−1)^*r* *C*_*r* < 1 requires *M* > (*b*−1)^*r*.** Sharp: a binary de Bruijn sample on {0,2}^*r* has *M* = 2^*r*, Coll = *M*, (*b*−1)^*r* *C*_*r* = 1 exactly and no digit 1 (checked for *r* = 2…5). So **no strict version holds at *M* = 2^*r*.**
Coverage: an occurrence of *d* lies in at most *r* of the sampled words. Late successful windows give recurrence. A single window with a bound is not a prefix density.

**Reformulation as orbit separation (new, elementary).** Let *W*_*j* be the first *r* ternary digits of {3^*j* *y*}. If *W*_*j* = *W*_*j′* then both fractional parts lie in one half-open cylinder of length 3^(−*r*). Hence ‖(3^*j* − 3^*j′*)*y*‖ < 3^(−*r*), and the converse implication fails at the cylinder boundary. Contrapositive:

> **Packing criterion.** If *a* ≤ *j* < *m* contains 2^*r* + 1 indices whose points {3^*j* *y*} are pairwise at circle distance ≥ 3^(−*r*), then the *r*-words are pairwise distinct, so more than 2^*r* distinct words appear, so some word contains the digit 1. The digit 1 occurs among positions *a*+1,…,*m*+*r*−1.

It is sharp because the avoiding Cantor set meets 2^*r* cylinders of length 3^(−*r*) and no more. A late band gives a recurrence step; a greedy independent set gives the size (≥ *M*/Δ if each point has fewer than Δ neighbours within 3^(−*r*)).

**Rational approximants.** Let *z* = *sP*ₖ/*Q*ₖ be an admissible approximant with |*y* − *z*| < 3^(−*m*−*h*). Then for any *j*, *j′* < *m*, |(3^*j* − 3^*j′*)(*y* − *z*)| < 3^(−*h*−1). So separation of the true orbit follows from

‖(3^*j* − 3^*j′*)*z*‖ ≥ 3^(−*r*) + 3^(−*h*−1).

With *P*ₖ = 2*a*ₖ + ℓₖ*Q*ₖ (ℓₖ odd, from the brief), {3^*j*·*sP*ₖ/*Q*ₖ} = {2*s*·3^*j*·*a*ₖ/*Q*ₖ}. So this is a **finite modular statement:** the residues 2*s*·3^*j*·*a*ₖ mod *Q*ₖ for the sampled *j* are pairwise at least *Q*ₖ(3^(−*r*) + 3^(−*h*−1)) apart on **ℤ/*Q*ₖ**. With *h* ≥ *r* + 1 the additive slack 3^(−*h*−1) is at most 3^(−*r*−2). Because it is finite, it can be run on every actual *k* by computer. I have **not** run it here.

**Fejér/exponential-sum form (so the loss is visible).** Majorize the pair indicator by a Fejér kernel *K* of width 3^(−*r*). Coll ≤ *M* + Σ_{*j*≠*j′*} *K*(*u*_*j* − *u*_*j′*) = *M* + Σ_ℎ *K̂*(ℎ)(|Σ_*j* *e*(ℎ*u*_*j*)|² − *M*). The main term is ≈ *M*² 3^(−*r*), which is smaller than *M*² 2^(−*r*) by (2/3)^*r*. That ratio is the exponential room. The large sieve over |ℎ| ≤ 3^*r* gives mean-square exactly ≈ *M* whenever the points are 3^(−*r*)-separated. So the sieve returns separation and **adds nothing beyond the packing criterion.** I label this remark as proof sketch: constants not checked.

**Where larger *r* helps.** With *M* ≈ *c*·2^*r* samples, the tolerance on off-diagonal pairs is (3/2)^*r* times typical. This is the advantage over width 1, where the slack is a factor 3/2 only.

## 5. Adversarial and countermodel table

| Sequence (ternary) | B1 *N* − 2*M* | B3 *N*² − 2*E* | Memory-*r* | Lesson |
|---|---|---|---|---|
| Ternary image of a binary normal sequence on {0,2} | ≤ 0 | ≤ 0, equality at balance | *P*_*r*/*N* → 1/2 = 1/(*b*−1) for every *r* | **Every threshold in B1–B3 is attained.** |
| Alternating 0202… | 0 | 0 at even *N* (|*T*| = *N*/2 exactly) | *P*₁ = *N*−1 | Memory 0 is blind to predictability; B3 at width 1 is exactly at threshold. |
| Period 012 | *N*/3 | positive | *P*₀ = *N*/3, *P*₁ = *N*−1 | **Balanced single digits, biased pairs.** B1 at *r* = 0 sees uniformity; higher memory needed to refute normality. |
| 1 at positions 2^*j*, Thue–Morse ({0,2}) elsewhere, *N* ≤ 2¹⁴ | max over all prefixes = 1 | ≈ 0 | ≈ 1/2 | **Zero-frequency recurrent digit:** invisible to B1, as the identity predicts (14 ones against |*D*| of order 1). |
| Periodic 002 | — | — | lag-1,2 equality 1/3 | **Spoofs two lags**; no 1; lag 3 gives 1. |
| Binary de Bruijn on {0,2}^*r*, *M* = 2^*r* | — | — | — | Sparse test exactly at threshold. |
| Phase 67 alternative orbit | **not audited** | | | See §6. |

**Finite measurements (not evidence; computer arithmetic with certified boundaries):** ternary *e* (*N* = 2900 digits after the point): counts (964, 968, 968), *N* − 2*M* = 964, *P*₀, *P*₁, *P*₂ = 968, 1004, 1061; (*b*−1)^*r* *C*_*r* = 0.667, 0.445, 0.300, 0.207 for *r* = 1…4 (iid ternary: 0.667, 0.444, 0.296, 0.198). Ternary 2*e*: counts (959, 980, 961). These are measurements of finite prefixes only and do not enter any claim.

## 6. Initialized arithmetic application (honest status)

The budget. An admissible cut has 3^(*m*+*h*) ≤ *Q*ₖ*Q*ₖ₊₁/(2*s*), so the band has *m* ≈ 2 log₃ *Q*ₖ digits.
- **Counting cannot work.** The expected number of residues *a* mod *Q* whose ×3 orbit omits 1 on the first *m* digits is about *Q*·(2/3)^(2 log₃ *Q*) = *Q*^(1 − 2·0.369) = *Q*^0.262 > 1. A proportion bound over a large box cannot exclude the single actual residue *a*ₖ. This is precisely A2 item 4.
- **Sharp comparison.** With *M* ≈ 2 log₃ *Q* samples the largest word length is *r* ≈ log₂ *M* ≈ log₂ log₃ *Q*. At that scale the cylinder width 3^(−*r*) ≈ (log *Q*)^(−1.58) is much coarser than 1/*Q*. The condition is therefore "about 2 log₃ *Q* orbit points ×3^*j*·2*sa*ₖ mod *Q*ₖ contain no cluster", and nothing prevents a Cantor-like cluster of size *Q*^0.26 from existing among residues.
- **Needed estimate (open).** For a late band and *r* with 2^*r* < *M*: the number of pairs (*j*, *j′*) with ‖(3^*j* − 3^*j′*)*z*ₖ‖ < 3^(−*r*) is below *M*²2^(−*r*)(1 − ε)² − *M*, or a packing set of size 2^*r* + 1 exists. This is equivalent to a bound on Σ_ℎ over exponential sums *Σ_j e(ℎ·3^j·2sa/Q)* on a **logarithmic-length** orbit segment. Short-orbit sum results (Korobov, Bourgain–Glibichuk–Konyagin type) are *recalled, not checked*; I did not verify their ranges for composite *Q*ₖ or *m* ≈ log *Q*. They also require averaging over *a* or full subgroups.
- **Red-team (conditional).** The brief says T2 constructs a single other irrational that matches separated blocks of local approximation data and leaves its digits free elsewhere. Any within-window statistic (B1, B3 at width 1, the packing criterion on one band) depends on that band's digits and nothing else. If the alternative orbit can avoid digit 1 in a band while matching the approximants there, none of these tests can distinguish. A test is stronger than T2 allows only if it uses a relation between two bands. In B3 the cross-band pairs enter through Coll. So the only potentially surviving mechanisms are packing across **separated bands** and the consecutive-denominator identity (A1/A2). I did not verify T2's hypotheses.


The [final checks](../Verification/run1.log) correct the leading-position offset in the draft. The [independent packing experiment](../Verification/extra1.log) uses distinguishable physical cuts. The exact formula for success at all finite memories is in [Prediction](../Prediction.md).
