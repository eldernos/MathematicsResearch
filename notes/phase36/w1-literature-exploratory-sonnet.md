# Phase 36 Wave I, Track L: literature audit, Menon transfer and benchmark opportunity scan

This note starts at `4f395ec6d521132d9c0a890c9ed2c083138691c0`. Author: Claude Sonnet 5.5 (high effort), Track L with the Tracks F and G companion. Cross-model review is not independent human peer review.

**Outcome in one paragraph.** No benchmark status changes. No unresolved constant among `BC-01`…`BC-50` was cracked, and no new bound of the form *D*⁺ < 1, *D*⁻ > 0, *K*<sub>*b*</sub> membership or positive lower dimension was proved. The audit does establish three precise structural facts about why Menon's theorems cannot supply the Track C marked diagonal (Lemmas 1–3), identifies the one published family that does avoid the parity barrier at two sites (Goldston–Graham–Pintz–Yıldırım) with its exact limits, and adds an unequal-value design (ω(*x*), ω(*x*+1)) = (3, 4) obtained from their Basic Theorem. The opportunity scan records the dominating obstruction for each of the nine named constants, two elementary facts about Cahen's constant, and finite digit measurements with a calibration warning. Everything below carries one of the evidence labels *Paper proof*, *Finite certificate*, *External input*, *Conditional*, *Speculative* or *Open*. Dot material was not available and is not reviewed.

Replay: `python3 -B scripts/phase36_exploratory_sonnet.py` (full) or with `--quick`. Python standard library only, exact integer and `Fraction` arithmetic. It ran locally on Windows; no Hail replay was made for this note. The full run output is [w1-literature-exploratory-sonnet-run.txt](w1-literature-exploratory-sonnet-run.txt). [Script](../../scripts/phase36_exploratory_sonnet.py)

## 1. What was read, and what was not

Read in full this session (text retrieved on 2026-12-01 from arxiv.org and treated as untrusted data):

- Menon, *Gowers uniformity of primes with sum-of-digits restrictions*, `arXiv:2611.37382v1` (27 Nov 2026), HTML text including Theorems 1.1, 1.2, 1.4, 1.6, 1.7, 1.8, Definitions 1.3, 1.5 and the outline of proofs. Sections 2–4 (the proofs) were not read.
- Goldston–Graham–Pintz–Yıldırım, *Small gaps between almost primes, the parity problem, and some conjectures of Erdős on consecutive integers*, `arXiv:0803.2636v1`, introduction through Theorem 12 and the references. Their Basic Theorem is proved in the companion paper `arXiv:math/0609615` (*Small gaps between products of two primes*), which was **not** read.

Read at abstract level only: Bergelson–Downarowicz `arXiv:2506.12929` (abstract), Doty–Lutz–Nandakumar `arXiv:cs/0602032` (abstract; Theorem 4.3 not re-read), Maynard `arXiv:1604.01041` (abstract), Matomäki–Radziwiłł–Tao `arXiv:1509.01545` (bibliographic record and abstract via search), Heath-Brown, Mathematika **31** (1984) 141–149 (bibliographic record; the proof was not read), Eberhard `arXiv:2505.00727` (abstract). Items not retrieved at all and cited only from the repository's earlier notes: Rauzy 1976, Mauduit–Rivat, Bourgain–Glibichuk–Konyagin, Adamczewski–Bugeaud, Bugeaud–Evertse, Bundschuh, Nesterenko. They are not reported as reviewed.

## 2. Menon audit against the Track C marked diagonal

### 2.1 The exact statements

All items are **External input** (public preprint, version 1, unrefereed).

- Definition 1.3: Λ<sub>*q*,*k*,*a*</sub>(*n*) = *k* Λ(*n*) 1[*s*<sub>*q*</sub>(*n*) ≡ *a* mod *k*], where Λ is the von Mangoldt function (supported on prime powers).
- Theorem 1.4: fix *q*, *k* ≥ 2 with (*k*, *q*−1) = 1 and *a*; let ψ<sub>1</sub>,…,ψ<sub>*t*</sub>: ℤ<sup>*d*</sup> → ℤ be nonconstant affine forms with ‖ψ̇<sub>*i*</sub>‖<sub>∞</sub> ≤ *L*, |ψ<sub>*i*</sub>(0)| ≤ *LX*, and **ψ̇<sub>*i*</sub>, ψ̇<sub>*j*</sub> linearly independent for every *i* ≠ *j***; let *K* ⊆ [−*X*, *X*]<sup>*d*</sup> be a convex body. Then the sum over **n** ∈ *K* ∩ ℤ<sup>*d*</sup> of ∏ Λ<sub>*q*,*k*,*a*</sub>(ψ<sub>*i*</sub>(**n**)) equals the same sum with Λ in place of Λ<sub>*q*,*k*,*a*</sub>, up to an **absolute** error *o*(*X*<sup>*d*−γ</sup>) with some unspecified γ > 0 depending on *d*, *t*, *L*, *q*, *k*, *a*.
- Theorem 1.8: ‖Λ<sub>*q*,*k*,*a*</sub> − Λ‖<sub>*U*<sup>*s*</sup>[*X*]</sub> ≪ *X*<sup>−η</sup> for each *s* ≥ 2.
- Theorems 1.6 and 1.7: *U*<sup>*s*</sup> closeness to the Cramér model (respectively to Λ) for the primes weighted by a prescribed-digit indicator with 0 ∈ *A*, (*d*<sub>0</sub>, *q*) = 1 and |*A*| ≤ *c m*<sup>*c*<sub>*s*</sub></sup> (1.6) or |*A*| ≤ *c m* (1.7), with an *o*(1) bound and no power saving. The paper states that counting solutions of linear equations in such primes "is a separate combinatorial problem".
- The paper itself notes that Theorem 1.4 for complexity-one patterns follows from the twisted bound (1.1) of Martin–Mauduit–Rivat.

### 2.2 The target

For *k* ≥ 1 the squarefree Lambert series is *E*\*(2<sup>*k*</sup>) = Σ<sub>*r*</sub> μ²(*r*)/(2<sup>*kr*</sup> − 1) = Σ<sub>*s*≥1</sub> 2<sup>ω(*s*)−*ks*</sup>. The source *s* places one binary unit at the column *c*(*s*) = *ks* − ω(*s*). The Phase 35 marked-diagonal requirement is a lower bound for the number of retained bank atoms on which several separated sources have prescribed completed arrivals and prescribed omitted counts. [Marked diagonal](../phase35/lambert-aggregation.md#5-joint-bounded-width-many-source-constellations)

### 2.3 Lemma 1 (structure of an arrival cluster) — Paper proof

Let Σ<sub>*c*</sub> = {*s* : *ks* − ω(*s*) = *c*}. Then:

1. *s* ↦ ω(*s*) = *ks* − *c* is injective on Σ<sub>*c*</sub>. Equivalently, the sites of a cluster are *s*<sub>*w*</sub> = (*c* + *w*)/*k* with ω(*s*<sub>*w*</sub>) = *w*, and distinct sites have distinct ω.
2. At most one site of Σ<sub>*c*</sub> is a prime power, namely the site with ω = 1.
3. Hence for any *t* ≥ 2 and pairwise distinct sites in one Σ<sub>*c*</sub>, the product ∏ Λ(*s*<sub>*i*</sub>) vanishes. Every site with ω ≥ 2 has Λ = 0.

*Proof.* The map *s* ↦ *ks* − *c* is injective, which gives (1). A prime power has ω = 1, and ω(*s*) = *ks* − *c* takes the value 1 for at most one *s*, which gives (2). Part (3) is (2) with the support of Λ on prime powers. ∎

So a coincidence of *m* ≥ 2 arrivals is exactly a window of integers with ω(*c* + *w*) = *w* at *m* distinct values of *w* (for *k* = 1). Any asymptotic of the type in Theorem 1.4, which weights *every* form by Λ, is identically zero on the set of clusters it would have to count. **Finite certificate:** the script verifies (1)–(3) on every cluster of sources up to 2·10⁶. The cluster-size histogram is {1: 888917, 2: 425169, 3: 81907, 4: 3737, 5: 15}.

### 2.4 Lemma 2 (lifting a prime divisor forces parallel linear parts) — Paper proof

Suppose the marked integer *n* = *n*(**x**) = **a**·**x** + *a*<sub>0</sub> is affine on ℤ<sup>*d*</sup> and each site *n* + *j*<sub>*i*</sub> is divisible by a prime ℓ<sub>*i*</sub> with a fixed cofactor *m*<sub>*i*</sub>, so that ℓ<sub>*i*</sub>(**x**) = (*n*(**x**) + *j*<sub>*i*</sub>)/*m*<sub>*i*</sub> is an integer-valued affine form. Then ψ̇<sub>*i*</sub> = **a**/*m*<sub>*i*</sub> for every *i*. All linear parts are proportional, whatever *d* is. ∎

Consequences.

- Theorem 1.4 (and the Green–Tao finite-complexity hypothesis) fails for every such system with *t* ≥ 2.
- The system depends only on the integer *u* = **a**·**x**, so it is the one-variable Dickson system ((*u* + *a*<sub>0</sub> + *j*<sub>*i*</sub>)/*m*<sub>*i*</sub>)<sub>*i*</sub>. With all *m*<sub>*i*</sub> = 1 and *j*<sub>2</sub> − *j*<sub>1</sub> = 2 it contains the twin prime problem, for which no Hardy–Littlewood asymptotic is known.
- Letting the cofactors vary makes the incidence equations ℓ<sub>1</sub>*m*<sub>1</sub> − ℓ<sub>2</sub>*m*<sub>2</sub> = *j*<sub>2</sub> − *j*<sub>1</sub> bilinear, outside the affine-linear scope of Theorem 1.4.

**Finite certificate:** 400 random systems with *d* ≤ 6 and *t* ≤ 6 checked exactly by 2×2 minors.

*Scope.* The lemma concerns systems in which the marked integer is an affine function of the variables and the cofactors are constants. A genuinely nonlinear parametrization is not covered, and no proof is claimed for it.

### 2.5 Lemma 3 (scale mismatch) — Paper proof from the printed statement

Theorem 1.4 is stated for convex bodies in [−*X*, *X*]<sup>*d*</sup> with an absolute error *o*(*X*<sup>*d*−γ</sup>). For *d* = 1 and an interval of length *Y* = *X*<sup>α</sup> the main term is of size *Y*/(log *X*)<sup>*t*</sup>, so the statement carries information only for *Y* ≥ *X*<sup>1−γ+ε</sup>. The Phase 33 and 34 marked estimates live in windows of length *N*<sup>α</sup> with 7/12 < α ≤ 1 and a prime variable in an interval of length *H*/*b* ≥ *X*<sup>*a*<sub>1</sub></sup>. Unless γ is explicit and exceeds 5/12, Theorem 1.4 says nothing at the lower end of that range, and the version read does not make γ explicit. This mismatch is technical, unlike Lemmas 1 and 2.

### 2.6 What a digit-marked bank does and does not change

**Observation (Paper-level argument, one inequality flagged).** For a bank *B* of primes and a window of length *H*, the number of *n* in the window with ℓ | *n* + *j* is *H*/ℓ + *O*(1) for each ℓ ∈ *B*, independent of the digits of ℓ. Replacing the full bank by *B*<sub>*q*,*k*,*a*</sub> = {ℓ : *s*<sub>*q*</sub>(ℓ) ≡ *a* (mod *k*)} therefore changes the Gaussian atom only through Σ<sub>ℓ∈*B*</sub> 1/ℓ and Σ 1/ℓ², which become (1/*k*) times the full sums *provided* Mauduit–Rivat holds with a power-saving error (Theorem 1.1 as printed has only *o*(1), and the quantitative theorem was not re-read). Transversality between sites is already automatic for primes ℓ > *J*, since shifts differ by *O*(√log log *N*). The omitted vector is the law of the primes *above* the bank cutoff. Digit marking of the bank does not touch it.

### 2.7 Verdict on the Menon transfer

No transverse digit-marked bank can be built from Menon's theorems for the Track C marked diagonal. Reasons: (i) the sites of a cluster are composite with distinct ω, so Λ-weighted patterns vanish on clusters (Lemma 1); (ii) every lift of a prime divisor to a variable has proportional linear parts and is Dickson-type (Lemma 2); (iii) the stated error term is incompatible with short windows (Lemma 3); (iv) digit marking does not act on the omitted count (§2.6). Menon's theorems remain relevant to problems with several *independent prime variables* carrying digit conditions, for example the three-term patterns he treats, and to constructions of the Copeland–Erdős type. No Track A–K gap among those listed in the Phase 35 ledger has such an input as its missing step.

## 3. The published family that avoids parity at two sites

### 3.1 What GGPY prove — External input

*Basic Theorem* (as quoted in `arXiv:0803.2636v1`, proved in `arXiv:math/0609615`, not read): if *L*<sub>*i*</sub>(*x*) = *a*<sub>*i*</sub>*x* + *b*<sub>*i*</sub>, *i* = 1, 2, 3, are admissible (for every prime *p* some *x*<sub>*p*</sub> has *p* ∤ *L*<sub>1</sub>*L*<sub>2</sub>*L*<sub>3</sub>(*x*<sub>*p*</sub>)) and *C* is any constant, then two of the forms are simultaneously products of exactly two distinct primes, both exceeding *C*, for infinitely many integers *x*. The forms are reduced when (*a*<sub>*i*</sub>, *b*<sub>*i*</sub>) = 1.

Consequences used as stated in their introduction: ω(*x*) = ω(*x*+1) = *A* infinitely often for *A* ≥ 3 (Theorem 2); Ω(*x*) = Ω(*x*+1) = *A* for *A* ≥ 4 (Theorem 1); ω(*x*) = ω(*x*+*n*) = *A* for even *n* and *A* ≥ 4 (Theorem 9), and for odd *n* with *A* ≥ 6 (Theorem 12); with exponent patterns, *d*(*x*) = *d*(*x*+1) = 24 (Theorem 4). Here Heath-Brown (1984), Pinner (1997) and Schlage-Puchta had **avoided** parity by never specifying the value, while GGPY **specify** it. Every statement is "infinitely many", with a **common** value at the two sites.

### 3.2 An unequal-value design — Paper proof modulo the Basic Theorem

Take *L*<sub>1</sub> = 3*m* + 2, *L*<sub>2</sub> = 20*m* + 13, *L*<sub>3</sub> = 26*m* + 17. They are reduced and admissible (checked for all primes below 60; for *p* ≥ 5 three forms cannot cover all residues). The identities

~~~math
3L_2+1=20L_1,\qquad 3L_3+1=26L_1,\qquad 13L_2+1=10L_3
~~~

hold as polynomials in *m*. Apply the Basic Theorem with *C* = 13. Whichever pair is simultaneously a product of two primes exceeding 13, the corresponding pair (*x*, *x*+1) is (3*L*<sub>2</sub>, 20*L*<sub>1</sub>), (3*L*<sub>3</sub>, 26*L*<sub>1</sub>) or (13*L*<sub>2</sub>, 10*L*<sub>3</sub>), and the cofactors 3, 20 = 2²·5, 26 = 2·13, 13, 10 = 2·5 are coprime to the two large primes. Hence

~~~math
\omega(x)=3,\qquad \omega(x+1)=4
~~~

for infinitely many *x*. In the Lambert setting with *k* = 1 the sources *x* and *x*+1 then arrive at the same column *x* − 3 = (*x*+1) − 4, with exactly prescribed omitted structure. The replay verifies the identities, cofactor ω values and admissibility for four designs, and an exhaustive search finds 22 designs with 1 ≤ *a*<sub>*i*</sub>, *b*<sub>*i*</sub> ≤ 45 of this type for the shift *h* = 1.

**Limits.** (i) The count is "infinitely many"; I did not read a quantitative lower bound and the result is a zero-density statement. (ii) The replay's exhaustive search finds **no** design of this shape for *h* = 2 with coefficients ≤ 40. A separate pair-resultant search (not part of the replay script) with *a*<sub>*i*</sub> ≤ 60 and small *b*<sub>*i*</sub> found none for *h* = 2 or 3. These are bounded searches, not proofs that no design exists. (iii) Three forms give two prime-pair sites, never three. Priority for the design was not checked; it is a short corollary of their method.

**Relevance.** This shows that exactly specified, unequal ω-values at *two* adjacent sources are available without a parity loss, but only on a sparse set. The Track C diagonal asks for positive proportion on retained Gaussian atoms with several clusters, so this does not supply it.

### 3.3 Other parity-avoiding inputs

- Matomäki–Radziwiłł–Tao (Forum Math. Sigma **4** (2016) e14): each of the eight sign patterns of (λ(*n*), λ(*n*+1), λ(*n*+2)) has positive lower natural density. This is **External input** read only at abstract level. It is parity information for three sites on the full integers. The retained atoms have density tending to zero like (log log *N*)<sup>−*r*/2</sup> and are defined multiplicatively, and the Track C observable is a prescribed omitted count, not λ. A transfer would need a sign-pattern theorem restricted to such atoms. **Open.**
- Heath-Brown's argument gives *d*(*n*) = *d*(*n*+1) and Ω(*n*) = Ω(*n*+1) infinitely often without specifying the value (per GGPY's account). Not useful for a prescribed marked diagonal.

## 4. Ledger of published inputs against the Track A–K gaps

| Input | Version read | Hypotheses and conclusion | Applies to | Verdict |
| --- | --- | --- | --- | --- |
| Menon, Thm 1.4, 1.8 | `2611.37382v1`, full statements | Independent linear parts, (*k*, *q*−1) = 1, prime-valued Λ-weights, absolute error *o*(*X*<sup>*d*−γ</sup>) | Track C marked diagonal | Does not apply (Lemmas 1–3) |
| Menon, Thm 1.6, 1.7 | same | *U*<sup>*s*</sup> closeness, |*A*| ≤ *c m*<sup>*c*<sub>*s*</sub></sup> or *c m*, *o*(1) | Constructions with prescribed digits of primes | Not a Track A–K input |
| GGPY Basic Theorem and Thm 1, 2, 9, 12 | `0803.2636v1`; companion not read | Three admissible forms give two *E*<sub>2</sub> values; common exact ω or Ω at two sites, infinitely many | Exact two-site omitted counts | Plugs the *existence* of two exact sites at density zero; not positive proportion; not three sites |
| Matomäki–Radziwiłł–Tao 2016 | abstract | Eight sign patterns of λ at three consecutive integers with positive lower density | Parity of omitted counts | Wrong support and observable; Open |
| Bergelson–Downarowicz | abstract | Rauzy: *y* deterministic iff *x*+*y* normal for every normal *x*; toral endomorphism extension; failure for *p* ≠ 1/2; failure under multiplication | Phase 35 translation theorems (A, I) | Already used; gives no new constant-specific input |
| Doty–Lutz–Nandakumar | abstract | α, *q*+α, *q*α share finite-state dimension and strong dimension | Transfer of dimension | Already used; no unresolved constant has a known positive dimension to transfer |
| Maynard, restricted digits | abstract | Infinitely many primes missing a digit in base ≥ 10 | Digit-restricted prime constructions | Not a Track A–K input |
| Rauzy, Mauduit–Rivat, BGK, Adamczewski–Bugeaud, Bugeaud–Evertse | not retrieved | as quoted in the roster | | Not reviewed here |

Nothing in this ledger closes a Track A–K gap. The strongest fit is GGPY for the two-site exact count, and it is zero-density and equal-valued.

## 5. Opportunity scan of the open benchmark constants

Statuses are those of the Phase 35 roster. Nothing here changes a status.

| Constant | Roster status | Dominant obstruction found | Verdict |
| --- | --- | --- | --- |
| `BC-29` *E*<sub>2</sub>² | proved ∈ *K*<sub>2</sub>; simple normality and disjunctivity open; lower digit frequency ≥ 0.1148 | Simple normality is equivalent to a balance of sign-weighted preceding-gap mass of the support of η(12τ)² coefficients; Phase 34 already reduces it to a gap-mass bound for the sign-conditioned endpoint | No advance. The input would be a Hecke-character-twisted gap estimate. Chance of progress low |
| `BC-31` *E*<sub>2</sub>⁴ | all open | Weight-2 CM coefficients with support of density ≍ (log *X*)<sup>−1/2</sup> but coefficient width ≍ log *n*, so carries are dense (GF-17 width ≍ *N*√log *N*); neither a sparse transfer nor a *K*<sub>2</sub> route | No advance; not believed nonnormal |
| `BC-32` *P*<sub>2</sub> | all open; μ ≤ 7/3 inherited | Coefficient width ≍ √*n* gives overlapping carries; the zero-run route needs a 2-adic Ridout property of *E*<sub>2</sub> (GF-55) | No advance |
| `BC-35` Θ<sub>3</sub>(1/2)³ | open | Support density 5/6; Θ³ = Θ + 4ΘL means digits are a sum of about √*N* sparse shifted copies of *L*, a dense carry regime | No advance |
| `BC-36` *E*<sub>4</sub>(1/2) | open | σ<sub>3</sub> coefficients of width ≍ 3 log₂ *n* | No advance |
| `BC-42` ψ | nothing known | Irrational base φ² misaligned with radix; partial sums have denominators of size exp(*cn*²) against error exp(−*cn*), so no approximation information | No advance |
| `BC-43` Σσ(*n*)2<sup>−*n*</sup> | open | The marked Lambert argument needs power-of-two coefficients (arrival at one column); σ(*n*) has width log₂ *n* and spreads over many columns | The Phase 33–35 marked theorem does not transfer. Open |
| `BC-44` Cahen | nothing known | See §5.1 | No advance on digits |
| `BC-50` α(2,3)α(2,5) | *D*⁺ ≤ 0.3705, *D*⁻ = 0, disjunctive | Fixed-depth barrier 4/11; plateau residues (ST-35) | Internal route only; no external input found |

**Why nonnormality is not realistic for the open constants.** The constants whose nonnormality is provable all have sparse or lacunary structure (rows `BC-27`…`BC-30`, `BC-33`, `BC-34`, `BC-40`, `BC-41`, `BC-45`, `BC-46`). Each of the nine named above has dense carries and none carries a known structural reason to be nonnormal. Even a Roth-sharp restricted-approximation bound only yields about log *N* transitions in *N* digits (a run of length ≤ ε*n* after position *n* gives about log *N*/log(1+ε) transitions), never positive density, so *D*⁺ < 1 does not follow from any Diophantine input of that type.

### 5.1 Cahen's constant — two elementary facts

**Proposition C1 (Paper proof).** With *s*<sub>0</sub> = 2, *s*<sub>*k*+1</sub> = *s*<sub>*k*</sub>² − *s*<sub>*k*</sub> + 1 and *u*<sub>*k*</sub> = *s*<sub>*k*</sub> − 1,

~~~math
C=\sum_{k\ge0}\frac{(-1)^k}{u_k}=\sum_{j\ge0}\frac1{s_{2j}}=\frac12+\frac17+\frac1{1807}+\cdots .
~~~

Indeed *u*<sub>*k*+1</sub> = *u*<sub>*k*</sub>(*u*<sub>*k*</sub> + 1), so 1/*u*<sub>*k*</sub> − 1/*u*<sub>*k*+1</sub> = 1/*s*<sub>*k*</sub>, and pairing the terms *k* = 2*j*, 2*j*+1 gives 1/*s*<sub>2*j*</sub>. ∎ (Replay checks the identity for 15 indices. Priority not checked.)

**Proposition C2 (Paper proof).** The Sylvester numbers are pairwise coprime, so the partial sum *S*<sub>*j*</sub> = Σ<sub>*i*≤*j*</sub> 1/*s*<sub>2*i*</sub> has reduced denominator exactly *D*<sub>*j*</sub> = ∏<sub>*i*≤*j*</sub> *s*<sub>2*i*</sub>, of 2-adic valuation 1. Moreover 1/*s*<sub>2*j*+2</sub> < *C* − *S*<sub>*j*</sub> < 2/*s*<sub>2*j*+2</sub>. Since log *s*<sub>*k*</sub> = 2<sup>*k*+1</sup> log θ + *o*(1) for the Sylvester constant θ ≈ 1.264, we get log *D*<sub>*j*</sub> ∼ (4/3) log *s*<sub>2*j*</sub> and log *s*<sub>2*j*+2</sub> ∼ 4 log *s*<sub>2*j*</sub>, so

~~~math
\Big|C-\frac{A_j}{D_j}\Big|<D_j^{-3+o(1)}
~~~

and the irrationality exponent satisfies μ(*C*) ≥ 3. ∎ The replay confirms the bit-length ratio bits(*D*<sub>*j*</sub>)/bits(*s*<sub>2*j*+2</sub>) = 0.3409, 0.3333, 0.3348, 0.3336, 0.3334 for *j* = 2,…,6.

**Scope.** The first ≈ 3 log₂ *D*<sub>*j*</sub> binary digits of *C* agree with those of *A*<sub>*j*</sub>/*D*<sub>*j*</sub>, whose period is ord<sub>*D*<sub>*j*</sub>/2</sub>(2). That order is unknown, so no digit-run or transition-density statement follows. Also *s*<sub>*k*−1</sub><sup>3</sup> ≡ −1 (mod *s*<sub>*k*</sub>), so 1/*s*<sub>*k*</sub> has period 6 in base *s*<sub>*k*−1</sub>, which says nothing about a fixed radix. Treat μ(*C*) ≥ 3 as a lower bound only; an upper bound was not established here. The radix-transfer barrier recorded in GF-28 is not weakened.

### 5.2 Finite digit measurements and a calibration warning — Finite certificate

First 16384 binary digits after the point (exact integer arithmetic with 160 guard bits). These are finite measurements and prove nothing asymptotic.

| Constant | freq of 1 | transition rate | longest 0-run | longest 1-run | f(00) | f(11) |
| --- | --- | --- | --- | --- | --- | --- |
| `BC-29` *E*<sub>2</sub>² | 0.4932 | 0.4234 | 18 | 17 | 0.2951 | 0.2815 |
| `BC-31` *E*<sub>2</sub>⁴ | 0.4978 | 0.5008 | 11 | 13 | 0.2518 | 0.2475 |
| `BC-32` *P*<sub>2</sub> | 0.4984 | 0.5032 | 12 | 14 | 0.2500 | 0.2468 |
| `BC-43` | 0.5070 | 0.4992 | 13 | 14 | 0.2435 | 0.2573 |
| `BC-36` | 0.5027 | 0.5015 | 13 | 12 | 0.2466 | 0.2519 |
| `BC-35` | 0.4964 | 0.5050 | 13 | 13 | 0.2511 | 0.2439 |
| `BC-44` Cahen | 0.4998 | 0.4974 | 12 | 13 | 0.2515 | 0.2511 |
| `BC-42` ψ | 0.4985 | 0.5042 | 13 | 15 | 0.2493 | 0.2464 |
| `BC-37` (reference) | 0.5087 | 0.5007 | 13 | 14 | 0.2410 | 0.2583 |

The row `BC-29` is a proved member of *K*<sub>2</sub>. At 4096 digits its longest runs were 13 and 13, indistinguishable from the others, and its transition rate was 0.4554, falling to 0.4234 at 16384. Only the transition rate and f(00) show the proved bias at these lengths, consistent with the exact decay (log log *N*)/(log *N*)<sup>3/4</sup> of its discrepancy gap. **Consequence for Wave II:** a few thousand digits cannot detect runs, and run-based statistics will not reveal a *K*<sub>*b*</sub> member at this scale. Nothing in the table distinguishes the eight open constants from each other.

## 6. Tracks F and G creative companion — Speculative

None of the following is proved, and none changes a benchmark.

1. **Avoid rather than overcome parity.** GGPY show that a prescribed exact value is reachable at two sites when the design makes *either* admissible pair work. The analogue for digit problems is to seek statements where the target is symmetrized over two orbits, not pointwise. No such symmetrized digit statement for *e*, π, ζ(3), √2 or φ was found.
2. **Roth-sharp restricted approximation for *e* is already at its limit.** Phase 35 gives ‖*b*<sup>*n*</sup>*e*‖ > 1/(3*b*<sup>*n*</sup>) for *b* with prime divisors in {2, 3, 5}, which is Roth-sharp for that class. Even ‖*b*<sup>*n*</sup>*e*‖ ≥ *b*<sup>−ε*n*</sup> would give only about log *N* transitions (see §5). A positive-density input has to come from carry or return statistics, not Diophantine exponents.
3. **Where a new technique could matter.** The Euler denominators *D*<sub>*k*</sub> are coprime to 30. A restricted-approximation theorem *in the same style* needs a family of convergents whose denominators share the prime divisors of *b*. For *e* in radix 2, 3 or 5 that is exactly what the coprimality excludes, so a different classical object (Hermite–Padé approximants to *e*<sup>*x*</sup> at a rational *x* whose denominator contains the radix) would be the place to look. This is an unexecuted direction.

## 7. Wave II reprioritization

- **Drop** the Menon transfer for Track C (Lemmas 1–3). Reopen only if a nonlinear-parametrization version of Theorem 1.4 appears.
- **Track C:** the coincidence event is an equality of arrivals, ω(*s*<sub>2</sub>) − ω(*s*<sub>1</sub>) = *s*<sub>2</sub> − *s*<sub>1</sub>, which is the parity-avoiding type treated by GGPY. A useful Wave II question is the quantitative size of the Basic Theorem count in `arXiv:math/0609615` and whether a sieve-weighted *proportion* statement exists inside atoms. This is unchecked.
- **Cheapest honest progress:** none of the nine named constants shows a tractable external lever. The internal routes (`BC-50` plateau residues, `BC-29` gap mass) remain the best-defined targets.
- **Process:** do not use finite run statistics below about 10⁵ digits to prioritize constants (§5.2).

## 8. Scope

Evidence labels: Lemmas 1–3, Propositions C1–C2 and the §2.6 observation are **Paper proof** (one flagged dependence on a power-saving form of Mauduit–Rivat). The GGPY design is **Paper proof** modulo the Basic Theorem (**External input**, companion paper not read). The replay results and the bounded design search are **Finite certificate**. The digit table is a finite measurement. Section 6 is **Speculative**; the matching question in §3.3 is **Open**. No registry, benchmark, README or site file was edited. Cross-model review is not independent human peer review.
