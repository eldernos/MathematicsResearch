# External exponents, complexity, and the determinant obstacle

Stage 0.3 and Track G ask whether four unrefereed exponent arguments, together with two complexity theorems, change the digit distribution of any constant already under study. They do not decide normality, a positive digit frequency, or a strict discrepancy bound. They do yield two precisely labelled conclusions. From published inputs, the base-*b* factor complexity of *e* and of 1/*e* satisfies a limsup bound 4/3. From the unrefereed statement *μ*(ln 2)=2, the offset-two Taylor orbit of ln 2 has natural density one of starts whose next *n* innovations are not all neutral. The same density statement is realized by the Kempner–Fredholm number, which has exponent 2, *O*(log *N*) binary transitions, a missing word, and maximal discrepancy.

The baseline of this note is `8a24992de91233bd61a7badc9ec9b1374fbc6367`. No registry entry is altered. Cross-model review and an external Lean comparator are not human peer review, and neither was replayed in this repository.

## 1. The six sources

Throughout, *b* ≥ 2 is an integer, and the factor complexity *p*(*ξ*, *b*, *n*) counts distinct length-*n* blocks in the canonical base-*b* expansion of *ξ*, the expansion that does not end in infinite *b*−1. Logarithms are natural. The irrationality exponent is

$$
\mu(\xi)=\sup\left\{\nu>0:\ \left|\xi-\frac{p}{q}\right|<q^{-\nu}\text{ for infinitely many integers }q>0\right\}.
$$

Dirichlet's theorem gives *μ*(*ξ*) ≥ 2 for every irrational *ξ*. An eventual bound |*ξ*−*p*/*q*| ≥ *q*^{−*ν*} for every *ν* > 2 is exactly the statement *μ*(*ξ*) ≤ 2.

### 1.1. OpenAI, 24 September 2026

The manuscript *The irrationality exponent of π is 2* is the PDF in [openai/math](https://github.com/openai/math/blob/adc7f1241b42e322a6451854ab7e4b4c146bf78a/preprints/The-irrationality-exponent-of-pi-is-2-September-24-2026/paper.pdf). That blob was added in commit `adc7f1241b42e322a6451854ab7e4b4c146bf78a` on 6 October 2026 and is unchanged on `main` at `3344da59991ed94f9ba711217b29c1d760badfa6`, inspected 30 November 2026.

**Theorem 1.1.** For every real *ν* > 2 there is an integer *Q*(*ν*) such that |*π*−*p*/*q*| ≥ *q*^{−*ν*} for all integers *p* and all integers *q* ≥ *Q*(*ν*). Thus *μ*(*π*)=2. The threshold depends on *ν* and is not effective. The fractions need not be reduced. The theorem does not give a constant *c* > 0 with |*π*−*p*/*q*| ≥ *c*/*q*².

The selected Lean statement is `OAI.PiExponent.main` in `lean/OAI/NumberTheory/PiExponent/Main.lean`, matched to the comparator file described in [`lean/docs/017.md`](https://github.com/openai/math/blob/main/lean/docs/017.md). It contains both the eventual bound and the supremum characterization of the exponent. The scope note places convergence of Σ 1/(*n*³ sin² *n*) outside that selected statement. An external comparator log from 26 October 2026 reports the challenge accepted under the standard axioms `propext`, `Classical.choice`, and `Quot.sound`. That log was read as a public record. This repository did not rebuild the library.

The argument fixes a dimension, then chooses separated denominator weights above centre-independent thresholds, and only afterwards lets the interpolation degree tend to infinity. Lemma 4.1 opens a positive gap only for *ν* > 2: its proof selects a rational parameter *b* in the interval (1/2, 1−1/*ν*), and that interval is empty for *ν* ≤ 2.

**Evidence.** Unrefereed preprint, with an external formalization of the exponent statement. Not a published theorem and not a kernel check of this repository.

### 1.2. Liu, Jiang, and Zhang, arXiv:2610.10192

Version 1 was submitted on 7 October 2026. Its abstract says: "This remains a research draft under audit; the reorganization does not constitute independent certification of its mathematical conclusions." Version 3, submitted on 5 November 2026, is the text used below. Its arXiv metadata abstract no longer contains that sentence. The paper body asserts that the results have been formally verified in Lean. The arXiv record has no ancillary Lean files, and no formalization was replayed here.

**Theorem 1.** For every rational *r* > 0 with *r* ≠ 1, and every real *ν* > 2, there is a positive integer *Q*(*r*, *ν*) such that

$$
\left|\log r-\frac{p}{q}\right|>q^{-\nu}
$$

for all integers *p* and all integers *q* ≥ *Q*(*r*, *ν*). Hence log *r* is irrational and *μ*(log *r*)=2. The threshold depends on *r* and *ν*, no effective value is obtained, and the fractions need not be reduced. In particular the theorem does not give *c*(*r*)/*q*².

The parameter step is their Lemma 5, cited as the OpenAI lemma above, so it has the same restriction *ν* > 2. Section 8 records that the Serre-vanishing threshold is not estimated. Corollary 12 extends the exponent 2 to every nonzero rational linear combination of such logarithms, and then to its rational affine images. Corollary 13 covers log *α* whenever *α* > 0, *α* ≠ 1, and *α*^*D* is rational for some positive integer *D*. The integer-determinant step uses rationality of *r*. A general algebraic argument would require conjugate estimates, which this paper does not supply.

**Evidence.** Unrefereed preprint. Version 1 labels itself a draft under audit. Version 3 is a revised manuscript whose formalization claim was not replayed. It is not adopted as an established repository input.

### 1.3. Chudnovsky, arXiv:2611.30820v1

Submitted 23 November 2026, with Lean sources in the ancillary files. This library was not built here.

**Theorem 1.1.** Let *a*₁, …, *a*ₙ be positive rationals with no nontrivial power relation, and write *H* for the maximum of 1 and the absolute values of the integer coefficients. For every *ε* > 0 there is a constant *C* > 0 such that every nonzero form satisfies

$$
|h_0+h_1\log a_1+\cdots+h_n\log a_n|\ge C\,H^{-n-\varepsilon}.
$$

The constant *C* is not effective. The exponent *n* is best possible by Minkowski's theorem. For *n*=1 the display is *μ*(log *a*)=2. The paper attributes that case to Liu–Jiang–Zhang and to arXiv:2610.28079, and its Lean deduction of the one-logarithm case calls `rationalLogarithm_strict_eventualLowerBound` from the supplement of the latter. The new induction is the passage to *n* ≥ 2, including forms with a constant term. Corollary 1.2 is the case *h*₀=0. Baker's theory still supplies the effective bounds with a worse exponent.

**Evidence.** Unrefereed preprint. The one-logarithm case is not an independent source for *μ*(ln 2)=2.

### 1.4. Chudnovsky, arXiv:2611.35134v1

Submitted 25 November 2026. The ancillary Lean files were not built here. The paper states that the final theorems use only `propext`, `Classical.choice`, and `Quot.sound`, and that the fifteen new files contain no `sorry`.

Let *a* > 0 be real algebraic, *a* ≠ 1, with conjugates *a*₁, …, *a*_*d*, and let *r*(*a*) be the rank of the multiplicative group generated by the ratios *a*ᵢ/*a*ⱼ. Then 0 ≤ *r*(*a*) ≤ *d*−1, and *r*(*a*)=0 if and only if some positive power of *a* is rational.

**Theorem 1.1.** 2 ≤ *μ*(log *a*) ≤ *r*(*a*)+2.

Thus *μ*(log *a*) ≤ *d*+1, and *μ*(log *a*) ≤ 3 for every positive quadratic *a* ≠ 1. The paper records *μ*(log *φ*) ≤ 3, *μ*(log(1+√2)) ≤ 3, and *μ*(log(2+√3)) ≤ 3, where *φ*=(1+√5)/2. Equality *μ*(log *a*)=2 when a power of *a* is rational is the rank-zero case, already the content of the rational-logarithm theorem. The lower bound is Hermite–Lindemann plus Dirichlet. The upper bound is ineffective.

**Evidence.** Unrefereed preprint. A bound *μ* ≤ 3 does not meet the range in which the complexity theorem of §1.6 is nontrivial.

### 1.5. Adamczewski, published 2010

B. Adamczewski, *On the expansion of some exponential periods in an integer base*, Math. Ann. **346** (2010), 107–116, [doi:10.1007/s00208-009-0391-z](https://doi.org/10.1007/s00208-009-0391-z). The preprint arXiv:1205.0961 is a later posting of this article. The theorem below was read in the published text.

**Theorem 1.** If *ξ* is irrational and *μ*(*ξ*)=2, then for every integer *b* ≥ 2,

$$
\lim_{n\to\infty}\bigl(p(\xi,b,n)-n\bigr)=+\infty.
$$

The proof routes through the Diophantine exponent of a low-complexity word: a bounded difference *p*(*n*)−*n* forces that exponent to exceed 2, and the exponent of the digit word is at most *μ*(*ξ*). Corollary 2 applies the theorem to *e*, using Euler's continued fraction

$$
e=[2;1,2,1,1,4,1,1,6,\ldots]
$$

and the identity *μ*=limsup(2+log *a*ₙ₊₁/log *q*ₙ). The partial quotients grow linearly, so the logarithm ratio tends to 0 and *μ*(*e*)=2.

The conclusion counts blocks that occur at least once. It does not force liminf *p*(*n*)/*n* to be infinite, a positive frequency, positive entropy, or recurrence of any named block with positive lower density. Phase 33 already cites this corollary for the run-length consequence *μ*(*e*)=2, in [factorial.md](../phase33/factorial.md). The divergence *p*(*e*, *b*, *n*)−*n* → ∞ is that published corollary. It is not a new deduction.

### 1.6. Bugeaud, Kaneko, and Kim, 2026

Y. Bugeaud, H. Kaneko, and D. H. Kim, *On the irrationality exponent of real numbers with low complexity expansion*, Monatshefte für Mathematik, published online 24 November 2026, [doi:10.1007/s00605-026-02243-w](https://doi.org/10.1007/s00605-026-02243-w). Crossref lists the article as a journal article on that date and assigns neither volume nor pages. The theorem text checked here is arXiv:2510.17177v3, revised 20 March 2026. Bugeaud's publication list records the same title as Monatsh. Math.

**Theorem 1.3.** Let *ξ* be irrational, with exponent *μ*, and let *b* ≥ 2. If *μ*=2, then

$$
\limsup_{n\to\infty}\frac{p(\xi,b,n)}{n}\ge\frac43.
$$

If *μ* > 2, then

$$
\limsup_{n\to\infty}\frac{p(\xi,b,n)}{n}\ge 1+\frac{\mu+1-\sqrt{81(\mu-2)^2-10\mu+29}}{8(\mu-2)}.
$$

The second bound tends to 4/3 as *μ* ↓ 2. It equals 1 at *μ*=11/5 and is strictly less than 1 at *μ*=3. Since every irrational expansion has *p*(*n*) ≥ *n*+1, a lower bound of 1 or less adds nothing. The hypothesis *μ* ≤ 3, including the quadratic logarithms of §1.4, therefore yields no complexity conclusion from this theorem. The count is again ordinary factor complexity. The paper's earlier comparison bounds at *μ*=2 were 8/7 and (1+√2)/2; Theorem 1.3 replaces those limsup bounds.

**Evidence.** Published journal article. The repository had not recorded Theorem 1.3.

## 2. Deductions whose inputs are published

**Theorem A.** For every integer *b* ≥ 2,

$$
\limsup_{n\to\infty}\frac{p(e,b,n)}{n}\ge\frac43,\qquad\limsup_{n\to\infty}\frac{p(1/e,b,n)}{n}\ge\frac43.
$$

The same divergence *p*(1/*e*, *b*, *n*)−*n* → ∞ holds. Both statements count blocks that occur at least once.

**Proof.** Euler's continued fraction gives *μ*(*e*)=2, as recorded in §1.5. Theorem 1.3 of §1.6 gives the limsup for *e*. For the reciprocal, suppose |1/*e*−*a*/*b*| < *b*^{−*ν*} for infinitely many *b* > 0 and some *ν* > 2. For all large such fractions, *a* ≠ 0 and |*a*| is comparable to *b*/*e*. Then

$$
\left|e-\frac{b}{a}\right|=\frac{e\,|b|}{|a|}\left|\frac1e-\frac{a}{b}\right|<C_\nu\,|a|^{-\nu}
$$

with a constant *C*_*ν* coming from the bounded ratio |*b*|/|*a*|. Every exponent strictly between 2 and *ν* therefore occurs infinitely often for *e*, contradicting *μ*(*e*)=2. The symmetric argument gives *μ*(1/*e*) ≥ *μ*(*e*). Thus *μ*(1/*e*)=2. Theorem 1 of §1.5 and Theorem 1.3 of §1.6 apply to 1/*e*. ∎

**Evidence.** Paper deduction. The inputs are Euler's continued fraction, Adamczewski's published theorem, and the Monatshefte article. No unrefereed preprint is used. The limsup for *e* and both statements for 1/*e* are not recorded in the Phase 33 benchmark entries BC-16 and BC-17. They do not alter those open statuses: BC-45, the Kempner–Fredholm number, has *μ*=2 by Shallit's bounded partial quotients and still satisfies *D*ₙ → 1.

For every algebraic irrational, Adamczewski–Bugeaud, Ann. of Math. **165** (2007), 547–565, already gives liminf *p*(*n*)/*n*=∞ in every integer base. Theorem 1.3 is weaker on that class. It gives no new classification of √2, √3, √5, or *φ*.

## 3. Conditional deductions for π and the rational logarithms

Grant Theorem 1.1 of §1.1. Then Theorem 1 of §1.5 and Theorem 1.3 of §1.6 give, in every integer base *b* ≥ 2,

$$
\lim_{n\to\infty}\bigl(p(\pi,b,n)-n\bigr)=+\infty,\qquad\limsup_{n\to\infty}\frac{p(\pi,b,n)}{n}\ge\frac43.
$$

Grant Theorem 1 of §1.2. The same two conclusions hold for ln 2, ln 3, and ln 10, and for every nonzero rational linear combination of logarithms of positive rationals. These are the constants BC-08, BC-09, BC-10, and BC-11. The repository previously recorded neither complexity statement for them. The previous complexity citation of arXiv:1205.0961, in the factorial argument for *e*, does not contain them.

These conclusions remain conditional. The missing published input is the exponent hypothesis. The 2010 and 2026 complexity theorems are published; the exponent statements of §§1.1–1.3 are not. Version 1 of arXiv:2610.10192 explicitly withholds certification. Nothing in this section is a kernel-verified theorem, and nothing in it authorizes a benchmark change.

The conditional complexity bound does not produce a positive frequency. Section 5 records a number of exponent 2 whose complexity meets the Morse–Hedlund growth *p*(*n*) ≥ *n*+1, hence is compatible with a large limsup ratio, while a named word is absent and a digit has frequency zero.

## 4. The proportional window under an exponent of 2

GF-120, proved in [log-two.md](../phase33/log-two.md), uses the bare dyadic bound from GF-72. Write *K*=3.377684. On the offset-two Taylor orbit of *x*=ln 2, for every *λ* > 0 the starts *n* whose next ⌈*λn*⌉ innovations are all neutral have upper ordinary density at most (1−*λ*/(*K*−1))₊. At *λ*=1 this upper density is at most 1−1/2.377684, so the complementary lower density is at least 1/2.377684. The exact comparison

$$
\frac{1}{2.377684}>\frac{420577}{1000000}
$$

is the source of the figure 42.0577%. The proof needs, for every *K*′ > *K* and all large *s*,

$$
\|2^s\ln 2\|\ge 2^{-(K'-1)s}.
$$

A constant run of the binary digits then has length at most (*K*′−1+*o*(1))*s*, and the innovation window is controlled because a wholly neutral innovation window forces the same small distance.

**Theorem B.** Assume Theorem 1 of §1.2 for *r*=2. On the offset-two Taylor orbit of ln 2, let *ρ*(*λ*) be the upper ordinary density of starts whose next ⌈*λn*⌉ innovations are all neutral. Then *ρ*(*λ*) ≤ (1−*λ*)₊. In particular *ρ*(1)=0, so the starts that meet a nonneutral innovation within the next *n* steps have natural density one. For every *λ* > 1 the all-neutral set is finite. The threshold in the hypothesis is ineffective, so this argument gives no explicit onset.

**Proof.** Fix *ε* > 0 and set *ν*=2+*ε*. The assumed theorem supplies *Q* such that |ln 2−*p*/*q*| > *q*^{−*ν*} for every *q* ≥ *Q*. For *s* large enough that 2ˢ ≥ *Q*,

$$
\|2^s\ln 2\|=2^s\left|\ln 2-\frac{a}{2^s}\right|>2^{-s(1+\varepsilon)}.
$$

For any *ε*′ > *ε* the stricter lower bound dominates 2^{−*s*(1+*ε*′)} for every *s*. The hypothesis of the GF-120 argument therefore holds with *K*′=2+*ε*′ and *K*′−1=1+*ε*′. That argument yields

$$
\rho(\lambda)\le\left(1-\frac{\lambda}{1+\varepsilon'}\right)_+.
$$

The right-hand side may be driven down to (1−*λ*)₊ by letting *ε*′ ↓ 0. If *λ* > 1, choose *ε*′ < *λ*−1. Then *λ* > *K*′−1, which is the emptiness range already proved for a fixed cap. ∎

The same specialization applies to every base *b* ≥ 2 in place of 2, and to ln 3 and ln 10 under the same unrefereed theorem. It is a convergence statement about growing windows. GF-88 equates *D*⁺(ln 2; 2)<1 with a positive lower density of the innovations themselves. Theorem B does not provide that density. A single nonneutral symbol at scale *s* serves every window of length *s* that covers it, and there may be only *O*(log *N*) such symbols.

Theorem 1.1 of §1.3, in the case of one logarithm and height at least 2ⁿ, returns

$$
|h_0+2^n\ln 2|\ge C\,(2^n)^{-1-\varepsilon},
$$

which is the same dyadic distance, with an ineffective *C*. It does not improve Theorem B.

## 5. The exponent does not decide the distribution

**Theorem C.** Let *κ*=Σₖ≥₀ 2^{−2ᵏ}. Then *μ*(*κ*)=2, the binary digit 1 occurs only at the positions 2ᵏ, the word 111 does not occur, and *D*ₙ(*κ*; 2)→1. Nevertheless every integer *n* ≥ 1 has a power of two in the half-open interval [*n*, 2*n*). Every binary window of length *n* therefore contains a digit 1, while the number of digit changes through position *N* is *O*(log *N*).

**Proof.** Shallit's continued fraction shows that the partial quotients are bounded, so *μ*(*κ*)=2. The binary support and the discrepancy are the recorded description of BC-45. For *n* ≥ 1 let *k* be the least integer with 2ᵏ ≥ *n*, so *n* ≤ 2ᵏ. If *k*=0, then *n*=1 and 2ᵏ=1<2. If *k*≥1 and 2ᵏ ≥ 2*n*, then 2ᵏ⁻¹ ≥ *n*, contradicting minimality of *k*. Thus 2ᵏ < 2*n*. The window of *n* digits beginning at position *n* contains position 2ᵏ and hence a digit 1. There are *O*(log *N*) powers of two up to *N*, and each contributes *O*(1) changes of digit. ∎

Theorem C is the exact obstruction to reading a distributional classification out of §§2–4. The Kempner–Fredholm number satisfies the strongest exponent hypothesis used in those sections, and it satisfies the density-one window conclusion of Theorem B, while it lies in *K*₂, omits 111, and has upper discrepancy 1. A limsup factor-complexity bound of 4/3 is a statement about distinct blocks occurring somewhere. The expansion of *κ* has at least *n*+1 distinct blocks of length *n* and still omits a block. Positive topological entropy, positive lower frequency, and *D*⁺<1 are separate properties.

The same witness answers the restricted-denominator question. The denominators of the convergent approximations to *κ* may be restricted to powers of two, or the partial quotients may be required to stay bounded, and *D*⁺ remains 1. GF-28 already records this barrier for ln 2 and for *e*. An exponent 2, effective or not, lies on the permitted side of that barrier.

## 6. Where the determinant argument stops

The π argument and the rational-logarithm argument have the same order of choices. A real *ν* > 2 is fixed. Lemma 4.1, equivalently Liu–Jiang–Zhang Lemma 5, then chooses positive rationals *θ* < *A* < *B* < 1 and *C* > 1 by placing an auxiliary rational in the interval (1/2, 1−1/*ν*). That interval is nonempty precisely when *ν* > 2. The resulting gap

$$
g=\nu A(1-\eta)-\theta-(1-\theta)
$$

is positive for a small *η* > 0. The dimension *m* is then fixed large enough that the repeated-index saving dominates the filtration errors. Only after those choices does the argument call on *m* approximations of exponent *ν*, with weights *w*ᵢ=⌈log *q*ᵢ⌉ lying above successive finite thresholds. The degree tends to infinity last. The contradiction shows that the reservoir of exponent-*ν* approximations is finite.

This order blocks each proposed transfer.

**Prescribed Taylor scales.** A neutral innovation window of length ⌈*λn*⌉ produces a dyadic approximation of exponent 1+*λ*, by the distance identity in the GF-120 proof. The gap lemma requires an exponent strictly larger than 2, hence *λ* > 1. Windows with *λ* ≤ 1 do not enter the contradiction. Windows with *λ* > 1 are already finite under the exponent hypothesis, by the elementary cap in Theorem B, before any determinant is formed. A fixed-width window is the case *λ*=0 and has exponent 1+*o*(1).

**Choosing the nodes from the orbit.** The interpolation thresholds are finite once the earlier weights are fixed, but the nodes actually used must be approximations of exponent *ν* > 2. The conclusion of the argument is that only finitely many such approximations exist. The orbit points that would be useful in a digit proof are not known to belong to that reservoir, and the method provides no estimate unless they do.

**Restricted denominators.** If the reservoir is restricted in advance to powers of *b*, the same written argument still applies, because it never uses a prime factor of *q* other than through the size of *q*. Its conclusion is the power-denominator case of *μ* ≤ 2. Theorem B is that case for *b*=2. The papers state that the resulting threshold is not effective and that no uniform *c*/*q*² follows. A bound *c*/*q*² is bounded partial quotients, which Theorem C satisfies together with maximal discrepancy.

**Several scales of one logarithm.** A product of distances ∥2ⁿⱼ ln 2∥ is not the linear form bounded by Theorem 1.1 of §1.3. That theorem, applied to one logarithm at height 2ⁿ, reproduces one dyadic distance. Applied to ln 2 and ln 3 together, it bounds *h*₀+*h*₁ ln 2+*h*₂ ln 3. A long neutral window of ln 2 is a statement about one real number at one scale. It does not make a form in two multiplicatively independent logarithms small.

**Simultaneous exceptional approximations.** The internal determinant does compare several approximations, but only after they have been chosen extremely close and successively far apart in logarithmic weight. The output retained by the theorem is a single exponent. No multiscale product for the Taylor sequence remains in the statement.

**Finite linear-form type.** The cap-two discrepancy theorem needs a quantitative form with a constant that can be used in a selection. The constant *C* in §1.3 is obtained by contradicting the existence of too many exceptional vectors. The proof supplies no value. An ineffective optimal exponent does not improve an effective discrepancy rate or an effective onset.

**Algebraic logarithms.** The rank bound *μ*(log *φ*) ≤ 3 lies outside the open interval 2 < *μ* < 11/5 on which the second display of Theorem 1.3 exceeds 1. No complexity corollary follows.

## 7. Checks

`scripts/phase34_external_inputs.py` verifies the integer comparisons used above: the GF-120 figure 1/2.377684 > 0.420577; emptiness of (1/2, 1−1/*ν*) for every tested *ν* ≤ 2 and nonemptiness for every tested *ν* > 2; the radicand identity behind the limit 4/3, the value 1 at *μ*=11/5, the value below 1 at *μ*=3, and explicit neighborhoods at excesses 1/100 and 10⁻⁶; and the exact Kempner window law through position 2¹². The script uses integer arithmetic only. On Hail, `python3` returned `ALL CHECKS PASSED`.
