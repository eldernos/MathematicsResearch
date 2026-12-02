# Phase 40 · Wave II · Cross-track synthesis, primary-source literature and priority audit, manuscript readiness, benchmark audit and draft registry/barrier entries

Agent `W2-Synthesis-Sonnet` (Claude Sonnet 5.5). Base commit `2fe1bd4f1cfafc179f3aa25839b99ef147f68d3a` (all eleven Phase 40 Wave I notes and the Stage 0 repairs). This note changes no file under `docs/registry/`, `docs/atlas/`, `docs/benchmarks/`, `papers/`, `README.md` or `site/`; in particular it does not touch `docs/registry/GF.toml` or `docs/atlas/barriers.toml`. The Coordinator integrates the drafts of §6 and §7 after Wave III and the cross-provider reviews.

**Review status.** Everything below is one model reading the output of other models, plus four web-capable sub-agents that I briefed to read primary sources. **Cross-provider AI review is not independent human peer review.** No statement in this note and no draft entry in §6–§7 has been checked by a human mathematician.

**Evidence labels** (as in [docs/research-objectives.md](../../docs/research-objectives.md)): `Kernel-verified`, `Lean-supported paper proof`, `Paper proof`, `Finite certificate`, `Conditional`, `External input`, `Open`. Phase 40 Wave I produced **no new Lean theorem**. Every new infinite-range claim is a `Paper proof`, sometimes with a named `External input`; a `Finite certificate` establishes only the finite statement it names; finite digit statistics are never evidence for an asymptotic claim.

## 0. What this note did, and did not, do

* **Read:** both Stage 0 audits and all eleven Wave I notes (headers, theorem statements, evidence classifications, and the proofs that bear on the integration questions below). The long sieve and prime-gap proofs were read for structure, hypotheses and stated inputs, not line by line.
* **Re-ran the verifiers** on the local Windows host (standard library only; no Hail run, no Lean build, no LaTeX build). Exit status of every script is listed in §5.1; this shows only that the committed scripts run and reproduce their finite claims.
* **Independent exact-rational check** (not in any Wave I note): the binary one-frequencies, two-bit word frequencies and the word `0001` frequency of W1-J-Astra Theorem 4 were recomputed from Jacobi's identity with exact `Fraction` arithmetic to 200,000 bits (§1.4, item 3). This is a finite replay, not a proof.
* **Primary-source literature audit** (§2): four sub-agents with web access read the arXiv or publisher text of the sources listed there. For each source §2 says what was **read in full**, what was read only as **abstract, record or secondary source**, and what could **not be opened**. Nothing in §2 is cited from memory unless it says so.
* **Did not:** verify any Wave I proof line by line, build Lean, run Hail, contact any human, or edit any repository file other than this note. No benchmark status is changed (§4).

## 1. Executive cross-track synthesis

### 1.1 The eleven Wave I tracks, with exact evidence grades and unresolved gaps

Track letters follow the Phase 40 assignment: A, D critical squarefree; B ordinary Lambert; C signed Lambert; E, F joint logarithm rays; G, H, I packets, information and partitions; J Euler and modular; K, L, M cyclotomic and classical. Each row is one note. Grades are the notes' own, restated.

| # | Note (agent) | Tracks | Headline results | Grade | Unresolved gap |
|---|---|---|---|---|---|
| 1 | `w1-critical-squarefree-astra` (W1-A-Astra) | A, D | *D*⁺(*E*\*(2); 2) ≤ 0.998693979; recovery width *W* = 746,060 with upper mean error ≤ 0.005738176; lower frequency of 10^*g*1, 1 ≤ *g* < 20,000, ≥ 0.000003818; carry-mean cluster values in [0.007085288, 0.999946185]; exact residue test | Paper proof + Finite certificate; Mertens External input | sign of κ − 1/2; each multi-one word |
| 2 | `w1-critical-squarefree-sonnet` (W1-A-Sonnet) | A, D | exact one-sided carry dual and stationary LP; dither barrier (κ = 1/2 for every dither law); recovery sandwich; concavity ceiling of the single-input arc family within a factor 1.1060; shield catalogue; omission witnesses | Paper proof + Finite certificate | a unit-scale joint-law input that excludes dither laws |
| 3 | `w1-ordinary-lambert-sol` (W1-B-Sol) | B | *D*⁺ ceilings 0.873994321622952, 0.815649906271320, 0.797087898843704 for *E*(4), *E*(8), *E*(16); upper carry mean of *E*(4) ≤ 0.645869080406; stationary witnesses with anchored excess 0.864503525505, 0.800348484483, 0.776965051054; countable periodic mixtures match every bounded-window law | Paper proof + Finite certificate; thresholds Conditional | milestones 0.85, 0.80, 0.75; *E*(4) simple normality; positive finite-state dimension |
| 4 | `w1-signed-lambert-astra` (W1-C-Astra) | C | total variation of any base-16 digit law of *E*₊(8) from uniform ≥ 0.009026563 (mean cost ≤ 2.026393745 < 33/16): simple nonnormality in every base 2^ℓ, ℓ ≥ 4; exact symmetric cone optimizers; binary descent bounds | Paper proof + Finite certificate; symmetric part Lean-supported; Halász External input | *E*₊(8) in bases 4 and 8; exact signed frequencies |
| 5 | `w1-joint-log-rays-astra` (W1-E,F-Astra) | E, F | per-node band law; four-node frontier; nonuniform cutoffs; weighted rays in commensurable radices with a complete normality test; every nonempty consecutive CR-07 block normal (base 2, *p* = 3), also native ternary blocks; unconditional base-16 weighted-ray counterexample; diagonal obstruction for ln 2 | Paper proof; block theorem Lean-supported + Finite certificate + External input (Dusart); Vandehey External input | normality of ln 2 (equivalent to diagonal cancellation at every fixed harmonic) |
| 6 | `w1-joint-log-rays-sonnet` (W1-E,F-Sonnet) | E, F | multicutoff band formula, exceptional-prime accounting; radix classification (only *b* = 2 line and *b* = 3); zero-depth barrier ρ̂ ≥ 1/2 (equality iff CC-01), ρ̂ ≥ 7/12 otherwise; Pareto frontier with Baker-type barrier; exact 2-adic window theorem; ordered heads *F*_*K*^(*p*) normal for *K* ≥ 58; native ternary heads; growth obstruction for exponential weights | Paper proof + Finite certificate; Zsigmondy, Baker–Wüstholz, Ramanujan, Nagura External input | PAS(*p*) (prime-power Sylvester–Schur with multiples of *p* removed) stays Open in this note; ln 2 |
| 7 | `w1-packets-partitions-astra` (W1-G,I-Astra) | G, I | positive partition with *M*_*N* ≤ 16*N*² (no DGMŠ input); Mersenne-ray barrier *M*_*d* ≥ *d*(*d* + 1)/2 for ray-only partitions; cutoff-weighted ray phases; protected primes for the five-node identity; exact packets and controlled approximate resets | Paper proof; Finite certificate for stated ranges | optimal unrestricted deadline (between (1 − *o*(1)) *N* log₂ *N* and 16*N*²); classical log digit questions |
| 8 | `w1-packets-information-sonnet` (W1-G,H-Sonnet) | G, H | defect calculus; every real is a defect series; cyclotomic reset Theorem 3.1 with explicit Dim_FS bounds; no positional reset for Σ 1/(*n* *b*^*n*); phase-denominator law; Hall deficit polymatroid; up-closed direction obstruction; dim_J(*T*₁, *T*₂) ∈ [1, 5/4] | Paper proof + Finite certificate; PNT External input | whether a classical tail reaches Dim_FS < 1; completeness of (ℝ/*D*_*b*, *d*_*b*); non-tiling triple |
| 9 | `w1-euler-modular-astra` (W1-J-Astra) | J | Euler square digits in every radix simultaneously; two-prime unsigned-gap test (Conditional application); approximate-coefficient barrier (diverging allowances realize any law); *D*(*E*³)(1/2)/*d* binary laws 21/40, 1/2, 7/12 for *d* = 5, 7, 9 and discrepancies 1/4, 1/7, 1/2; θ₃(1/*b*)²/8 orbit laws | Paper proof; two-prime application Conditional | digits of the actual Euler square and of *E*²⁴, θ₃⁴ |
| 10 | `w1-euler-modular-sonnet` (W1-J-Sonnet) | J | exact anatomy of *c*\* = 0.1148…: level factor 2^(3/4) × β-sieve factor; successor-blindness; exact window identity; Serre-list support tables; isolation constants 32, 16, 8 (tiers T1–T3; T3 needs Bombieri–Vinogradov in progressions and the Bombieri–Davenport sieve); dichotomy from *k* ≥ 139, 185, 208 (T1), 70, 93, 104 (T2), 35, 47, 52 (T3); weight-one prime subseries in [1/16, 15/16]; publication dossier | Paper proof + Finite certificate; many External inputs; level gains Conditional | simple normality of *E*₂²; all digit laws of *E*^*r*, *r* ≥ 4, on the full value |
| 11 | `w1-cyclotomic-classical-sol` (W1-K,L,M-Sol) | K, L, M | K1 sparse law with arbitrarily many off-radix primes; K2 threshold *K*_\*(*b*, *p*) = *B*(*B* − 1) + 1 (odd *p*), *B*² + (*B* − 1)/2 (*p* = 2), and a computable equal-dimension construction; K3 degrees 65, 96, 129 and *D*⁺(α(2,3)α(2,5)) ≤ 4/11 + 285/10³²; L1–L4 cap-two raw bound, reciprocal obstruction, weighted cube, all-order fixed-shift signed correlations; M1–M5 π² fibre, ten heads, Gaussian log identities, γ, Padé/Cahen | Lean-supported (K1, K3) and Paper proof; Li, Tao–Teräväinen, Adegoke, Broadhurst, Sondow, Brent–Johansson, Davison–Shallit External input | full-value transfer for every classical constant; integer-prefix density for the mixed product |

### 1.2 The four dual-track pairs: complementarity, agreement, tension

**A (critical squarefree): Astra vs Sonnet.** Complementary, not competing. Astra improves *constants* by new physical inputs (exact transport of vectors of mark counts, high-moment trimming, a 521-bit mixed word); Sonnet proves what *no* constant-improvement of a given kind can do: every moment-, marginal- or cylinder-type constraint is satisfied by a dither-convolution law with κ = 1/2, and the recovery width is lower-bounded by a zero-run probability. These are consistent. Sonnet's "weakest sufficient" slope for *D*⁺ ≤ 1 − 10⁻⁴ is θ ≥ 0.000006159 for a single mixed-word input at one window; Astra's result *D*⁺ ≤ 0.998693979 (gap 1.306 × 10⁻³, against 1.918 × 10⁻⁵ in GF-222) is a stronger certified input and is therefore not in tension with Sonnet's ceiling for the *old* input. Astra's "exact characterization of the carry-mean endpoints by a mean normalized residue" and Sonnet's reflection identity κ − 1/2 = (2/π) Σ over odd *k* of E sin(2π*k*{*T*})/*k* are two formulations of the same missing sign; I read them as equivalent but neither note says so (my inference, unverified).

**E, F (joint logarithm rays): Astra vs Sonnet.** Complementary and partially overlapping. Sonnet supplies the *classification layer* (radix classification via Zsigmondy, zero-depth barrier ρ̂ ≥ 1/2 with equality exactly at CC-01, the Pareto picture); Astra supplies *reach* (nonuniform cutoffs with exact local limsups, a complete weighted-ray normality test, the base-16 counterexample, the diagonal equivalence for ln 2). **Tension on the CR-07 blocks, resolved in substance but not verified (§1.4, item 2):** Sonnet reduces "every consecutive block with multiples of *p* removed has a unique-minimum witness" to the open prime-power Sylvester–Schur conjecture PAS(*p*) and says its proof "does not pass to the set *M*". Astra claims the witness statement outright for *every* odd *p* and every *K* ≥ 0, *L* ≥ 1, by a product-size argument in the far regime (*K* ≥ 64*L*), Dusart's bound for *K* ≥ 400000, the largest power of two when *L* > *K*, and finite checks (4,785 and 103,703 residual cases). Astra's result, if correct, gives the *target* of Sonnet's reduction; it does not give PAS(*p*) in Sonnet's stronger form (a witness with *q*^(*v*_*q*(*m*)) ≥ *L*). The two notes agree on the data: Sonnet found a witness in every block scanned. The Wave III reviewer should check Astra's chain (*P* divides *P*₀ · lcm(1, …, *L*), the bound lcm ≤ 4^*L*, and the inequality 64^*h* ≥ 8^*L*).

**G, H, I (packets, information, partitions): Astra vs Sonnet.** Independent subproblems under one banner: Astra settles the partition deadline (quadratic, with a matching quadratic barrier for ray-only partitions) and treats cutoff-weighted phases; Sonnet builds the packet and Hall machinery (defect calculus, resets, joint information). The two meet at "approximate resets of the classical log tail": both conclude that an exact positional reset cannot control chronological phase. Astra's §6 (controlled approximate resets) and Sonnet's Theorem 4.1–4.3 are consistent: unbounded phase denominators are the obstruction.

**J (Euler and modular): Astra vs Sonnet.** Clearly complementary: Astra works on the *digit side* (all radices at once, exact laws for rationally scaled complete modular values, a perturbation barrier); Sonnet on the *sieve side* (the exact obstruction for *E*₂², Serre-list support, thresholds). One shared input needs attention: the Matomäki–Radziwiłł gap-moment bound is cited by both, and Sonnet already notes it is an arXiv preprint (arXiv:2007.04290); the Wave II literature agent could not verify the journal status (§2.8).

### 1.3 Cross-track synergies (what talks to what)

1. **Zero-run / short-arc mechanisms: A and B.** Sonnet's concavity of nonconstant-window counts (A) and the arc budget of B-Sol both reduce to run-count identities on binary words; the exact stationary LP of A applies verbatim to the *E*(4) carry LP of B. A shared Wave III lemma could state them once.
2. **CR-01 unique-minimum witness: E/F, G/H, K.** F's block theorem, H's rank form of CR-01 (Theorem 5.1), and K's sparse law all use the same *q*-adic unique-minimum mechanism; H's reset Theorem 3.1 needs Φ_*d* | *P*_*u*, which F's classification of ln 2 (radix 2 line, radix 3) makes explicit.
3. **Mersenne-ray structure: I and E.** The Mersenne-ray barrier of I (*d* = 2^*k* − 1) is the same cyclotomic phenomenon as CC-01's dyadic cyclotomic alphabet in E40-3 (weights *w*(*k*) from *L*₁, *L*₂, *L*₃, *L*₆).
4. **Approximate data limits: J and H.** J's barrier (diverging allowances realize any law) and H's universality of defect series (every real is a defect series) are two instances of one principle: approximate or defect data without a rate cannot decide a digit law.
5. **Prime-band elimination: K/M and E.** M's Gaussian identities remove arbitrary prime bands; E's band law gives the exact price in rate. The two should be combined in a Pareto table (Wave III).

### 1.4 Integration issues the Coordinator should know about

1. **K3 degrees overlap with ST-31.** W1-K-Sol K3 certifies degrees 65, 96 and 129. ST-31 already covers 3 ≤ *d* ≤ 120 (with ST-33 for degree 128 and sixteen cyclic-descent families). Only **degree 129** is new. BF-02's frontier text should be updated accordingly (§4.3).
2. **CR-07 blocks: Astra vs Sonnet** (above). Do not register Astra's block theorem as established until a reviewer has checked it; register it with `status = "paper"` and a scope sentence, as drafted in GF-236.
3. **Independent replay of W1-J-Astra Theorem 4 (my own computation).** Using Jacobi's identity *E*³ = Σ (−1)^*j* (2*j* + 1) *q*^(*j*(*j*+1)/2), the exact value *D*(*E*³)(1/2) = Σ (−1)^*j* (2*j* + 1) *t*_*j* 2^(−*t*_*j*) is **negative** (≈ −0.198266), and the note's frequencies refer to the fractional part of (that value)/*d*. With that convention and 200,000 exact bits I obtained one-frequencies 0.5235 (*d* = 5; claimed 21/40 = 0.525), 0.5010 (*d* = 7; claimed 1/2) and 0.5778 (*d* = 9; claimed 7/12 = 0.5833), two-bit frequencies (0.217, 0.282, 0.282, 0.219) for *d* = 7 (claimed (3, 4, 4, 3)/14 = (0.214, 0.286, 0.286, 0.214)) and a `0001` frequency of 0.0053 (claimed 0 in the limit). At 6,000 bits the agreement was within about 0.02. The convergence is slow (error *O*(log *N*/√*N*) by the note's own estimate) so this is consistent, not a proof. The note should state the sign convention (fractional part of a negative number) explicitly; I added that to the scope of GF-238.
4. **Adegoke identity in M1 has wrong coefficients.** The note's displayed identity π² = (72/25) Re Li₂(*i*/2) − (72/25) Re Li₂((−1 + *i*)/2) − (24/25) Re Li₂((1 + *i*)/4) evaluates to π²/10: with plain series summation I get 0.98696 for the right-hand side against π² = 9.8696. The published identity (arXiv:1603.05810, equation (5.15), read by a sub-agent) has coefficients 144/5, 144/5, 48/5, and with these I get 9.869604401089354 against π² = 9.869604401089358. The elimination of two prime bands in M1 uses a relation *C* = (9/100)*A* and the multipliers 100, 9, 91, 89 that depend on the normalization of the third row; they must be re-derived with the corrected constants before GF-243 is relied on. Whether the structure survives rescaling is plausible but unchecked. **This is the one concrete error found in Wave I by this audit.**
5. **Broadhurst (48)–(49) are not "672ζ(3), period 24".** The cited equations give (7/8)ζ(3) = 6 *S*_{3,1} + 4 *S*_{3,3} and β(3) = π³/32 = …, each a combination of period-8 series; 672ζ(3) = 768 · (7/8)ζ(3) is a consequence, and the "base 2¹², length 24" phrasing appears in Adegoke §5.2, not in Broadhurst. The M1 test for the order-three row should cite the derived form (§2.7).
6. **Li's theorem and the cap-two measures.** The sub-agent read Theorem 1.5 of Li (arXiv:1811.06484): Fourier decay of stationary measures of Zariski-dense random walks on split semisimple groups, with an exponential-moment hypothesis and a quantitative non-stationarity hypothesis |φ′| ≥ ξ^(−ε₀). The repository's GF-126 and GF-179 (and therefore L1 and GF-226) use Li for the cap-two oscillatory estimate. Whether the cap-two measure is a stationary measure of such a walk is not shown by the quoted theorem. This is a *pre-Phase-40* input; I flag it so the reviewer rechecks the hypotheses (§2.9).
7. **Vandehey's Corollary 1.2 and the weighted-ray proof.** The corollary requires a modulus *m* in the set of integers whose prime factors lie in a fixed finite set *P*, base coprime to *m*, and gcd(*a*, *m*) = 1; the conclusion is a power saving *m*^(−δ) for *N* ≥ *m*^ε. W1-E-Astra uses it for moduli supported on *p* and fixed coefficient primes, which fits; the statement "after multiplying by any fixed nonzero harmonic" needs the fraction reduced (so that gcd(*a*, *m*) = 1) and the shorter modulus checked against *N* ≥ *m*^ε.
8. **Brent–Johansson consistency (no error).** The note's choice *K* = 8*n* is not the paper's parameter (the paper takes *N* ≥ 4*n* terms, and states |γ̃ − γ| < 24 e^(−8*n*) given 2*n*^(2*N*) *H*_*N*/(*N*!)² < ε₀). The larger truncation satisfies the hypothesis for large *n*, so M4's use is consistent. The e^(−4*n*) figure is the error of the Bessel product only.
9. **DGMŠ conventions.** Theorem 1.6 of DeVos–Goddyn–Mohar–Šámal holds for any abelian group, not only finite ones, and the empty subset is allowed. W1-I-Astra's Theorem 1 does not use it (§2.1).
10. **Evidence-label hygiene.** Every Wave I note carries the sentence "Cross-model review is not independent human peer review". This note and the drafts of §6–§7 use the wording "Cross-provider AI review is not independent human peer review" as instructed.

### 1.5 Suggested Wave III combinations

1. **Review of Astra's block theorem** (items 1.2 and 1.4.2) together with a Lean statement of the far-regime product argument. This would upgrade GF-236 to `lean+paper` and let BF-23's text say that every consecutive CR-07 block is normal (a statement about finite rays, still not ln 2).
2. **Critical squarefree, joint law.** Combine Astra's transported mark moments with Sonnet's dither barrier to ask exactly which *non-dither* feature (a lower bound on one interior cylinder at unit scale) the arithmetic can supply. This is the single decisive question for κ versus 1/2.
3. **Signed Lambert bases 4 and 8.** Apply the sign-dependent price method of C-Astra to widths 2 and 3 with exact symmetric cones; the margin at base 16 (0.009) is small, so a numerical feasibility check is cheap and decisive for the last two power-of-two bases of *E*₊(8).
4. **Exact replay of M1 with corrected Adegoke constants** (§1.4.4); if the elimination survives, register M1; if not, withdraw only the two-band claim.
5. **A Pareto table combining E, K/M and I** (rate, scaled depth, height, bands removed) for ln 2, as in §1.3.5.

## 2. Primary-source literature and priority audit (§12)

### 2.0 Method, legend and what was actually read

Four sub-agents with web access fetched sources; I read their reports, spot-checked several claims by direct computation (marked "computed here"), and did not open the sources myself. **Cross-provider AI review is not independent human peer review**, and a sub-agent's reading of a scanned page is itself a model reading. For each source the access level is one of:

* **Full text**: the whole paper (or the cited parts) was read from a primary copy (arXiv, journal or scan).
* **Partial**: some pages read, others not.
* **Abstract/secondary**: only the abstract, a bibliographic record or a citing paper's account.
* **Not opened**: located but not read, or blocked (HTTP 403, redirect, paywall). No agent attempted to bypass a block.

Where a statement of a Wave I note differs from the printed source, the difference is called a *discrepancy*. "Matches" means: matches as stated in the Wave I note, to the precision I was able to read.

### 2.1 DeVos–Goddyn–Mohar–Šámal and the dependence of GF-221

* **Source.** M. DeVos, L. Goddyn, B. Mohar, R. Šámal, "A quadratic lower bound for subset sums", arXiv:math/0612045, v2 (8 Aug 2007, 12 pp.). **Full text.** Abstract page gives a related DOI 10.4064/aa129-2-4, consistent with Acta Arith. 129 (2007), no. 2; the publisher page returned HTTP 502, so volume and pages are **not confirmed**.
* **Printed statements.** Σ(*A*) is the set of sums of subsets of *A* including the empty subset. **Theorem 1.5:** for *A* ⊆ *G*, *H* = stab(Σ(*A*)): |Σ(*A*)| ≥ |*H*| + (1/64) |*A* ∖ *H*|². **Theorem 1.6:** for a sequence **a** in *G* and *H* = stab(Σ(**a**)): |Σ(**a**)| ≥ |*H*| + (1/64) |*H*| Σ_{*j*∈ℕ} (ρ_*j*^*H*(**a**))², where ρ_*j*^*H* is the number of nontrivial *H*-cosets containing at least *j* terms of **a**. The paper says the two theorems are "easily seen to be equivalent" (1.6 is proved from Kneser's theorem and the case *H* = {0}; 1.5 follows from 1.6 by Cauchy–Schwarz) and that the constant 1/64 can be improved to almost 1/48.
* **Matches.** Numbering 1.5 and 1.6 and the constant 1/64. **Discrepancy (minor).** The paper requires *G* abelian and *A* finite, not *G* finite; the extremal example is {−*n*, …, *n*} in ℤ.
* **Consequence for Phase 40.** W1-I-Astra Theorem 1 gives a single positive dyadic partition with *M*_*N* ≤ 4(2^⌈log₂ *N*⌉)² ≤ 16*N*², using only unit subset sums in ℤ/*p* (with an elementary proof that a proper nonempty set of subset sums grows by at least one). It **removes** the dependence of GF-221 on DGMŠ Theorem 1.6. The older GF-221 text should keep the citation as historical, and the new entry GF-232 records `supersedes = ["GF-221"]`.

### 2.2 Prime-existence inputs of Track F and I

| Source | Access | Matches? | Note |
|---|---|---|---|
| P. Erdős, "A theorem of Sylvester and Schur", J. London Math. Soc. 9 (1934) (offprint on Erdős's site, OCR layer) | Full text (OCR); page range 282–288 **not visible** in the offprint | Matches | Erdős's restatement: if *n* ≥ 2*k*, then C(*n*, *k*) has a prime divisor greater than *k*. The original form "in *n*, *n* + 1, …, *n* + *k* − 1 with *n* > *k* there is a number with a prime divisor greater than *k*" is equivalent (set *m* = *n* + *k* − 1). The relation symbol in "*n* ≥ 2*k*" is garbled in the OCR; the sub-agent confirmed ≥ rather than > by reasoning (Bertrand gives a prime in (*k*, 2*k*] dividing C(2*k*, *k*)). Sylvester 1892 (Messenger of Math. 21) and Schur 1929 (Sitzungsber. Preuss. Akad. Wiss.) are cited by Erdős. |
| J. Nagura, "On the interval containing at least one prime number", Proc. Japan Acad. 28 (1952), no. 4, 177 | Full text (J-STAGE scan, 5 pp., OCR) | Matches | Prime between *x* and 6*x*/5 for *x* ≥ 25: proved by Chebyshev-type estimates for *x* > 2103 (*n* = 5) and by direct check for 25 ≤ *x* < 2103. The OCR leaves the ≥/> ambiguous, but the direct-check range settles *x* = 25. |
| S. Ramanujan, "A proof of Bertrand's postulate", J. Indian Math. Soc. 11 (1919), 181–182 | Full text (Ramanujan Papers transcription; Sondow, arXiv:0907.5232 quotes it) | Matches | π(*x*) − π(*x*/2) ≥ 1, 2, 3, 4, 5, … for *x* ≥ 2, 11, 17, 29, 41, …. The case "≥ 2 for *x* ≥ 11" used in F40-3(b) is printed. |
| P. Dusart, "Estimates of some functions over primes without R.H.", arXiv:1002.0442 (v1, 2 Feb 2010; PDF dated 2007) | Full text (arXiv PDF) | Matches **for the arXiv version** | Proposition 6.8: for all *x* ≥ 396 738 there is a prime *p* with *x* < *p* ≤ *x*(1 + 1/(25 ln² *x*)). The published version, Ramanujan J. 45 (2018), 227–251, "Explicit estimates of some functions over primes", **could not be opened** (paywall), so whether Proposition 6.8 appears there, and under what number, is **unverified**. Cite the arXiv preprint, as W1-E-Astra does. Axler (arXiv:1703.08032) cites the same statement as [11, Prop. 6.8]. |

### 2.3 Serre 1985, Martin 1996 and the support of *E*^*r*

* **J.-P. Serre, "Sur la lacunarité des puissances de η", Glasgow Math. J. 27 (1985), 203–221.** **Full text read** (Cambridge PDF; scanned pages read through OCR): introduction, §1 and §3.1–3.3. **Matches, with a precision.** Serre defines η^*r* lacunary if {*n* : *p*_*r*(*n*) ≠ 0} has density zero, writes Π(1 − *q*^*m*)^*r* = Σ *p*_*r*(*n*) *q*^*n*, and states that η^*r* is lacunary for *r* = 1, 3 ("comme le montrent les identités d'Euler et Jacobi") and that no other odd *r* is known. **Théorème 1:** for *r* **even** and positive, η^*r* is lacunary if and only if *r* ∈ {2, 4, 6, 8, 10, 14, 26}. (The paper is about even *r* in Théorème 1; the odd cases 1 and 3 are classical.) **Théorème 2:** (i) *M*₂(*x*) ~ *c*₂ *x*/(log *x*)^(3/4) with *c*₂ = 2.4185…; (ii) for *r* = 4, 6, 8, 10, 14, *M*_*r*(*x*) ~ *c*_*r* *x*/(log *x*)^(1/2); (iii) for *r* = 26 the same order is attained between two constants; (iv) for even *r* outside the list there is *c*_*r* > 0 with *M*_*r*(*x*) ≥ *c*_*r* *x*. Since *p*₂₄(*n* − 1) = τ(*n*), (iv) gives positive lower density for Δ (this is what W1-J-Astra uses; Serre does not state it separately for Δ). The proof uses Serre's Chebotarev paper (his reference [19], Th. 17) and Deligne's ℓ-adic representations.
* **O. Martin, "Multiplicative η-quotients", Trans. AMS 348 (1996), 4825–4856.** **Not opened** (AMS PDF returned 403; a mirror was empty). From citing papers: Martin's Theorem 1 lists the η-quotients that are Hecke eigenforms; a secondary source speaks of 74 η-quotients (not seen in the paper); a different secondary source (Zhu, arXiv:2408.00246) describes the list as the integral-weight holomorphic η-quotients with a Dirichlet-character multiplier and multiplicative coefficients, and notes a misprint on p. 4853. I could **not** confirm that η(12τ)², η(6τ)⁴, η(4τ)⁶, η(3τ)⁸ occur in Table I. They *are* CM newforms: LMFDB labels 144.1.g.a (CM by ℚ(√−3) and ℚ(*i*), also real multiplication by ℚ(√3)), 36.2.a.a (CM −3), 16.3.c.a (CM −4), 9.4.a.a (CM −3) (primary data on the forms, not Martin's text). The Wave I phrase "14 (or similar)" for a count is not supported by anything I found.
* **Gate.** The Euler dossier should cite Martin only for what a reader of Table I can confirm; I could not.

### 2.4 Sieve and level-of-distribution inputs of J

| Source | Access | Matches? | Note |
|---|---|---|---|
| M. R. Murty, K. L. Petersen, "A Bombieri–Vinogradov theorem for all number fields", Trans. AMS 365 (2013), 4987–5032 | **Partial**: author preprint (30 Jan 2012) read for abstract, introduction and Theorem 0.2; published version returned 403; DOI 10.1090/S0002-9947-2012-05805-3 confirmed by search and citing references | Matches **with a scope condition** | Theorem 0.2: *K*/*M* Galois with group *G*, *C* a conjugacy class, *H* the largest abelian subgroup meeting *C*, *E* its fixed field, η = max{[*E*:ℚ] − 2, 2}; then for *Q* = *x*^(1/η − ε) the Bombieri–Vinogradov sum over moduli *q* **with *K* ∩ ℚ(ζ_*q*) = ℚ** is ≪ *x*/(log *x*)^*A*. So the level is 1/2 − ε only when η = 2, i.e. [*E*:ℚ] ≤ 4, and only for moduli with that linear-disjointness condition. For a ring class extension of an imaginary quadratic field *M*, *E* = *M* and η = 2, so J-Sonnet's use at the level *X*^(1/2) looks consistent; the restriction on moduli is not mentioned in the note. (A search hit labelled arXiv:1201.6007 is a different paper; do not use that identifier.) |
| K. Matomäki, M. Radziwiłł, "Multiplicative functions in short intervals II", arXiv:2007.04290 (v1, 8 Jul 2020, 89 pp.) | Full text | Matches **with corrections** | Not the Annals 2016 paper (Part I). Corollary 1.2 hypotheses: a multiplicative subset 𝒩 with Σ_{*w*<*p*≤*z*, *p*∈𝒩} 1/*p* > α Σ_{*w*<*p*≤*z*} 1/*p* − *O*(1/log *w*) for all 2 ≤ *w* ≤ *z* ≤ *X*^α. (ii): for γ ∈ [1, 3/2), Σ_{*n*_*i*≤*X*} (*n*_(*i*+1) − *n*_*i*)^γ **≍** *X* δ(𝒩; *X*)^(1−γ), a **two-sided** bound with δ(𝒩; *X*) = Π_{*p*≤*X*, *p*∉𝒩}(1 − 1/*p*) and implied constants depending on α and γ. The arXiv page lists **no journal reference** and I found no published version: still a preprint. J-Astra uses this for the support of *E*²⁴ and θ₃⁴ gaps; the note's use of an upper bound is fine. |
| H. Iwaniec, "Rosser's sieve", Acta Arith. 36 (1980), 171–202 | **Partial** (scan; pages 171–173 and 176 viewed as images; proofs not read) | Constants match as printed for κ = 3/4 | Theorem 1 gives upper and lower sieve bounds with the functions *F*, *f* of the system (1.8)–(1.9) and an error term *Q*(*s*)(log *y*)^(−1/3); for κ = 3/4 the table on p. 176 prints β = 1.3981 and *A* = 2.2020, so *F*(*s*) = 2.2020 *s*^(−3/4) for *s* ≤ β + 1 = 2.3981. The "level" *y* = *X*^(1/2) does not fix *s*: *s* = log *y*/log *z* depends on the sifting limit *z*. The Wave I sieve factor in [1.294, 1.295] was **not re-derived** by me and cannot be matched to a printed constant without the note's definition of the sieve problem. |
| E. Bombieri, H. Davenport, "Small differences between prime numbers", Proc. Roy. Soc. London A 293 (1966), 1–18 | **Not opened** (403 / client challenge). Secondary: J. Wu, Acta Arith. 114 (2004), introduction (arXiv:0705.1652); Goldston–Pintz–Yıldırım, arXiv:math/0512436 | Constant 4 matches secondary accounts; mechanism **unconfirmed** | Wu lists the upper bounds for the twin-prime count in units of the Hardy–Littlewood density as 8 (Selberg 1949), 6 (Pan 1964), 4 (Bombieri–Davenport 1966), 3.9171 (Chen), 3.3996 (Wu), and says Bombieri–Davenport used the linear sieve and the Bombieri–Vinogradov mean value theorem. Goldston describes the original proof as circle-method based. The statement that it uses "Selberg's sieve plus Bombieri–Vinogradov" is not confirmed. The page range 1–18 is as in Wu. |
| E. Bombieri, Bombieri–Vinogradov theorem | Not separately checked | — | Textbook theorem; no discrepancy expected. |

### 2.5 Euler products, theta values and the "Borwein–Corless" citation

* **Bailey–Borwein–Crandall–Pomerance (BBCP), "On the binary expansions of algebraic numbers", J. Théor. Nombres Bordeaux 16 (2004), 487–518.** **Full text** (Numdam PDF and Bailey's preprint). Theorem 1.3: for a real algebraic *y* of degree *D* > 1, the number of 1-bits among the first *N* binary digits is ≥ *C* *N*^(1/*D*). **Theorem 9.4** (per the extracted text): almost all bits of *z*² are zero; the count of ones is asymptotically *C*₀ *N*/√(log *N*) with *C*₀ ≈ 0.7996, for *z* = Σ_{*n*≥0} 2^(−*n*²); the paper states that the same density holds for *z*′² with *z*′ = Σ_{*n*∈ℤ} 2^(−*n*²) = 2*z* − 1 = θ₃(1/2). The proof uses the sums-of-two-squares function *r*₂(*n*) and Landau's theorem. **Caveat:** the square-root glyph is lost in the text layer; the exponent form "√(log *N*)" is a reconstruction supported by the Landau constant, not a seen character; check the printed page. **The remark on higher powers:** "higher powers such as *z*³, *z*⁴ are likely 2-normal", with *r*₃(*n*) > 0 for a limiting fraction 5/6 of all *n* mentioned as evidence: a heuristic, no proof. BBCP treat neither Euler products nor derivatives. So BC-34's citation to BBCP Theorem 9.4 is supported, with the glyph caveat.
* **Bailey–Crandall, Experiment. Math. 10 (2001) 175–190 and 11 (2002) 527–546.** **Full text** (preprints). The 2002 paper proves normality for Stoneham/Korobov-type classes and gives the conditional statement that *E* = Σ 1/(2^*n* − 1) is 2-normal if and only if their Conjecture 5.3 holds (Theorem 5.4). Neither paper treats Euler products, η-quotients or θ₃.
* **"Borwein–Corless."** The only candidate is J. M. Borwein and R. M. Corless, "Emerging tools for experimental mathematics", Amer. Math. Monthly 106 (1999), 889–909. **Abstract/secondary only** (the CECM and MAA pages failed or returned 403): the abstracts speak of inverse symbolic computation, integer-relation algorithms and visualisation of Riemann surfaces, with no digit-distribution or normality content. The Bailey–Borwein survey cites it with a typo in the initials. **I found no support for "Borwein–Corless" as prior art on digits of Π(1 − 2^(−*n*))^*r*; the citation is unverified and should not be used.** I could not rule out an unread passage in the Monthly article.
* **Other digit-distribution work found.** Campbell, arXiv:2605.24160 (22 May 2026; full text read): the word 11 occurs infinitely often in the binary expansion of *E* = Σ 1/(2^*n* − 1), answering a question of Crandall; it states it was developed with GPT-5.5 Pro and is "submitted for publication": unrefereed, AI-assisted; nothing on Euler products. MathWorld mentions an authorless 2026 note on disjunctivity of the Erdős–Borwein constant (unverified, not opened). P. Borwein (J. Number Theory 37 (1991), Math. Proc. Camb. Phil. Soc. 112 (1992)) proves irrationality of Σ 1/(*q*^*n* + *r*) (abstract/record only). Nesterenko, Sb. Math. 187 (1996), and Bhowmik–Pathak (arXiv:2408.00271, read through ar5iv) give transcendence at algebraic *q* via algebraic independence of three of *q*, *E*₂, *E*₄, *E*₆; it follows that Δ and hence Π(1 − *q*^*n*) is transcendental at algebraic *q* (my deduction, not a published statement). Duverney–Nishioka–Nishioka–Shiokawa (1997/1998) for θ transcendence were located, not opened. No result on digit frequencies, normality or disjunctivity of Π(1 − *b*^(−*n*))^*r*, derivatives or θ₃(1/*b*)^*k* was found; two general searches returned nothing, which is a negative search result, not a proof of absence.

### 2.6 Halász

* **Halász, Acta Math. Acad. Sci. Hungar. 19 (1968), 365–403.** **Not opened** (the retrieved Springer link was a different Halász paper; the encyclopedia page returned 502). I rely on Granville–Soundararajan (arXiv:math/9911246; full text of the introduction): Halász's theorem says that for a complex multiplicative *f* with |*f*| ≤ 1, the mean value of *f* tends to 0 if Σ_*p* (1 − Re *f*(*p*) *p*^(−*it*))/*p* diverges for every real *t* (the example *f*(*n*) = *n*^(*iα*) shows the condition cannot be weakened to *t* = 0). The quantitative version is (1/*x*)|Σ_{*n*≤*x*} *f*(*n*)| ≪ exp(−*M*(*x*, ½ log *x*)/16), with *M*(*x*, *T*) = min_{|*y*|≤2*T*} Σ_{*p*≤*x*} (1 − Re *f*(*p*) *p*^(−*iy*))/*p*; Granville–Soundararajan say Halász's printed statement is "a little inaccurate" (an extra factor *M* is needed) and give a corrected form (their Theorem 1 and Corollary 1). The twist by *z*^(*v*₂(τ(*n*))) used in the phase-law proofs of Track C is **repository-specific**: it does not appear in any source read, so each use must verify the divergence condition at every real *t* including *t* = 0, and should cite a corrected quantitative form (Granville–Soundararajan Theorem 1, or Granville–Harper–Soundararajan, arXiv:1706.03749) when a rate is needed.

### 2.7 Classical-constant inputs of M

| Source | Access | Matches? | Detail |
|---|---|---|---|
| J. Sondow, "Criteria for irrationality of Euler's constant", Proc. AMS 131 (2003), 3335–3344, arXiv:math/0209070 v2 | Full text (arXiv) | Matches | Theorem 1, eq. (7): *I*_*n* = C(2*n*, *n*) γ + *L*_*n* − *A*_*n*, with *d*_(2*n*) *L*_*n* = log *S*_*n*, *A*_*n* = Σ_*i* C(*n*, *i*)² *H*_(*n*+*i*) and *d*_(2*n*) = lcm(1, …, 2*n*); Theorem 5 and Corollary 7 are the criteria; the asymptotic Theorem 9 was garbled and not read exactly. |
| R. P. Brent, F. Johansson, "A bound for the error term in the Brent–McMillan algorithm", Math. Comp. 84 (2015), 2351–2359, arXiv:1312.0039 | Full text (arXiv v1) | Matches (§1.4.8) | Theorem 1: for *N* ≥ 4*n* with 2*n*^(2*N*)*H*_*N*/(*N*!)² < ε₀, |γ̃ − γ| < 24 e^(−8*n*); the e^(−4*n*) figure refers to the Bessel product only. There is no parameter "*K* = 8*n*" in the paper; W1-M's *K* = 8*n* is a (valid) larger truncation. |
| D. J. Broadhurst, "Polylogarithmic ladders, hypergeometric series and the ten millionth digits of ζ(3) and ζ(5)", arXiv:math/9803067 | Full text (arXiv v1); (48), (49) checked numerically to 40 digits | **Does not match as described** | (48): (7/8)ζ(3) = 6 *S*_{3,1}(1, −7, −1, 10, −1, −7, 1, 0) + 4 *S*_{3,3}(1, 1, −1, −2, −1, 1, 1, 0); (49) is β(3) = π³/32, not ζ(3). 672ζ(3) = 768 · (7/8)ζ(3) follows (checked numerically) but is not printed. The "base 2¹², length 24" phrasing is Adegoke's §5.2. |
| A. Adegoke, arXiv:1603.05810 | Full text (arXiv v1); status not checked (assumed preprint) | **Does not match** | (5.15) has coefficients 144/5, 144/5, 48/5; the Wave I coefficients 72/25, 72/25, 24/25 give π²/10 (computed here and by the sub-agent). Adegoke's zero relation (9.1) uses 72, 72, 24 for the same three terms, which is a different identity. |
| J. H. Davison, J. O. Shallit, "Continued fractions for some alternating series", Monatsh. Math. 111 (1991) | **Abstract/secondary** (OCR fragments of the scan; Springer blocked); Sondow arXiv:2009.14644 §4 read in full | Matches (secondary) | Cahen's constant *C* = Σ (−1)^*n*/(*S*_*n* − 1) ≈ 0.6434105 is transcendental, with partial quotients (*S*₀*S*₂ …)² of alternating Sylvester products; computed here by the sub-agent: [0, 1, 1, 1, 4, 9, 196, 16641, 639988804] matches [0, 1, 1, 1, 2², 3², 14², 129², 25298²]. |
| Arratia, Kochman, "A simple direct proof of Billingsley's theorem", arXiv:1401.1553 | Full text | Title differs from "prime-factor limit" | Proves Billingsley's theorem (largest prime factors → Poisson–Dirichlet) from Dickman's asymptotic; arXiv only, no journal reference found. |

### 2.8 Status of the preprints used

Unrefereed or status-unverified inputs in Wave I, to be labelled as such in every manuscript: Matomäki–Radziwiłł arXiv:2007.04290 (preprint); Adegoke arXiv:1603.05810 (preprint); Vandehey arXiv:1606.07911 (§2.9); Kozachinskiy–Shen arXiv:1701.09060 (preprint; FCT 2017 and 2019 presentations); Bergelson–Downarowicz arXiv:2506.12929 (preprint, June 2025); Campbell arXiv:2605.24160 (unrefereed, AI-assisted); Dusart's 396,738 statement (arXiv version only, §2.2).

### 2.9 Fourier decay, logarithmic Elliott and Korobov-type sums

* **J. Li, "Fourier decay, renewal theorem and spectral gaps for random walks on split semisimple Lie groups", Ann. Sci. ENS (4) 55 (2022), no. 6, 1613–1686, arXiv:1811.06484 v2.** **Full text (arXiv).** Theorem 1.5 (SL₂(ℝ)): μ Zariski-dense with a finite exponential moment, ν the Furstenberg stationary measure on *P*(ℝ²); for every γ > 0 there are ε₀, ε₁ > 0 such that for ξ large and *φ* ∈ *C*², *r* ∈ *C*^γ with |φ′| ≥ ξ^(−ε₀) on supp *r* and ‖φ‖_{*C*²} + *c*_γ(*r*) ≤ ξ^(ε₀), |∫ e^(*i*ξφ) *r* dν| ≤ ξ^(−ε₁). Theorem 1.7 extends to flag varieties of split reductive groups. **Discrepancy:** nothing in the statement covers Cantor-type or "cap-two" self-similar measures, and the decay is for real frequency ξ with a quantitatively non-stationary phase, not for all nonzero integers with a generic smooth *g*. The constants depend on μ. **Action:** re-check the hypotheses used by GF-126 / GF-179 (§1.4.6). The published numbering was not checked.
* **T. Tao, J. Teräväinen, "The structure of correlations of multiplicative functions at almost all scales, with applications to the Chowla and Elliott conjectures" (arXiv:1708.02610) / "Odd order cases of the logarithmically averaged Chowla conjecture" (Duke Math. J. 168 (2019), 1977–2027).** **Full text of the arXiv v2 read; the Project Euclid published page was not read.** Corollary 1.6 is the "weak form of the logarithmically averaged Elliott conjecture": for 1-bounded multiplicative functions *g*₀, …, *g*_*k* such that the product does not weakly pretend to be a Dirichlet character, the logarithmic average of *g*₀(*n* + *h*₀) ⋯ *g*_*k*(*n* + *h*_*k*) over [*x*/ω, *x*] tends to 0 (so Σ_{*n*≤*x*} ⋯/*n* = *o*(log *x*)), for arbitrary fixed integer shifts. It gives no rate. **It is not the odd-order Chowla statement** (that is Theorem 1.1(i) / Corollary 1.8, with distinct shifts and odd Σ *c*_*i*). Wave I's L4 uses Corollary 1.6 and says "tends to zero": consistent.
* **R. Vandehey, "Differencing methods for Korobov-type exponential sums", arXiv:1606.07911 (PDF dated 27 Sep 2018).** **Full text.** Preprint; no journal reference found. Corollary 1.2: for a finite set *P* of primes, *m* in the multiplicative semigroup generated by *P*, gcd(*a*, *m*) = 1, *b* ≥ 2 coprime to *m*, and every ε > 0 there are δ, *C* with |Σ_{*n*≤*N*} *e*(*a* *b*^*n*/*m*)| ≤ *C* *m*^(−δ) *N*(1 + log *m*) for *N* ≥ *m*^ε. Theorem 1.4 is also for *P*-smooth *m*. **Discrepancy:** the repository's "modulus coprime to the base, general *N*" is not covered; the shape of the conclusion is a power saving (not a bare little-o). The weighted-ray use is for moduli supported on *p* and fixed coefficient primes, which fits (§1.4.7).

### 2.10 Finite-state dimension, entropy and combinatorial inputs

| Source | Access | Matches? | Detail |
|---|---|---|---|
| Bourke, Hitchcock, Vinodchandran, "Entropy rates and finite-state dimension", Theoret. Comput. Sci. 349 (2005), 392–406 | Full text (author PDF; TCS DOI from a reference list, TCS page not opened) | **Matches with a correction** | **Theorem 5.4 is the strong-dimension statement** Dim_FS(*S*) = H̄(*S*) (upper block-entropy rate); lower finite-state dimension is **Theorem 5.10**: dim_FS(*S*) = *H*(*S*) with liminf. Both use aligned blocks on prefixes of length *k* ℓ. Theorem 6.1: dim_FS = 1 iff normal. |
| A. Kozachinskiy, A. Shen, arXiv:1701.09060 v6 | Full text | Matches (title differs) | Title is "Automatic Kolmogorov complexity, normality, and finite state dimension revisited". Theorem 8: lim_*k* *H*^a_*k*/*k* = inf_*k* *H*^a_*k*/*k* = lim_*k* *H*^na_*k*/*k* = inf_*k* *H*^na_*k*/*k* = finite-state dimension (liminf over the prefix length first, then *k* → ∞); aligned and non-aligned versions agree only in the limit *k* → ∞ (Theorem 9 shows they can differ for fixed *k*); preprint. |
| Doty, Lutz, Nandakumar, "Finite-state dimension and real arithmetic", Inf. Comput. 205 (2007), 1640–1651 | **Not opened** (located via search; arXiv cs/0602032; DBLP) | Per citing papers | Same finite-state dimension and strong dimension for α, *q* + α, *q*α (rational *q* ≠ 0) in every base; cited as Theorem 10 by Kozachinskiy–Shen. |
| Bergelson, Downarowicz, arXiv:2506.12929 | Full text (arXiv v1, 15 Jun 2025) | Exists; statement paraphrased | "On preservation of normality and determinism under arithmetic operations". Proposition 4.9 bounds the lower and upper entropies of *x* + *y* in terms of those of *x*, *y* (for example max{0, *h*(*x*) − *h̄*(*y*), *h*(*y*) − *h̄*(*x*)} ≤ *h*(*x* + *y*) ≤ min{log *r*, *h*(*x*) + *h̄*(*y*), *h̄*(*x*) + *h*(*y*)}); bars were lost in extraction, so this is a paraphrase, not a quotation. Preprint. |
| Cellarosi, Sinai, "Ergodic properties of square-free numbers", J. Eur. Math. Soc. 15 (2013), 1343–1374 | **Abstract/record** (search and EMS page; arXiv:1112.4691) | Per abstract | Shift-invariant measure on squarefree integers; isomorphic to a translation on a compact abelian group; zero entropy, not weakly mixing. |

### 2.11 Audit summary

| Issue | Where it matters | Severity |
|---|---|---|
| Adegoke coefficients 72/25, 72/25, 24/25 give π²/10 (published: 144/5, 144/5, 48/5) | W1-K M1, GF-243 | **Error** until the M1 elimination is re-derived |
| Broadhurst (48)–(49) do not read "672ζ(3), period 24" | W1-K M1 (order-three row) | Citation correction |
| Li's theorem is for stationary measures of Zariski-dense walks; the cap-two use needs its hypotheses re-checked | GF-126, GF-179, GF-226, L1 | Hypothesis check (pre-Phase-40 input) |
| "Borwein–Corless" not supported as prior art | Euler dossier | Do not cite |
| Dusart Prop. 6.8: arXiv version verified; 2018 journal numbering unverified | GF-236 | Cite the preprint |
| Matomäki–Radziwiłł (preprint); Martin 1996, Bombieri–Davenport 1966, Halász 1968, Doty–Lutz–Nandakumar 2007 not opened | Euler dossier, Track C | State "not read by this audit" |
| Murty–Petersen level and modulus condition | J-Sonnet Theorem 6.1/8.1 | Scope sentence |
| Bourke–Hitchcock–Vinodchandran: Thm 5.4 strong, Thm 5.10 lower | citations in GF-233 etc. | Citation correction |
| Halász twist is repository-specific; original statement needs a correction factor | Track C proof | Cite corrected form |
| DGMŠ holds for abelian (not only finite) *G* | GF-221 comparison | Cosmetic |

## 3. Manuscript readiness (§11; baseline [papers/CANDIDATES.md](../../papers/CANDIDATES.md) after Phase 39)

No manuscript file, `papers/CANDIDATES.md` entry or release archive is changed by this note; `manuscripts-v2.0.0` and every published release tag remain untouched. The categories below are **my recommendations to the Coordinator**, in the vocabulary of `papers/CANDIDATES.md` (Category 2 targeted specialist review; Category 3 strong candidate for a future public preprint; Category 4 merits immediate release consideration). They are not human judgments. For each candidate I give the principal theorems that Wave I adds, the closest prior art found in §2, attribution, the kernel-versus-paper split, reproducibility and the independent specialist pools. Names of specialists are authors of cited inputs, not endorsements; no contact has been made.

### 3.1 Candidate A — Signed Lambert (`GF-176`, `GF-188`, `GF-209`, `GF-224`; new `GF-231`)

* **New principal theorem.** Ordinary *E*₊(8) is simply nonnormal in every base 2^ℓ with ℓ ≥ 4 (total variation from uniform in base 16 at least 0.009026563), by sign-dependent periodic prices with telescoping borrow potentials (W1-C-Astra). This lowers the Phase 39 threshold ℓ ≥ 5 by one and leaves only bases 4 and 8 for the ordinary series.
* **Closest prior art.** None found for the signed Lambert series itself. Campbell, arXiv:2605.24160 (22 May 2026, AI-assisted, "Submitted for publication", unrefereed) proves that the word 11 occurs infinitely often in the binary expansion of the *ordinary* Erdős–Borwein constant *E* = Σ 1/(2^*n* − 1); it says nothing about *E*₊ or normality. The phase law of the least bit uses Halász (§2.6).
* **Attribution.** Sign-dependent price method and the base-16 conclusion: W1-C-Astra. Earlier ladder: Phases 36–39 as in `CANDIDATES.md`.
* **Kernel versus paper.** Kernel: symmetric normalization and two-state path enumeration (`FrontierEscape.lean`); paper: the asymmetric transfer, the continuous optimization and all asymptotic theorems. Halász, Mertens and the one-source prime-factor law are `External input`.
* **Reproducibility.** `scripts/phase40_signed_lambert_astra.py` runs to exit status 0 locally (§5.1). The free-end cost table has mean 33/16 and the verifier reproduces the upper cost per block.
* **Specialists.** Halász-type mean values and pretentious multiplicative functions; experimental digit-expansion work (Bailey–Borwein–Crandall tradition).
* **Recommendation.** Keep as the strongest standalone candidate; include GF-231 in the next revision. One independent reading of the sign-dependent price argument (the endpoint potential *h* = −1 and the cyclic price inequality *v*_(*i*+1) ≤ 2*v*_*i*) is the single gate before any release decision.

### 3.2 Candidate B — Cyclotomic spectra and arbitrary-order normality (`GF-177`, `GF-190`, `GF-192`, `GF-211`, `GF-216`, `GF-226`; new `GF-233`, `GF-234`, `GF-236`, `GF-240`)

* **New principal theorems.** (i) The sharp coefficient threshold *K*_\*(*b*, *p*) = *B*(*B* − 1) + 1 for odd *p* and *B*² + (*B* − 1)/2 for *p* = 2, with a computable realization of every computable equal dimension (K2; the case *b* = 2, *p* = 3 recovers 13). (ii) The sparse law with arbitrarily many off-radix primes (K1). (iii) Cyclotomic resets with explicit Dim_FS bounds, e.g. 1/3 ≤ dim_FS ≤ 1/2 and 3/5 ≤ Dim_FS ≤ 3/4 for *T*₁ + 2*T*₂; joint dimension dim_J(*T*₁, *T*₂) ∈ [1, 5/4] (H). (iv) Every nonempty consecutive CR-07 block is normal (E/F, **pending review**, §1.2).
* **Closest prior art.** None found for the dimension-pair classification (Phase 37). The finite-state dimension framework is `External input`: Bourke–Hitchcock–Vinodchandran (read: full text; Theorem 5.4 is *strong* dimension, lower dimension is Theorem 5.10), Kozachinskiy–Shen (read: full text; Theorem 8; arXiv title is "Automatic Kolmogorov complexity, normality, and finite state dimension revisited"), Doty–Lutz–Nandakumar (located, not opened; §2.10).
* **Attribution.** K1, K2: W1-K-Sol. Resets and Hall results: W1-H-Sonnet. Block theorem: W1-F-Astra; ordered heads and the radix classification: W1-F-Sonnet.
* **Kernel versus paper.** Kernel: unique-minimum criterion, sparse orbit estimate, integer Hall bound. Paper: everything new above.
* **Reproducibility.** `phase40_cyclotomic_classical_sol.py`, `phase40_packets_information_sonnet.py`, `phase40_joint_log_rays_*.py` (§5.1).
* **Specialists.** Finite-state dimension (Lutz, Doty, Nandakumar, Hitchcock, Vinodchandran); ergodic theory of normality and determinism (Bergelson, Downarowicz).
* **Recommendation.** Retain "strong standalone candidate". The material from H (Theorems 3.1, 5.1, 5.2) fits B better than F; consider moving it there to keep each paper's thesis single.

### 3.3 Candidate C — Cap-two fields and moving-window rectangle discrepancy (`GF-179`, `GF-212`, `GF-226`; new `GF-242`)

* **New content.** L1 (raw lower bound to the quarter horizon), L2 (reciprocal packet obstruction), L3 (weighted cube), L4 (all-order fixed-shift signed correlations).
* **Closest prior art.** Manai, arXiv:2508.09319 (from Phase 37; **not re-verified in this wave**). Tao–Teräväinen, Duke Math. J. 168 (2019), Corollary 1.6 (read; it is the "weak logarithmic Elliott" statement for products of 1-bounded multiplicative functions that do not weakly pretend to be a Dirichlet character, not the odd-order Chowla statement, which is Theorem 1.1(i)).
* **Concern.** The cited Fourier-decay theorem of Li (§1.4.6, §2.9) is for stationary measures of Zariski-dense walks with a quantitative non-stationarity hypothesis. Candidate C rests on GF-126 and GF-179 through it. **Recommend that the hypothesis match be checked before any specialist circulation.**
* **Kernel versus paper.** Paper throughout for the new items.
* **Specialists.** Fourier decay and renewal theory for random walks (Li, Bourgain–Dyatlov tradition); logarithmic Elliott/Chowla (Tao, Teräväinen).
* **Recommendation.** Hold at its Phase 39 status; add L1–L4 only after the Li check.

### 3.4 Candidate D — Critical *E*\*(2), ordinary Lambert discrepancy (`GF-180`, `GF-189`, `GF-210`, `GF-222`, `GF-223`; new `GF-228`, `GF-229`, `GF-230`)

* **New principal theorems.** *D*⁺(*E*\*(2); 2) ≤ 0.998693979 (gap 1.306 × 10⁻³, against 1.918 × 10⁻⁵); recovery width 746,060; exact one-sided dual and the dither barrier (κ = 1/2 for every dither law); ordinary ceilings 0.873994321622952, 0.815649906271320, 0.797087898843704 and stationary witnesses at 0.8645, 0.8003, 0.7770 showing that the three milestones are out of reach for the stated inputs.
* **Closest prior art.** None found. The inputs are Mertens and the Gaussian/CRT comparison of GF-136. For the short-interval multiplicative-function background cite Matomäki–Radziwiłł (arXiv:2007.04290).
* **Attribution.** Astra: transport lemma, trimming, new constants; Sonnet: dual, barrier, sandwich; Sol: packing and stationary witnesses.
* **Kernel versus paper.** Kernel: the carry-zero coalescence and floor-free carry windows. Paper: all new constants and barriers. Every number is an exact `Fraction` certificate.
* **Reproducibility.** `phase40_critical_squarefree_astra.py` (exit 0, 6 s), `phase40_critical_squarefree_sonnet.py` (exit 0, 100 s), `phase40_ordinary_lambert_sol.py`.
* **Specialists.** Multiplicative functions in short intervals (Matomäki, Radziwiłł); additive combinatorics of digit expansions; ergodic theory of squarefree integers (Cellarosi–Sinai, J. Eur. Math. Soc. 15 (2013), located not read).
* **Recommendation.** "Ready for specialist review" as before; the manuscript must present Sonnet's dither barrier as a *scope statement*: what can and cannot be concluded from moment-type information.

### 3.5 Candidate E — Restricted-denominator bounds for *e*, π², Cahen and BBP (`GF-182`–`GF-184`, `GF-193`–`GF-195`, `GF-225`; new `GF-243`)

* **New content.** M1–M5. **M1 must not be relied on until re-derived** (§1.4.4); M3 (Gaussian rational log identities), M4 (γ approximants) and M5 (Padé residues, Cahen) are structurally independent of the faulty constants.
* **Closest prior art, verified in §2.7.** Davison–Shallit (Monatsh. Math. 111 (1991); read only through OCR fragments and Sondow's secondary account; the partial quotients of Cahen's constant were checked numerically), Sondow (Proc. AMS 131 (2003), identity (7) and numbering checked on arXiv v2), Brent–Johansson (Math. Comp. 84 (2015), Theorem 1 read in full), Broadhurst (arXiv:math/9803067, (48)–(49) checked numerically), Adegoke (arXiv:1603.05810, preprint).
* **Kernel versus paper.** Paper; *e*-Padé congruences are exact arithmetic.
* **Specialists.** BBP-type formula community; irrationality via Padé approximation.
* **Recommendation.** Hold M1; publish M3–M5 in the "methods and arithmetic frontiers" paper after the Adegoke repair.

### 3.6 Candidate F — Inverse arithmetic representation and nested tail packing (`GF-198`–`GF-207`, `GF-214`, `GF-215`, `GF-217`–`GF-221`; new `GF-232`, `GF-233`, `GF-234`, `GF-235`, `GF-236`)

* **New principal theorems.** The elementary quadratic deadline *M*_*N* ≤ 16*N*² (positive dyadic partitions), with the matching Mersenne-ray barrier *M*_*d* ≥ *d*(*d* + 1)/2; the radix classification of ln 2 (only *b* = 2 on one rational line, and *b* = 3) and the zero-depth barrier ρ̂ ≥ 1/2 with equality exactly at CC-01; the Pareto frontier with a Baker-type scaled-depth barrier; the defect calculus; the up-closed direction obstruction of the Hall region; every consecutive CR-07 block (pending review).
* **Removes an external dependency.** GF-221's subexponential deadline used Theorem 1.6 of DeVos–Goddyn–Mohar–Šámal; the quadratic bound does not (§2.1).
* **Closest prior art.** DeVos–Goddyn–Mohar–Šámal, "A quadratic lower bound for subset sums" (read: arXiv v2 full text); Bergelson–Downarowicz, arXiv:2506.12929 (read: full text; Prop. 4.9 bounds lower and upper entropies of *x* + *y*; the exact statement is paraphrased because bars were lost in extraction); Doty–Lutz–Nandakumar (Inf. Comput. 205 (2007); located, not opened); Cellarosi–Sinai (J. Eur. Math. Soc. 2013; located, not read). Zsigmondy and Baker–Wüstholz are classical `External input`.
* **Kernel versus paper.** Kernel: the unique-minimum criterion and the integer Hall bound used in the reset and rank arguments; the rest is paper.
* **Specialists.** Zero-sum and subset-sum combinatorics (DeVos, Goddyn, Mohar, Šámal); transcendence/linear forms in logarithms; ergodic theory of normality.
* **Recommendation.** Strong enough to split. A natural three-way division: (F1) positive dyadic partitions and ray barriers (GF-232); (F2) moment-cancelling logarithm identities and the CC-01 classification (GF-215, GF-235); (F3) packets and Hall (GF-217–GF-220, GF-233, GF-234). A single "catalogue" paper would repeat the weakness `CANDIDATES.md` already warns about.

### 3.7 New: Euler and modular-form dossier (proposed Candidate G; `GF-04`, `GF-16`, `GF-17`, `GF-20`, `GF-27`, `GF-29`, `GF-43`, `GF-53`, `GF-74`, `GF-196`; new `GF-237`, `GF-238`, `GF-239`)

* **Proposed title** (from W1-J-Sonnet §11.4): *Digit distributions of Euler-product values: lacunary cubes, the weight-one square, and the overlap regime*.
* **Principal theorems.**
  1. *Cube.* *E*_*b*³ is simply normal in base 2, disjunctive and has *D*⁺ = 1, with 1 − *D*_*N* = √2 log_*b* *N*/√*N* + *O*(1/√*N*) (GF-04, partly Lean).
  2. *Square.* *E*_*b*² ∈ *K*_*b*; the exact anatomy of the sieve obstruction: *c*\* = 0.1148… splits as the level factor 2^(3/4) times a dimension-3/4 β-sieve factor in [1.294, 1.295] (J-Sonnet §2); successor-blindness; the pair-gap identity (J-Sonnet §3).
  3. *All radices at once.* Outside *o*(*N*) starts, simultaneously for every *b* ≥ 2, the next *L* digits of *E*_*b*² are 0^*L* or (*b* − 1)^*L* according to the local sign (J-Astra Thm 1).
  4. *Serre's list.* Exact integer expansions of *E*^*r* through *q*²⁰⁰⁰ for *r* in {2, 4, 6, 8, 10, 14, 26}; *E*²⁶ is a sum of two CM components with accidental zeros; the isolation constant 64 improves to 32, 16, 8 in three tiers (the "threshold slash"; T1 uses no new input, T2 a restricted polynomial Selberg sieve, T3 Bombieri–Vinogradov in progressions with the Bombieri–Davenport sieve); the dichotomy for *E*(2^(−*k*))^*r*, *r* = 4, 6, 8, holds from *k* ≥ 277, 370, 416 (GF-53) to 139, 185, 208 (T1), 70, 93, 104 (T2) and 35, 47, 52 (T3); weight-one prime subseries of η(12τ)² with digit frequencies in [1/16, 15/16] (J-Sonnet §5–8).
  5. *Complete rationally scaled modular values.* *D*(*E*³)(1/2)/*d* has binary one-frequency 21/40, 1/2, 7/12 for *d* = 5, 7, 9; θ₃(1/*b*)²/8 has the stated orbit laws (J-Astra Thm 4–5; independent replay in §1.4.3).
  6. *Approximate-coefficient barrier.* Diverging allowances realize any digit law; bounded errors on a density-zero set preserve all weak orbit laws (J-Astra Thm 3 and Corollary 3a).
* **Closest prior art, verified in §2.5.** Bailey–Borwein–Crandall–Pomerance, J. Théor. Nombres Bordeaux 16 (2004), 487–518 (full text read). They prove that the number of binary ones in the first *N* digits of Σ_{*n*∈ℤ} 2^(−*n*²) **squared** is asymptotic to *C*₀ *N*/√(log *N*) with *C*₀ ≈ 0.7996 (Theorem 9.4, stated there for *z*²; the same density holds for the two-sided sum, equal to θ₃(1/2)), and remark without proof that higher powers *z*³, *z*⁴ are "likely 2-normal". Their paper treats neither Euler products nor derivatives, and has no analogue of the cube result (disjunctive, simply normal, *D*⁺ = 1). The exponent in the denominator was reconstructed from a text layer with a lost radical, so the printed page should be checked. **"Borwein–Corless" is not supported as prior art** (§2.5). Bailey–Crandall 2001 and 2002 give the normality framework and conditional normality of the Erdős–Borwein constant and contain nothing on Euler or theta values.
* **Attribution.** GF-04, GF-16, GF-17, GF-20, GF-29, GF-43, GF-53, GF-74, GF-196: earlier phases. J-Astra: items 3, 5, 6. J-Sonnet: items 2 (anatomy), 4. Items 1 and 2 (frequency bound) belong to the earlier registry.
* **Kernel versus paper.** Kernel: *K*_*b* membership, automaton periodicity, pentagonal gap cancellation (the elementary skeleton). Paper: every sieve, short-interval and modular step. External inputs (all in §2): Serre 1985 (lacunarity list), Martin 1996, Murty–Petersen 2013, Matomäki–Radziwiłł (preprint), Iwaniec 1980, Bombieri–Davenport 1966, Bombieri–Vinogradov, Halász.
* **Reproducibility.** `phase40_euler_modular_astra.py` (exit 0, 1 s), `phase40_euler_modular_sonnet.py` (exit 0, 9 s); §1.4.3 independent exact-rational replay of Theorem 4.
* **Independent specialists.** Short-interval behaviour of multiplicative functions (Matomäki, Radziwiłł); Bombieri–Vinogradov for Frobenius classes (Murty, Petersen); sieve theory and β-sieve constants (Iwaniec, Friedlander, Wu); lacunary eta powers and CM/dihedral forms (the Serre–Martin tradition); digit expansions of theta and Euler-type values and experimental number theory (Bailey, Pomerance, Bugeaud, Adamczewski).
* **Gates** (J-Sonnet's, which I endorse, plus one): (1) literature priority search, now done in §2 with the limits stated there; (2) specialist reading of the external-input usage, in particular the normalization Λ of Lemma 6.3 and the constants *K* = 3π/4, *c*\*; (3) status of Matomäki–Radziwiłł 2020 (preprint versus journal; I could not determine it); (4) scope hygiene: every weight-≥ 2 statement must say that it concerns prime subseries; (5) J-Astra's Theorem 4 must state the sign convention (§1.4.3).
* **Recommendation.** **Category 3, a strong candidate for a future public preprint, conditional on the gates.** I agree with W1-J-Sonnet's recommendation of a new candidate rather than a revision of a released paper. Note the independence caveat: Sonnet wrote the dossier for its own tracks; the combined dossier above was assembled by the same model family.

## 4. Benchmark audit (`BC-01`–`BC-50` and `BF-01`–`BF-27`)

### 4.1 Result

**No benchmark status changes.** The two rosters are not modified (no constant is added, removed, replaced or renumbered). A status may change only when a registered result or named published theorem establishes it; no Wave I result is registered yet, cross-provider AI review is not independent human peer review, and none of the Wave I theorems decides a recorded `open` field of any `BC` entry. Three things nevertheless change **text** in the rosters (the frontier and summary fields): the base-16 result for *E*₊(8), the new critical squarefree and ordinary Lambert bounds, and the improved mixed-product bound; the Euler, theta, cyclotomic and cap-two families gain registry references and sharper frontier sentences. These are listed exactly in §4.3, **for the Coordinator to apply after registration and review; none is applied here**.

### 4.2 Items singled out in the assignment

* **BF-26.** Base 16 for ordinary *E*₊(8) leaves the frontier: any prefix-limit hexadecimal digit law has total variation at least 0.009026563 from uniform (GF-231), so *E*₊(8) is simply nonnormal in every base 2^ℓ with ℓ ≥ 4, leaving only bases 4 and 8 (ℓ = 2, 3). The critical squarefree bound improves to *D*⁺(*E*\*(2); 2) ≤ 0.998693979 with recovery width *W* = 746,060 (upper mean error 0.005738176), against 1 − 0.000019180188607 and *W* = 100,611,128 (error 0.006497973595) in Phase 39. The three ordinary ceilings improve slightly (0.873994321622952, 0.815649906271320, 0.797087898843704 against 0.873994321739, 0.815653691167, 0.797102919214), and the stationary witnesses at 0.864503525505, 0.800348484483 and 0.776965051054 show that the milestones 0.85 and 0.80 (and 0.75 for *E*(16)) are not reachable from the inputs used.
* **BC-37, BC-38, BC-39 (Erdős–Borwein family).** No Wave I result changes any field. `discrepancy_status` stays `strict_upper_bound`; `disjunctivity` stays `proved_disjunctive`. Campbell's result (the word 11 occurs infinitely often in the binary expansion of *E*) is an unrefereed, AI-assisted preprint and is not used for any status.
* **BC-50.** Bound improves from 4/11 + 2.85 × 10⁻¹⁰ to 4/11 + 2.85 × 10⁻³⁰ (GF-241). Simple and full normality stay `open`; disjunctivity stays proved.
* **BF-08, BF-09, BF-11, BF-12, BF-13 (Euler, theta, modular).** No field changes. New registry references and frontier sentences (§4.3, items 5–7).
* **BF-05, BF-02, BF-03 (cyclotomic and Stoneham).** No field changes (§4.3, items 3–4).
* **BF-20 (cap-two tower).** No field changes; update held until the Li hypothesis check.
* **BF-23, BF-24.** No field changes.

### 4.3 Exact Wave IV text updates (not applied)

Each item gives the field, the old text where it is replaced, and the exact new text. "`registry_ids`, append" lines add identifiers that exist only once the §6 drafts are registered with the stated numbers.

**Item 1. `BF-26`, field `open_frontier`.** Old text:

> Exact limiting digit frequencies and exact discrepancy of E(2^k) and E_+(2^k) for fixed k ≥ 3; binary simple nonnormality of E(2), E(4), E∗(2), E_+(2^k) (1 ≤ k ≤ 15), and E_+∗(2^k) (1 ≤ k ≤ 14); ordinary E_+(8) in bases 4, 8, and 16 (2 ≤ ℓ ≤ 4); D⁺(E(8); 2) < 0.80 and D⁺(E(4); 2) < 0.85; E(b^k) in non-power-of-2 bases (E(9)_3, E(25)_5, E(100)_{10}); non-power-of-two construction-radix disjunctivity.

New text:

> Exact limiting digit frequencies and exact discrepancy of E(2^k) and E_+(2^k) for fixed k ≥ 3; binary simple nonnormality of E(2), E(4), E∗(2), E_+(2^k) (1 ≤ k ≤ 15), and E_+∗(2^k) (1 ≤ k ≤ 14); ordinary E_+(8) in bases 4 and 8 (ℓ = 2, 3; base 16 is simply nonnormal by GF-231); D⁺(E(8); 2) < 0.80 and D⁺(E(4); 2) < 0.85 (current ceilings 0.815649906271320 and 0.873994321622952; stationary witnesses at 0.800348484483 and 0.864503525505 show the milestones are out of reach of the inputs of GF-230, BA-107); the carry-mean sign κ − 1/2 of E∗(2) (BA-105) and D⁺(E∗(2); 2) below the current 0.998693979 (GF-228); E(b^k) in non-power-of-2 bases (E(9)_3, E(25)_5, E(100)_{10}); non-power-of-two construction-radix disjunctivity.

**`BF-26`, field `summary`, append:** "Phase 40: ordinary E_+(8) is simply nonnormal in every base 2^ℓ with ℓ ≥ 4, by sign-dependent periodic prices (GF-231; total variation from uniform in base 16 at least 0.009026563). For the critical squarefree series D⁺(E∗(2); 2) ≤ 0.998693979 and carry recovery at width 746,060 with upper mean error at most 0.005738176 (GF-228); every dither-convolution law has carry mean 1/2, so no moment-type constraint can force κ > 1/2 (GF-229, BA-105). For ordinary E(4), E(8), E(16) the discrepancy ceilings are 0.873994321622952, 0.815649906271320 and 0.797087898843704, and stationary rows consistent with all published occupancy and carry floors attain anchored excess 0.864503525505, 0.800348484483 and 0.776965051054 (GF-230, BA-107)." **`registry_ids`, append:** `GF-228`, `GF-229`, `GF-230`, `GF-231`.

**Item 2. `BF-23`, field `summary`, append:** "Phase 40: every nonempty consecutive block of the p-free logarithmic rays with coefficients 1/m is base-b normal for every odd prime p not dividing b, including every nonempty CR-07 block at b = 2, p = 3 (GF-236; pending independent review); for ln 2 only radices 2 and 3 carry a cyclotomic representation, and for dyadic identities of zero scaled depth the rate is at least 1/2 with equality exactly for CC-01 (GF-235, BA-110). Positive dyadic partitions of the logarithm series exist with deadline M_N ≤ 16N² (GF-232), against the ray-only barrier M_d ≥ d(d+1)/2 (BA-109). Native ternary normality of ln 2 is equivalent to cancellation on diagonal heads at every fixed harmonic." `open_frontier` unchanged. **`registry_ids`, append:** `GF-232`, `GF-235`, `GF-236`.

**Item 3. `BC-50`, field `discrepancy_summary`, and `BF-03`, field `summary`.** In `BC-50.discrepancy_summary` replace "D⁺ ≤ 4/11 + 2.85 × 10⁻¹⁰ (ST-32)" by "D⁺ ≤ 4/11 + 2.85 × 10⁻³⁰ (GF-241; previously 4/11 + 2.85 × 10⁻¹⁰, ST-32)". In `BF-03.summary` replace each of "D⁺ ≤ 4/11 + 2.85 × 10⁻¹⁰" and "within 2.85 × 10⁻¹⁰ of the fixed-depth barrier 4/11 (ST-32)" by the same statement with 2.85 × 10⁻³⁰ and the citation "(GF-241)". The digit-frequency conclusion (each binary digit has frequency in [0.136, 0.864]) is unchanged to the stated precision. **`registry_ids`, append `GF-241` to both.**

**Item 4. `BF-02`, field `summary`.** Replace "of degree 128" in "every polynomial of degree 3 through 120, of degree 128, or in sixteen infinite cyclic-descent families (ST-31, ST-33)" by "of degrees 128 and 129 (the latter by GF-241)". `open_frontier` unchanged. **`BF-05`, field `summary`, append:** "Phase 40: the dense cyclotomic seed alphabet fills its full interval exactly for K ≥ K_∗(b, p) = B(B − 1) + 1 (odd p) and B² + (B − 1)/2 (p = 2), B = b^{ord_p(b)}, with a computable realization of every computable equal dimension (GF-240); cyclotomic resets give explicit bounds such as 1/3 ≤ dim_FS ≤ 1/2 for T_1 + 2T_2 (GF-233); the Hall inequalities define an up-closed region and give no upper bounds (GF-234, BA-113)." In the `BF-05` `open_frontier` clause "dense K ≥ 13 is interval-universal per GF-226/BA-104" write "dense K ≥ K_∗(b, p) is interval-universal per GF-226, GF-240 and BA-104". **`registry_ids`, append:** `GF-233`, `GF-234`, `GF-240` (BF-05) and `GF-241` (BF-02).

**Item 5. `BF-08`, field `summary`, append:** "Phase 40: outside o(N) starts, simultaneously for every radix b ≥ 2, the next L digits of E_b² are 0^L or (b − 1)^L according to the local sign (GF-237). The frequency constant 0.1148… for these words splits exactly as the level factor 2^{3/4} times a dimension-3/4 β-sieve factor, and successor-sieve inputs are blind to it (GF-239, BA-115). The isolation constant of GF-53 improves from 64 to 32, 16, 8 in three tiers (the last two use a restricted polynomial Selberg sieve, respectively Bombieri–Vinogradov in progressions with the Bombieri–Davenport sieve), moving the dichotomy thresholds for E(2^{−k})^r, r = 4, 6, 8, from k ≥ 277, 370, 416 to k ≥ 139, 185, 208 (no new input), 70, 93, 104 and 35, 47, 52; these concern prime subseries and the dichotomy, not the full values." `open_frontier` unchanged. **`registry_ids`, append:** `GF-237`, `GF-239`.

**Item 6. `BF-09`, field `summary`, append:** "Phase 40: for Y_d = D(E³)(1/2)/d, with D = q d/dq and the fractional part of the (negative) quotient, the limiting binary one-frequency is 21/40, 1/2 and 7/12 for d = 5, 7, 9, with limiting extreme discrepancies 1/4, 1/7, 1/2; Y_7 is simply normal in binary with two-bit frequencies (3, 4, 4, 3)/14 and the word 0001 has limiting frequency 0 (GF-238)." **`BF-11`, field `summary`, append:** "Phase 40: the orbit of θ₃(1/b)²/8 under x ↦ bx mod 1 is asymptotically uniform on {1, 5}/8 for b ≡ 1 mod 4 and on {1, 3, 5, 7}/8 for b ≡ 3 mod 4; none of these values is simply normal in its native radix (GF-238)." **`registry_ids`, append:** `GF-238` (both).

**Item 7. `BF-12`, field `summary`, append:** "Phase 40: the prime Fourier subseries of η(12τ)² has binary digit frequencies in [1/16, 15/16] (GF-239); this concerns a prime subseries, not a member of the family." **`BF-13`, field `summary`, append:** "Phase 40: Serre's list {2, 4, 6, 8, 10, 14, 26} of exponents with lacunary E^r is catalogued through q^2000 (E^26 is a sum of two CM components with accidental zeros; GF-239). For E^24 and θ₃⁴ any prescribed allowance M(n) → ∞ on the coefficients permits any digit law while keeping the coefficients exact off a density-zero set, so coefficient approximations without a rate cannot decide the digits (GF-237, BA-114)." `open_frontier` unchanged. **`registry_ids`, append:** `GF-239` (BF-12), `GF-237`, `GF-239` (BF-13).

**Item 8. `BF-20`, field `summary`, append (held until the Li hypothesis check):** "Phase 40: an individual-window raw lower bound holds up to the quarter horizon for every transcendental element of a selected cap-two field and every radix, and fixed-shift signed correlations of all orders vanish in the logarithmic sense (GF-242)." `open_frontier` unchanged.

**Item 9. `BF-24`, field `summary`, append (partly held):** "Phase 40: Gaussian rational logarithm identities with simultaneous moment cancellation remove any fixed number of native denominator bands for ln 2, ln 3, ln 10 and arctan(1/2), and give approximations of γ with error O(1/n) after cancelling arbitrarily many fixed top bands (GF-243). The larger π² fibre of GF-243 is held until its identity is re-derived with the published coefficients 144/5, 144/5, 48/5." `open_frontier` unchanged.

**Item 10. `BC` rows.** No field of any `BC` entry changes. Optional `notes` sentences for `BC-08`–`BC-13`, `BC-16`–`BC-18`, `BC-22`, `BC-23` and `BC-44` follow the content of §4.4 (column "Wave I touch") and should be written only after the `GF-243` repair.

### 4.4 Record-by-record check

Status columns are copied from the TOML: full normality / simple normality / disjunctivity / discrepancy / digit frequency / barrier. Every row is checked; "None" means that no Wave I result bears on the record. **No row changes status.**

**Classical constants.**

| ID | Name | Recorded status | Wave I touch | Status change |
|---|---|---|---|---|
| BC-01 | √2 | open / open / open / open / open / barrier proved | None. | No |
| BC-02 | √3 | open / open / open / open / open / barrier proved | None. | No |
| BC-03 | √5 | open / open / open / open / open / barrier proved | None. | No |
| BC-04 | Golden ratio φ | open / open / open / open / open / barrier proved | None. | No |
| BC-05 | ∛2 | open / open / open / open / open / barrier proved | None. | No |
| BC-06 | Plastic number ρ | open / open / open / open / open / barrier proved | None. | No |
| BC-07 | √2 + √3 | open / open / open / open / open / barrier proved | None. | No |
| BC-08 | π | open / open / open / open / open / barrier proved | M6: the synchronized-head constraint applies to the BBP path; Gaussian moment identities give a separate log path with prescribed bands removed (GF-243). Full-value transfer must still account for fixed-prime powers and the remaining bands. No result about digits. | No |
| BC-09 | ln 2 | open / open / open / open / open / barrier proved | GF-232 (positive dyadic partition, deadline 16*N*², barrier BA-109), GF-235 (rate law, zero-depth barrier, radix classification, BA-110), GF-236 (every nonempty consecutive CR-07 block normal, pending review) and the diagonal obstruction: native ternary normality of ln 2 is equivalent to cancellation on diagonal heads at every fixed harmonic. All statements concern finite rays or heads, not ln 2. | No |
| BC-10 | ln 3 | open / open / open / open / open / no barrier recorded | M3: Gaussian rational interpolation removes any fixed number of native denominator bands (GF-243). Unresolved step: an orbit estimate at a scale compatible with the geometric tails. | No |
| BC-11 | ln 10 | open / open / open / open / open / no barrier recorded | As BC-10; the exact log relation for ln 10 must be respected in any synchronized transfer (GF-243). | No |
| BC-12 | π² | open / open / open / open / open / no barrier recorded | M1 (larger π² fibre; **requires re-derivation, Adegoke coefficients, §1.4.4**), M2 (ten synchronized heads jointly uniform at each large ray cutoff) and the scale constraint BA-116 (uniform-in-head convergence impossible for the full ten coordinates). | No |
| BC-13 | arctan(1/2) | open / open / open / open / open / no barrier recorded | As BC-10 (GF-243). | No |
| BC-14 | Gelfond's constant e^π | open / open / open / open / open / no barrier recorded | None. | No |
| BC-15 | Gelfond–Schneider constant 2^√2 | open / open / open / open / open / no barrier recorded | None. | No |
| BC-16 | e | open / open / open / open / open / barrier proved | M5: radix-coprime Padé denominators on explicit progressions give a digit-prefix comparison up to log_*b*(*q*_*n* *n*) − *O*(1) (GF-243). Missing step: a digit event of positive density within those prefixes. | No |
| BC-17 | 1/e | open / open / open / open / open / no barrier recorded | As BC-16. | No |
| BC-18 | e² | open / open / open / open / open / no barrier recorded | As BC-16. | No |
| BC-19 | Γ(1/4) | open / open / open / open / open / no barrier recorded | None. | No |
| BC-20 | Γ(1/3) | open / open / open / open / open / no barrier recorded | None. | No |
| BC-21 | Continued-fraction constant [0; 1, 2, 3, …] | open / open / open / open / open / barrier proved | None. | No |
| BC-22 | Apéry's constant ζ(3) | open / open / open / open / open / barrier proved | The common-clock residue rule makes several native bands testable for ζ(3) (GF-243). The cited Broadhurst equations are (48)–(49) in the form (7/8)ζ(3) = 6*S*_{3,1} + 4*S*_{3,3}; 672ζ(3) is derived from them (§1.4.5). | No |
| BC-23 | L(1, χ_4) = π/4 | open / open / open / open / open / no barrier recorded | As BC-08; for π/4 the rational factor preserves the denominator conclusion outside finitely many primes (GF-243). | No |
| BC-24 | L(1, χ_{−3}) = π/(3√3) | open / open / open / open / open / no barrier recorded | None. | No |
| BC-25 | L(1, χ_8) = ln(1 + √2)/√2 | open / open / open / open / open / no barrier recorded | None. | No |
| BC-26 | L(1, χ_{12}) = ln(2 + √3)/√3 | open / open / open / open / open / no barrier recorded | None. | No |
| BC-27 | Euler's product E_2 | nonnormal / simply normal / non disjunctive / maximal K b / exact law / resolved | None. J-Astra Theorem 1 concerns *E*_*b*² (BC-29), not the first power. | No |
| BC-28 | Euler's product E_3 | nonnormal / not simply normal / non disjunctive / maximal K b / exact law / resolved | None. | No |
| BC-29 | Euler's square E_2² | nonnormal / open / open / maximal K b / nontrivial bound / resolved | GF-237 (digits 0^*L*, (*b* − 1)^*L* in every radix at once, local sign), GF-239 (exact anatomy of *c*\* = 0.1148…, BA-115). Simple normality and disjunctivity stay Open. | No |
| BC-30 | Euler's cube E_2³ | nonnormal / simply normal / disjunctive / maximal K b / exact law / resolved | None directly. J-Astra Theorem 4 treats *D*(*E*³)(1/2)/*d*, a different constant (GF-238). | No |
| BC-31 | Euler's fourth power E_2⁴ | open / open / open / open / open / barrier proved | GF-239 (support catalogue for *E*⁴, isolation tiers T1–T3, dichotomy from *k* ≥ 139, 185, 208 / 70, 93, 104 / 35, 47, 52 for *r* = 4, 6, 8) concerns prime subseries and the dichotomy only; the full value of *E*₂⁴ remains Open. | No |
| BC-32 | Partition constant P_2 | open / open / open / open / open / barrier proved | None. | No |
| BC-33 | Jacobi theta value Θ_3(1/2) | nonnormal / not simply normal / non disjunctive / maximal K b / exact law / resolved | None. | No |
| BC-34 | Squared theta value Θ_3(1/2)² | nonnormal / not simply normal / disjunctive / maximal K b / exact law / resolved | None. The prior-art statement (BBCP 2004, Theorem 9.4) is already cited in the record and was re-read in full by a Wave II sub-agent; the exponent of the logarithm in the denominator was reconstructed from a text layer with a lost radical (§2.5). | No |
| BC-35 | Cubed theta value Θ_3(1/2)³ | open / open / open / open / open / barrier proved | None. BBCP's remark that higher powers are "likely 2-normal" is a heuristic, not a theorem; the entry stays Open. | No |
| BC-36 | Eisenstein value E_4(1/2) | open / open / open / open / open / no barrier recorded | None. | No |
| BC-37 | Erdős–Borwein constant E | open / open / disjunctive / strict upper bound / nontrivial bound / barrier proved | None. Campbell 2026 (arXiv:2605.24160, unrefereed, LLM-assisted) shows that the word 11 occurs infinitely often in the binary expansion of *E*; this does not change any field (no normality statement). | No |
| BC-38 | Odd Erdős–Borwein constant E_odd | open / open / disjunctive / strict upper bound / nontrivial bound / barrier proved | None. | No |
| BC-39 | Plus Erdős–Borwein constant E_+ | open / open / disjunctive / strict upper bound / nontrivial bound / barrier proved | None. W1-C-Astra treats *E*₊(8), not *E*₊(2). | No |
| BC-40 | Multiplicative Lambert series L_{χ_4}(2) | nonnormal / not simply normal / disjunctive / maximal K b / exact law / resolved | None. | No |
| BC-41 | Multiplicative Lambert series L_{χ_{−3}}(2) | nonnormal / not simply normal / disjunctive / maximal K b / exact law / resolved | None. | No |
| BC-42 | Reciprocal Fibonacci constant ψ | open / open / open / open / open / barrier proved | None. | No |
| BC-43 | Divisor-sum Lambert value Σ σ(n) 2^{−n} | open / open / open / open / open / no barrier recorded | None. | No |
| BC-44 | Cahen's constant | open / open / open / open / open / barrier proved | M5: strong periodic approximants obey a union of divisibility conditions on the period length (GF-243). The arithmetic task of exploiting them at growing periods is open. Davison–Shallit's partial quotients were checked numerically by a sub-agent. | No |
| BC-45 | Kempner–Fredholm number | nonnormal / not simply normal / non disjunctive / maximal K b / exact law / resolved | None. | No |
| BC-46 | Liouville's constant | nonnormal / not simply normal / non disjunctive / maximal K b / exact law / resolved | None. | No |
| BC-47 | Champernowne's constant | normal / simply normal / disjunctive / zero normal / exact law / resolved | None. | No |
| BC-48 | Copeland–Erdős constant | normal / simply normal / disjunctive / zero normal / exact law / resolved | None. | No |
| BC-49 | Binary Stoneham constant α(2, 3) | normal / simply normal / disjunctive / zero normal / exact law / resolved | None. | No |
| BC-50 | Stoneham product α(2, 3) α(2, 5) | open / open / disjunctive / strict upper bound / nontrivial bound / barrier proved | K3: *D*⁺ ≤ 4/11 + 285/10³² = 4/11 + 2.85 × 10⁻³⁰ (GF-241), replacing 2.85 × 10⁻¹⁰ (ST-32). The zero-slack equivalence of ST-35 is untouched. Text-only update (§4.3, item 3); no status field changes. | No |

**Arithmetic families.**

| ID | Name | Recorded status | Wave I touch | Status change |
|---|---|---|---|---|
| BF-01 | Stoneham numbers and their polynomial images | normal / simply normal / disjunctive / zero normal / exact law / resolved | None. | No |
| BF-02 | Parameter-two Stoneham polynomials | partial / partial / partial / partial / partial / no barrier recorded | K3: degree 129 certified (degrees 65 and 96 are already inside ST-31's range); GF-241. Text-only update. | No |
| BF-03 | Mixed-prime Stoneham products | open / open / partial / strict upper bound / partial / barrier proved | K3: bound 4/11 + 2.85 × 10⁻³⁰ for α(2,3)α(2,5) (GF-241). Text-only update. | No |
| BF-04 | Signed Stoneham shells | classified / partial / partial / classified / partial / resolved | None. | No |
| BF-05 | Finite combinations of Stoneham-type components | classified / partial / partial / partial / partial / no barrier recorded | K1 (sparse law, arbitrarily many off-radix primes), K2 (threshold *K*_\*(*b*, *p*), computable equal dimensions), resets (GF-233), Hall direction obstruction (GF-234, BA-113): GF-240, GF-233, GF-234. Text-only update. | No |
| BF-06 | Localized logarithms and polylogarithms | classified / partial / partial / classified / partial / resolved | None. | No |
| BF-07 | Masked supports and polynomial weights | partial / partial / partial / partial / partial / no barrier recorded | None. | No |
| BF-08 | Powers of Euler's product | partial / partial / partial / partial / partial / barrier proved | GF-237 (all radices at once), GF-239 (anatomy, thresholds), BA-114, BA-115. Text-only update. | No |
| BF-09 | Rational scalings of Euler powers | partial / partial / partial / partial / partial / no barrier recorded | GF-238: exact binary laws of *D*(*E*³)(1/2)/*d* for *d* = 5, 7, 9 (a derivative value of a complete modular form, scaled). Text-only update. | No |
| BF-10 | Normal reciprocals of kernel elements | classified / partial / partial / partial / partial / barrier proved | None. | No |
| BF-11 | Binary quadratic-form theta values | nonnormal / not simply normal / partial / maximal K b / exact law / resolved | GF-238: θ₃(1/*b*)²/8 orbit laws (extreme discrepancy 1/2 for *b* ≡ 1 mod 4 and 1/4 for *b* ≡ 3 mod 4; not simply normal in its native radix). Text-only update. | No |
| BF-12 | Integer-coefficient weight-one modular forms | nonnormal / partial / open / maximal K b / partial / resolved | GF-239 Theorem 8.1: the prime subseries of η(12τ)² has digit frequencies in [1/16, 15/16]. Concerns a prime subseries, not the family member; text-only update. | No |
| BF-13 | Higher-weight modular values and theta powers | open / open / open / open / open / barrier proved | GF-239: isolation tiers and Serre-list support for prime subseries, dichotomy for *E*(2^(−*k*))^*r*; GF-237 and BA-114 approximate-coefficient barrier for *E*²⁴ and θ₃⁴. The open frontier is unchanged. Text-only update. | No |
| BF-14 | Partition generating function | open / open / open / open / open / barrier proved | None. | No |
| BF-15 | Multiplicative Lambert series | nonnormal / not simply normal / disjunctive / maximal K b / exact law / resolved | None. | No |
| BF-16 | Even-order character Lambert series and q-digamma reflections | nonnormal / partial / partial / maximal K b / partial / resolved | None. | No |
| BF-17 | Odd-order character Lambert series | partial / partial / partial / partial / partial / barrier proved | None. | No |
| BF-18 | Erdős–Borwein-type divisor series | partial / partial / partial / partial / partial / barrier proved | None. | No |
| BF-19 | Valuation-weighted power schedules | partial / partial / partial / partial / partial / barrier proved | None. | No |
| BF-20 | All-prime protected-pole algebras | normal / simply normal / disjunctive / zero normal / exact law / resolved | GF-242 (L1: raw lower bound to the quarter horizon; L4) after the Li hypothesis check (§1.4.6). Text-only update, held. | No |
| BF-21 | Lacunary 0–1 series | nonnormal / not simply normal / non disjunctive / maximal K b / exact law / resolved | None. | No |
| BF-22 | Algebraic irrationals | open / open / open / open / open / barrier proved | None. | No |
| BF-23 | Logarithms of rationals | open / open / open / open / open / barrier proved | GF-232, GF-235, GF-236 and BA-109, BA-110, BA-111. The frontier "*D*⁺(ln 2; 2) < 1" is unchanged. Text-only update. | No |
| BF-24 | BBP-type polylogarithmic constants | open / open / open / open / open / barrier proved | GF-243 (Gaussian rational identities, γ approximants; M1 held). Frontier unchanged. Text-only update, partly held. | No |
| BF-25 | Prescribed-discrepancy synthetic expansions | classified / partial / partial / classified / partial / resolved | None. | No |
| BF-26 | Dense arithmetic Lambert series in power-of-two and aligned bases | partial / partial / partial / partial / partial / barrier proved | GF-228 (*D*⁺(*E*\*(2); 2) ≤ 0.998693979, *W* = 746,060), GF-229 (dither barrier BA-105, ceiling BA-106), GF-230 (new ordinary ceilings, stationary witnesses BA-107), GF-231 (*E*₊(8) base 16, BA-108). **Frontier text changes**: base 16 leaves the frontier (§4.3, item 1). | No |
| BF-27 | Mahler m-ary partition reciprocals Y_{b,m} (m ≥ 3) | nonnormal / not simply normal / open / maximal K b / exact law / resolved | None. | No |

## 5. Mechanical validation (what was run and what it showed)

### 5.1 Wave I verifiers re-run locally

All eleven scripts were run from the repository root on the Windows host with `python3 -B scripts/phase40_<name>.py` (standard library only, `PYTHONIOENCODING=utf-8`, timeout 1500 s each). **All eleven exit with status 0 and print nothing to standard error.** This establishes that the committed scripts run and reproduce their own finite claims; it does not establish any asymptotic statement, and no Hail run was made.

| Script | Exit | Seconds | Last line of output |
|---|---:|---:|---|
| `phase40_euler_modular_astra.py` | 0 | 1 | `PASS` |
| `phase40_euler_modular_sonnet.py` | 0 | 9 | `EXIT 0` |
| `phase40_joint_log_rays_sonnet.py` | 0 | 70 | (final certificate list) |
| `phase40_critical_squarefree_sonnet.py` | 0 | 100 | "every SUMMARY string occurs verbatim in the note" |
| `phase40_packets_partitions_astra.py` | 0 | 26 | `Square-index Lambert carry cases 180` |
| `phase40_signed_lambert_astra.py` | 0 | 3 | `asymmetric base 8 21/8 upper cost per block 2.744308029` |
| `phase40_cyclotomic_classical_sol.py` | 0 | 483 | `M5: 54 odd-modulus Pade residues, five lifted dyadic rows and eight Cahen rows` |
| `phase40_joint_log_rays_astra.py` | 0 | 4 | `second-order ray pole checks, k = 2 through 8` |
| `phase40_critical_squarefree_astra.py` | 0 | 6 | `PASS` |
| `phase40_ordinary_lambert_sol.py` | 0 | 8 | `Replay passed 3024 carry and packed-residue checks` |
| `phase40_packets_information_sonnet.py` | 0 | 27 | `KEY TOTAL_EXACT = 294869` |

The working tree was clean after the runs (`git status` empty): the scripts write nothing into the repository.

**Independent checks that are not in any Wave I verifier** (all with exact rationals or plain series, standard library only):

1. W1-J-Astra Theorem 4 replay to 200,000 bits (§1.4.3).
2. The displayed Adegoke identity of W1-K M1 evaluated by series: right-hand side 0.9869604401089352 against π² = 9.869604401089358 (so the factor is exactly 10); with 144/5, 144/5, 48/5: 9.869604401089354 (§1.4.4).
3. Consistency of "285/10³²" with "2.85 × 10⁻³⁰" (arithmetic) and of the K3 degrees with the range of ST-31 (a registry lookup).

### 5.2 Drafts of §6 and §7 against the real validators

The drafts were appended to **a copy of the repository outside the worktree** (no `.git`, no `.lake`), with `record_count` raised from 104 to 116, and the repository's own checkers were run on the copy:

* `python3 scripts/portal.py build` then `python3 scripts/portal.py check`: **"Portal verified: 423 registered results, 300 Markdown files, links, anchors, identifiers, topics and figures."** The 423 results include the sixteen drafted entries `GF-228`–`GF-243`.
* `python -B scripts/phase29_constraint_synthesis.py`: **exit 0, 10,721 exact assertions, 0 floats, 0 failures**, including the barrier-atlas validation of `BA-105`–`BA-116` (sequential identifiers, unique names, enums, resolvable registry/benchmark identifiers, existing source files, every category at least five records).
* A separate `tomllib` script checks the two draft files: sequential identifiers (`GF-228`…`GF-243`, `BA-105`…`BA-116`), no collision with the 227 existing results or 104 existing barriers, the registry field set (`id`, `title`, `topic`, `status`, `statement`, `scope`, `proof`, optional `inputs`, `computation`, `supersedes`, `related`; no `lean`, no `principal`), the topic and status enums, the fourteen barrier fields, existence of every `proof`, `computation` and `sources` path, and resolution of every `related`, `supersedes`, `registry_ids` and `benchmarks` identifier including the drafted identifiers. Result: **no errors**. No forbidden README-style TeX (`\operatorname`, `\substack`, `\text`, dollar signs) occurs in any `statement` or `scope`.

These checks show that the drafts are schema-compliant; they say nothing about the truth of the statements.

### 5.3 Reserved identifiers (no TOML; nothing to state honestly yet)

| Slot | Reserved ID | Contents when it arrives | Gate |
|---|---|---|---|
| `W2-Lean` | `GF-244` and `BA-117` | Any Wave I statement promoted to `lean` or `lean+paper` in Wave II: candidates are the far-regime product argument of the CR-07 block theorem (§1.2), the up-closed Hall region (BA-113), the quadratic partition construction (GF-232) and the exact base-16 price table of GF-231 | A kernel-checked declaration listed in `docs/data/declarations.json`; `lake build` and `leanchecker` on Hail |
| `W2-Utility` | `GF-245` and `BA-118` | Representation-synthesis toolbox extensions: Pareto table of (rate, scaled depth, height, bands removed) for ln 2 (§1.5.5), exact residue test for the order-two π² fibre once repaired, free-end cost table for signed prices | Tests in `scripts/test_representation_synthesis.py` style; Hail replay |
| `W3-Exploitation` | `GF-246` and `BA-119` | Wave III exploitation of the combinations of §1.5 (joint-law question for κ; bases 4 and 8 for *E*₊(8); repaired M1) | Independent audit of each theorem; Hail replay |

## 6. Draft registry entries `GF-228`–`GF-243` (TOML-ready; not applied)

Format: [docs/registry/SCHEMA.md](../../docs/registry/SCHEMA.md). Each block uses the keys `id`, `title`, `topic`, `status`, `statement`, `scope`, `proof`, `inputs`, `computation`, `related` (and `supersedes` for `GF-230` and `GF-232`); none has `lean` (no Wave I result has a new Lean declaration) and none sets `principal`. Every status is `paper`. Each `scope` carries the evidence labels, the open questions and the sentence "Cross-provider AI review is not independent human peer review." Not applied: `docs/registry/GF.toml` is untouched.

Notes on specific drafts: `GF-236` records, rather than resolves, the Astra/Sonnet difference on the CR-07 blocks; `GF-238` records the sign convention and the independent finite replay; `GF-241` states the K3 redundancy with ST-31; `GF-242` records the Li hypothesis concern; `GF-243` records the Adegoke coefficient error and withholds the M1 conclusion.

```toml
[[result]]
id = "GF-228"
title = "Critical squarefree E*(2): upper discrepancy 0.998693979, recovery width 746,060 and bounded-gap word frequencies"
topic = "discrepancy"
status = "paper"
statement = "For the binary expansion of *E*\\*(2) = Σ μ(*n*)²/(2^*n* − 1), the upper extreme discrepancy of the doubling orbit satisfies *D*⁺ ≤ 0.998693979. Carry recovery by a window of width *W* = 746,060 has upper mean error at most 0.005738176, improving the width 100,611,128 and the error 0.006497973595 of GF-222. The combined lower frequency of the words 10^*g*1 with 1 ≤ *g* < 20,000 is at least 0.000003818, and every carry-mean cluster value lies in [0.007085288, 0.999946185]. The deductions use exact transport of vectors of physical prime-mark counts (mark moments in an intermediate band, boundary-flux cancellation for weighted adjacent columns) and a high-moment trimming of the sieve budget."
scope = "Paper proof for the transport, trimming and dynamical deductions; every numerical inequality is a Finite certificate of the standalone exact verifier; Mertens estimates are External input. Bounds are in upper or lower prefix limit as stated. The sign of the carry mean relative to 1/2 is not decided, and no individual multi-one word frequency is established. No Lean theorem; cross-provider AI review is not independent human peer review."
proof = ["notes/phase40/w1-critical-squarefree-astra.md"]
inputs = ["Mertens theorems on prime reciprocal sums and logarithmically weighted prime sums."]
computation = ["scripts/phase40_critical_squarefree_astra.py"]
related = ["GF-222", "GF-186", "GF-189", "GF-210"]

[[result]]
id = "GF-229"
title = "Critical squarefree carry: exact one-sided dual, dither barrier, recovery sandwich and discrepancy ceiling"
topic = "discrepancy"
status = "paper"
statement = "For stationary integer processes in the class of carry-recurrence laws with mean raw load one (which contains every cluster law of *E*\\*(2)), the best one-sided minorant of the carry in terms of a window of raw counts is the floor function *F*_*w*, and the stationary linear program over laws with a given width-*w* marginal is exact on bounded support. Under the proved one-column constraint the sharp optimum for the carry mean κ is only the interval [P(*A* = 0)/2, 1]. Every dither-convolution law *A* = *B* + *Y*, with *B* fair bits independent of an arbitrary stationary *Y* of mean 1/2, has κ = 1/2, so no dual or LP built from moment, marginal, pairwise or cylinder constraints can force κ > 1/2. The recovery error is sandwiched between two zero-run functions, so the recovery width of order 10⁸ is not an artefact of the identity. Finite-word arc counts are concave in the window length, which places the certified multi-scale discrepancy gap within a factor 1.1060 of the ceiling of the single-input class."
scope = "Statements about κ are statements about laws in the stationary class, not about *E*\\*(2); iid, hidden-Markov and LP-extremal laws are barriers, not facts about the constant. Paper proof for the lemmas and theorems; every printed number is a Finite certificate of the exact verifier. No Poisson-type law is claimed for *E*\\*(2). The sign of κ − 1/2 and each individual multi-one word remain open. No Lean theorem; cross-provider AI review is not independent human peer review."
proof = ["notes/phase40/w1-critical-squarefree-sonnet.md"]
inputs = ["GF-222 and GF-186 comparison, recovery identity and mixed-word floors as cited hypotheses."]
computation = ["scripts/phase40_critical_squarefree_sonnet.py"]
related = ["GF-222", "GF-228", "GF-186", "GF-189"]

[[result]]
id = "GF-230"
title = "Ordinary Lambert series: marked carry packing, one-sided arcs and stationary witnesses for the milestones"
topic = "discrepancy"
status = "paper"
statement = "For *E*(2^*k*) = Σ (2^(*kn*) − 1)⁻¹, packing several visible bits per nominal source and charging displacement against the cheapest collision-free row gives the binary upper discrepancy ceilings *D*⁺(*E*(4)) ≤ 0.873994321622952, *D*⁺(*E*(8)) ≤ 0.815649906271320 and *D*⁺(*E*(16)) ≤ 0.797087898843704, together with an upper carry mean of *E*(4) at most 0.645869080406. Stationary rows consistent with the exact raw mean, the nonnegative carry identity, the published occupancy floors and the new carry credits attain anchored excess 0.864503525505, 0.800348484483 and 0.776965051054, so the milestones 0.85, 0.80 and 0.75 cannot be reached from these inputs alone. Any bounded-window law is matched exactly by a countable mixture of periodic joint rows with entropy rate zero, so fixed-window information cannot give positive finite-state dimension."
scope = "Paper proof for the packing, carry-credit, arc and entropy deductions; Finite certificate for every printed number and witness; the threshold tests are Conditional. The three discrepancy milestones, binary simple normality of *E*(4) and positive lower finite-state dimension of the ordinary family remain Open. External inputs: GF-136 arithmetic comparisons, GF-36 popcount mean, the sliding-block entropy characterization. No Lean theorem; cross-provider AI review is not independent human peer review."
proof = ["notes/phase40/w1-ordinary-lambert-sol.md"]
inputs = ["GF-136 Gaussian atom comparison and CRT proof.", "GF-36 popcount mean 1.339103 ≤ *C* ≤ 1.339116.", "Block-entropy characterization of finite-state dimension (Bourke–Hitchcock–Vinodchandran 2005; Kozachinskiy–Shen)."]
computation = ["scripts/phase40_ordinary_lambert_sol.py"]
supersedes = ["GF-223"]
related = ["GF-223", "GF-136", "GF-189", "GF-210"]

[[result]]
id = "GF-231"
title = "Ordinary signed Lambert E₊(8) is simply nonnormal in base 16 by sign-dependent prices"
topic = "discrepancy"
status = "paper"
statement = "Every prefix-limit base-16 digit distribution of *E*₊(8) = Σ (8^*n* + 1)⁻¹ has total variation distance from the uniform distribution at least 18053127520463640709457/(2·10²³) > 0.009026563, so *E*₊(8) is simply nonnormal in every base 2^ℓ with ℓ ≥ 4. The proof gives the two signed source populations different periodic prices and adds a telescoping difference of endpoint borrow potentials, so that the mean cost per hexadecimal digit is at most 2.026393745 < 33/16. The full symmetric weight cone is optimized exactly in bases 2, 4 and 8, opposite signs in the same and adjacent columns are tracked, and binary bounds are derived through the nonnegative companion."
scope = "Paper proof with Finite certificate for the exact cost table and collision estimates; the symmetric normalization and two-state path enumeration are Lean-supported paper proof inputs, the asymmetric transfer has no new Lean formalization. Halász, Mertens and the one-source prime-factor law are External input. Bases 4 and 8 for *E*₊(8) and the limiting signed digit frequencies are Open. Cross-provider AI review is not independent human peer review."
proof = ["notes/phase40/w1-signed-lambert-astra.md"]
inputs = ["Halász mean-value theorem for the phase law of the least bit.", "Mertens estimates."]
computation = ["scripts/phase40_signed_lambert_astra.py"]
related = ["GF-209", "GF-188", "GF-176", "GF-143"]

[[result]]
id = "GF-232"
title = "Quadratic deadline M_N ≤ 16N² for positive dyadic partitions of the logarithm series and the Mersenne-ray barrier"
topic = "certificates"
status = "paper"
statement = "Partition the terms *a*_*n* = 1/(*n*2^*n*), each used once, into finite sets with dyadic sums. There is a single positive partition whose deadline *M*_*N* (the largest index in any set meeting [1, *N*]) satisfies *M*_*N* ≤ 4(2^⌈log₂ *N*⌉)² ≤ 16*N*². The construction completes, for every dyadic stage *X*, the set of all unused indices through *X* by indices in (*X*², 4*X*²], processing odd primes and depths in decreasing order with unit subset sums in ℤ/*p*. This uses no multiplicative-order estimate and no external subset-sum theorem, and it implies the subexponential bound of GF-221. For ray-only partitions the barrier is quadratic: for *d* = 2^*k* − 1 every nonempty finite dyadic group drawn from *d*, 2*d*, 4*d*, … has at least *k* indices, so *M*_*d* ≥ *d*(*d* + 1)/2."
scope = "Paper proof; no Lean theorem. The bound concerns chronological indices; the binary denominator exponent of a group can exceed its largest index. The optimal unrestricted deadline lies between (1 − o(1)) *N* log₂ *N* and 16*N*² and is Open. The older GF-221 proof used Theorem 1.6 of DeVos–Goddyn–Mohar–Šámal as External input; the new construction does not. Cross-provider AI review is not independent human peer review."
proof = ["notes/phase40/w1-packets-partitions-astra.md"]
inputs = ["None for the quadratic bound; DeVos–Goddyn–Mohar–Šámal (Acta Arith. 129, 2007) only for the comparison with GF-221."]
computation = ["scripts/phase40_packets_partitions_astra.py"]
supersedes = ["GF-221"]
related = ["GF-221", "GF-204", "GF-220", "GF-219"]

[[result]]
id = "GF-233"
title = "Packet defect calculus, cyclotomic resets with explicit finite-state dimension bounds and barriers for classical tails"
topic = "resonance"
status = "paper"
statement = "Every packet series splits as *z* = Σ *N*_*l* *b*^(−*E*_*l*) + Σ δ_*l* *b*^(−*E*_*l*) with an exact phase recursion; transient *b*-adic and persistent coprime defects are separated, and every real is a defect series. A cyclotomic reset criterion for the rays *T*_*m* (some *u* with Φ_*d* dividing *P*_*u*) gives bounded-denominator packets with an explicit dimension bound; for *b* = 2 and *p* = 3, 1/3 ≤ dim_FS ≤ 1/2 and 3/5 ≤ Dim_FS ≤ 3/4 for *T*₁ + 2*T*₂, and dim_FS ≤ 1/4, Dim_FS ≤ 1/2 for *T*₁ + (2/3)*T*₂ and 3*T*₁ + 2*T*₂. For the classical tail Σ 1/(*n* *b*^*n*) no consecutive block admits a positional reset, the phase denominator grows like exp(*N*) (modulo the prime number theorem) and delay-lattice coverage is at most *A*(log_*b*(*AN*) + 1)."
scope = "Paper proof, with Finite certificates for the cited ranges and the prime number theorem as External input for the denominator law. Whether a classical remainder reaches Dim_FS < 1 by approximate resets is Open. No Lean theorem; cross-provider AI review is not independent human peer review."
proof = ["notes/phase40/w1-packets-information-sonnet.md"]
inputs = ["CR-01 cyclotomic classification, lifting the exponent, Bertrand's postulate, the prime number theorem."]
computation = ["scripts/phase40_packets_information_sonnet.py"]
related = ["CR-01", "GF-216", "GF-217", "GF-218", "GF-219", "GF-220"]

[[result]]
id = "GF-234"
title = "Hall polymatroid as an inverse selection principle, direction obstruction and joint dimension of the first two rays"
topic = "resonance"
status = "paper"
statement = "The Hall inequalities of GF-217 define an up-closed region of [0, 1]^*m*, hence no inequality of the form Dim *y*_*i* ≤ *c* follows from them; the deficit function is a normalized monotone submodular function and the maximum of any weighted deficit is attained greedily. A rank form of CR-01 gives joint normality of ray tuples whenever the number of rays does not exceed φ(*d*). For *b* = 2 and *p* = 3 the pair (*T*₁, *T*₂) of normal rays has joint dimension dim_J between 1 and 5/4, with mutual information rate at least 1/2. Three reals of dimension 1/2 with pairwise normal differences exceed the information budget of a normal difference pair, and a multiscale counting barrier is recorded as a combinatorial relation only."
scope = "Paper proof from CR-01 and the Weyl criterion, with Finite certificates; no claim that any classical constant is normal. Completeness of the metric space (ℝ/*D*_*b*, *d*_*b*) and a non-tiling triple of dimension-1/2 reals are Open. No Lean theorem; cross-provider AI review is not independent human peer review."
proof = ["notes/phase40/w1-packets-information-sonnet.md"]
inputs = ["Weyl equidistribution criterion for tuples."]
computation = ["scripts/phase40_packets_information_sonnet.py"]
related = ["GF-217", "GF-218", "CR-01", "GF-216"]

[[result]]
id = "GF-235"
title = "Multicutoff logarithm identities: exact rate law, Pareto frontier, radix classification and zero-depth barrier"
topic = "classical"
status = "paper"
statement = "For a shifted precision-certified prefix of a logarithm identity with a different cutoff at each node, the per-prime band law *p*·*S*_*N* ≡ *R*(*p*/*N*) (mod *p*) gives the exact rate ρ̂ in nats per precision bit, and exceptional denominator primes are accounted exactly. If ln 2 is a finite rational combination of ln(1 − *b*^(−*u*)) then *b* = 2 (a single rational line containing the Taylor and CC-01 identities) or *b* = 3 with (*c*₁, *c*₂) = (−2, 1). For dyadic nodes with zero scaled depth the rate satisfies ρ̂ ≥ 1/2, with equality exactly for CC-01, and ρ̂ ≥ 7/12 for every other point of the line. For balanced S-unit identities, driving the rate to ε costs scaled depth at least of order ε·exp(1/(*C*ε)) by Baker–Wüstholz type bounds, so the frontier is a Pareto curve. On rational schedules the exact local limsups detect cancellation between cutoffs."
scope = "Paper proof, Lean-supported paper proof for the common-cutoff Fermat reduction, Finite certificates for the exhaustive searches (S = {3}, {3, 5}), External input: Zsigmondy and Baker–Wüstholz/Matveev. Normality or nonnormality of ln 2 and a strict intrinsic discrepancy bound for ln 2 are Open; the diagonal obstruction shows native ternary normality of ln 2 is equivalent to cancellation on diagonal heads at every fixed harmonic. Cross-provider AI review is not independent human peer review."
proof = ["notes/phase40/w1-joint-log-rays-astra.md", "notes/phase40/w1-joint-log-rays-sonnet.md"]
inputs = ["Zsigmondy's theorem.", "Baker–Wüstholz and Matveev bounds for linear forms in logarithms."]
computation = ["scripts/phase40_joint_log_rays_astra.py", "scripts/phase40_joint_log_rays_sonnet.py"]
related = ["GF-215", "GF-216", "GF-225", "CR-01"]

[[result]]
id = "GF-236"
title = "Every nonempty consecutive CR-07 block is normal; protected-prime ordered heads of ln 2 and weighted rays in commensurable radices"
topic = "resonance"
status = "paper"
statement = "For every odd prime *p* not dividing the radix *b* and integers *K* ≥ 0, *L* ≥ 1, every nonempty set of integers in (*K*, *K* + *L*] with the multiples of *p* removed has a prime *q* ≠ *p* at which *v*_*q* has a unique maximum, so the ray combination with coefficients 1/*m* over such a block is normal in base *b* by the unique-minimum criterion of CR-01. In particular every nonempty CR-07 block at *b* = 2, *p* = 3 is normal, as is every nonempty consecutive block of the odd 5-free representatives with coefficients 2/*m* in base 3, including intervals arbitrarily short relative to their position. Independently, for every prime *p* ≥ 5 and every *K* ≥ 58 the ordered head *F*_*K*^(*p*) = Σ *w*(*m*) *T*_*m*^(*p*) of ln 2 (weights *w*(*m*) = 4[2 | *m*] + 3[3 | *m*] − 6[6 | *m*] on the *p*-free indices *m* ≤ *K*) is normal in base 2, and the only heads *K* ≤ 57 without a unique-minimum witness are *K* in {4, 5, 9, 10, 11, 16, 17, 33}. For weights that are signed reciprocals of powers of a common integer *g* and observation base *g*^*a*, there is a complete normality test: a scalar is base-*b* normal if and only if on every cell at least one local coefficient is nonzero."
scope = "Lean-supported paper proof (through the unique-minimum theorem of CR-01) with finite certificates (0 ≤ *K* < 400000 for the blocks; 4,785 and 103,703 residual checks; an exhaustive scan of *K* ≤ 57 over 20 primes) and External input from Dusart's prime-gap bound for *x* ≥ 396738 (arXiv preprint version, Prop. 6.8) and Nagura's theorem. The two Wave I treatments overlap but differ in emphasis: the Sylvester–Schur-with-multiples-removed reduction is exact in the second, while the first proves the unrestricted block statement. Normality of ln 2 itself is not decided. Cross-provider AI review is not independent human peer review."
proof = ["notes/phase40/w1-joint-log-rays-astra.md", "notes/phase40/w1-joint-log-rays-sonnet.md"]
inputs = ["Dusart, explicit prime gaps (arXiv:1002.0442), Prop. 6.8.", "Nagura 1952, primes between *x* and 6*x*/5 for *x* ≥ 25.", "Sylvester–Schur theorem (Erdős 1934).", "Vandehey, Korobov-type exponential sums (arXiv:1606.07911) for the weighted-ray Weyl sums."]
computation = ["scripts/phase40_joint_log_rays_astra.py", "scripts/phase40_joint_log_rays_sonnet.py"]
related = ["CR-01", "CR-07", "GF-216", "GF-153", "GF-235"]

[[result]]
id = "GF-237"
title = "Euler squares across all radices and a limit on approximate-coefficient arguments for lacunary Euler powers"
topic = "discrepancy"
status = "paper"
statement = "Fix *L* ≥ 1. Outside a set of *o*(*N*) starts, simultaneously for every integer *b* ≥ 2, the next *L* digits of *E*_*b*² are 0^*L* when the local sign is +1 and (*b* − 1)^*L* when it is −1. A two-prime test using only unsigned gaps suffices, conditionally, for binary simple normality of the Euler square. Conversely, for *b* ≥ 2 and *r* in {2, 4, 6, 8}, any prescribed digit law is attained by a coefficient sequence within a diverging allowance *M*(*n*) → ∞ of the true coefficients of *E*(*q*)^*r*, and for the dense supports of *E*²⁴ and θ₃⁴ this can be done while keeping the coefficients exact outside a set of density zero, whereas bounded errors on a density-zero set preserve all weak subsequential orbit laws."
scope = "Paper proof; the two-prime application is Conditional. The result is a limitation on methods that use only approximate coefficient data and does not decide the digits of any actual series. Inputs: Serre (1985) positive lower density for the nonzero coefficients of Δ and the Matomäki–Radziwiłł short-interval gap moment (arXiv:2007.04290, preprint when cited). No Lean theorem; cross-provider AI review is not independent human peer review."
proof = ["notes/phase40/w1-euler-modular-astra.md"]
inputs = ["Serre, Glasgow Math. J. 27 (1985) 203–221, Theorem 2(iv).", "Matomäki–Radziwiłł, Multiplicative functions in short intervals, Corollary 1.2(ii)."]
computation = ["scripts/phase40_euler_modular_astra.py"]
related = ["GF-04", "GF-27", "GF-43", "GF-53", "GF-196"]

[[result]]
id = "GF-238"
title = "Exact binary laws for D(E³)(1/2)/d with d = 5, 7, 9 and orbit laws of θ₃(1/b)²/8"
topic = "discrepancy"
status = "paper"
statement = "Let *Y*_*d* = *D*(*E*³)(1/2)/*d*, where *D* = *q* d/d*q* and *E*(*q*) = Π(1 − *q*^*n*). The limiting binary one-frequency of the fractional part is 21/40 for *d* = 5, 1/2 for *d* = 7 and 7/12 for *d* = 9, with limiting extreme interval discrepancies 1/4, 1/7 and 1/2 respectively. In particular *Y*₇ is simply normal in binary with two-bit word frequencies (3, 4, 4, 3)/14 and the word 0001 has limiting frequency zero. For every odd *b* ≥ 3 the orbit of *Z*_*b* = θ₃(1/*b*)²/8 under *x* ↦ *bx* mod 1 is asymptotically uniform on {1, 5}/8 for *b* ≡ 1 (mod 4) and on {1, 3, 5, 7}/8 for *b* ≡ 3 (mod 4), with extreme discrepancy tending to 1/2 and 1/4; none of these values is simply normal in its native radix."
scope = "Paper proof via the residue automaton of Jacobi's identity; the displayed value *D*(*E*³)(1/2) is negative (≈ −0.19827) and the frequencies refer to the fractional part of the negative quotient. A Wave II independent exact-rational replay to 200,000 bits gave one-frequencies 0.5235, 0.501 and 0.5778 for the three values of *d*, two-bit frequencies (0.217, 0.282, 0.282, 0.219) for *d* = 7 and a 0001 frequency of 0.0053, consistent with the asymptotic statements within the slow *O*(log *N*/√*N*) convergence; a finite replay is not a proof. No Lean theorem; cross-provider AI review is not independent human peer review."
proof = ["notes/phase40/w1-euler-modular-astra.md"]
inputs = ["Jacobi's identity for Π(1 − *q*^*n*)³."]
computation = ["scripts/phase40_euler_modular_astra.py"]
related = ["GF-16", "GF-17", "GF-20", "GF-04", "GF-53"]

[[result]]
id = "GF-239"
title = "Euler square obstruction anatomy, Serre-list support structure, sharper isolation thresholds and weight-one prime subseries"
topic = "discrepancy"
status = "paper"
statement = "The constant *c*\\* = 0.1148… of the frequency bound for the words 0^*L* and (*b* − 1)^*L* in the digits of *E*_2² splits exactly as the level-of-distribution factor 2^(3/4) times a dimension-3/4 β-sieve factor in [1.294, 1.295], with *K*\\* = 1/(4*c*\\*) between 2.17722061861 and 2.17722061865; successor-sieve inputs and left-endpoint signs are blind to the first-order limit 1/(4*K*), and an exact window identity places Bonferroni-type bounds in the barrier class. For Serre's list *r* in {2, 4, 6, 8, 10, 14, 26} the support of *E*^*r* is catalogued by exact integer expansions through *q*²⁰⁰⁰ (*E*²⁶ is a sum of two CM components with accidental zeros). The isolation constant for CM prime subseries improves from *C*₀ = 64 (GF-53) to 32 (tier T1, no new input), 16 (tier T2, restricted polynomial Selberg sieve) and 8 (tier T3, Bombieri–Vinogradov in progressions with the Bombieri–Davenport sieve); correspondingly the least stretches for which at most one of *E*(2^(−*k*))^*r* and its composite-index complement lies in *K*₂ (*r* = 4, 6, 8) drop from 277, 370, 416 to 139, 185, 208 (T1), 70, 93, 104 (T2) and 35, 47, 52 (T3). The weight-one prime subseries of η(12τ)² has digit frequencies in [1/16, 15/16]."
scope = "Paper proof for Prop. 2.1(i), Thms 3.1, 6.1, 8.1, Lemma 6.2 and Cor. 6.4, given the External inputs (tier T1 uses none beyond GF-53; T2 and T3 need the extra sieve inputs named above) Serre 1985, Martin 1996, Murty–Petersen 2013, Matomäki–Radziwiłł (preprint), Iwaniec 1980, Bombieri–Davenport 1966 and Selberg sieve constants; Finite certificate for every table; Conditional for the level-θ gains. Simple normality and disjunctivity of *E*_2² and every digit law of *E*^*r* for *r* ≥ 4 on the full value remain Open. No Lean theorem; cross-provider AI review is not independent human peer review."
proof = ["notes/phase40/w1-euler-modular-sonnet.md"]
inputs = ["Serre, Glasgow Math. J. 27 (1985) 203–221.", "Iwaniec, Acta Arith. 36 (1980) 171–202.", "Bombieri and Davenport, Proc. Roy. Soc. London A 293 (1966).", "Matomäki–Radziwiłł (arXiv:2007.04290)."]
computation = ["scripts/phase40_euler_modular_sonnet.py"]
related = ["GF-29", "GF-43", "GF-53", "GF-74", "GF-196", "GF-237"]

[[result]]
id = "GF-240"
title = "Arbitrarily many off-radix primes in sparse cyclotomic sums and the sharp coefficient threshold K_*(b, p)"
topic = "resonance"
status = "paper"
statement = "For distinct primes *p*₁, …, *p*_*r* not dividing *b* (including 2 when *b* is odd), with bounded integer weights on distinct *p*-free multiples of ord_*p*(*b*) and *N*^(*o*(1)) seeds per prime, let *Z*_*N* be the proportion of cuts at which every prime coordinate lies in its resonance set. Every fixed word *w* then has frequency (1 − *Z*_*N*) *b*^(−|*w*|) + *Z*_*N* ν[*w*] + *o*(1), with the extreme discrepancy *Z*_*N* *D*(ν) + *o*(1), where ν is the radix-cycle law of the rational shift. In the dense family *a*_*k* = Σ *p*^(−*j*) *B*^(−*kp*^*j*) with *B* = *b*^ord_*p*(*b*), the achievement set with integer coefficients in {0, …, *K*} is the full convex hull exactly for *K* ≥ *K*_*_(*b*, *p*), where *K*_*_ = *B*(*B* − 1) + 1 for odd *p* and *K*_*_ = *B*² + (*B* − 1)/2 for *p* = 2; a computable coefficient rule then realizes every computable equal finite-state dimension in the dense ray representation."
scope = "Lean-supported paper proof for the sparse law (kernel-checked fixed-support orbit estimate), Paper proof for the threshold and the computable construction; the case *b* = 2, *p* = 3 recovers the threshold 13 of GF-226. Does not decide any classical constant. Cross-provider AI review is not independent human peer review."
proof = ["notes/phase40/w1-cyclotomic-classical-sol.md"]
inputs = ["GF-225 and GF-226."]
computation = ["scripts/phase40_cyclotomic_classical_sol.py"]
related = ["GF-225", "GF-226", "GF-211", "GF-190", "GF-177"]

[[result]]
id = "GF-241"
title = "Parameter-two Stoneham degrees by exact dyadic automata and the binary mixed product bound 4/11 + 285/10^32"
topic = "stoneham"
status = "paper"
statement = "For odd *b* and *X* = Σ 2^(−*j*) *b*^(−2^*j*), the dyadic mass *M*_*d* on [1, 2) is certified nonvanishing for *d* = 65, 96 and 129 by an exact finite automaton on the digits of the fractional part (precisions 404, 651 and 917; 198, 259 and 414 leaves). For each certified degree the reduced dyadic denominators grow like *O*(*n*^*d*) on the shells, so the leading denominator does not disappear, and every rational polynomial of exactly that degree in *X* is normal in every odd base. For *x* = α(2, 3)·α(2, 5) the upper extreme discrepancy satisfies *D*⁺(*x*) ≤ 4/11 + 285/10³²."
scope = "Lean-supported paper proof with a finite certificate. The zero-slack question, the equivalence *D*⁺ ≤ 4/11 of ST-35 and a bound on the upper density of integer prefixes, remain Open. Degrees 65 and 96 already lie in the range 3 to 120 of ST-31, so only degree 129 is new beyond ST-31 and ST-33 (a Wave II redundancy check). Cross-provider AI review is not independent human peer review."
proof = ["notes/phase40/w1-cyclotomic-classical-sol.md"]
inputs = ["Phase 16–17 dyadic and mixed Stoneham transfers."]
computation = ["scripts/phase40_cyclotomic_classical_sol.py"]
related = ["ST-31", "ST-32", "ST-33", "ST-35", "GF-226"]

[[result]]
id = "GF-242"
title = "Cap-two logarithmic raw lower bound, reciprocal packet obstruction, weighted cube deficits and all-order fixed-shift signed correlations"
topic = "classical"
status = "paper"
statement = "For every transcendental *y* in a selected cap-two field and every radix *b* ≥ 2, simultaneous raw lower bounds hold up to the quarter horizon. The reciprocal Stoneham packet obeys a strengthened second-half cubic phase obstruction. The weighted cube has exact local counts of triples with prescribed cube sum modulo *p* and a cost for nonzero local deficits. For distinct fixed shifts *h*₀, …, *h*_(*r*−1) and every *r* ≥ 2 the logarithmic average of the signed product tends to zero in the sense of Tao–Teräväinen."
scope = "Paper proof using External input (Li's Fourier decay estimate via GF-126 and GF-179, Gauss and Mertens estimates, Tao–Teräväinen Cor. 1.6). The Wave II audit finds that the cited theorem of Li concerns stationary measures of Zariski-dense random walks, so the transfer to the cap-two measures requires the hypotheses of GF-126 to be re-checked. The all-orders signed correlation transfer needs a quantitative ordinary-mean estimate in growing shift ranges and is Open. Cross-provider AI review is not independent human peer review."
proof = ["notes/phase40/w1-cyclotomic-classical-sol.md"]
inputs = ["Li, Fourier decay, renewal and gap theorems (Ann. Sci. ENS 2022).", "Tao and Teräväinen, odd order cases of the logarithmically averaged Chowla conjecture (Duke 2019), Cor. 1.6."]
computation = ["scripts/phase40_cyclotomic_classical_sol.py"]
related = ["GF-126", "GF-179", "GF-212", "GF-226", "GF-101"]

[[result]]
id = "GF-243"
title = "Classical constant denominators: larger π² fibre, synchronized ten-head law, Gaussian log identities, γ approximants and Padé residues"
topic = "classical"
status = "paper"
statement = "In an expanded order-two fibre of π² two entire native prime bands can be removed and the next band survives; the synchronized ten-head tuple is jointly uniform at each fixed sufficiently large ray cutoff, but uniform-in-head convergence in any tail-compatible regime is impossible for the full ten coordinates. Gaussian rational logarithm identities with simultaneous moment cancellation remove any fixed number of native denominator bands for ln 2, ln 3, ln 10 and arctan(1/2) and give approximations of γ with error O(1/*n*) after canceling arbitrarily many fixed top bands. Radix-coprime Padé residues occur on explicit progressions for e, 1/e and e², and strong periodic approximants to Cahen's constant obey a union of divisibility conditions on the period length."
scope = "Paper proof using External input (Adegoke binary BBP-type identities, Broadhurst BBP formulas for ζ(3), Sondow's integral for γ, Brent–McMillan, Davison–Shallit). The Wave II audit finds that the displayed Adegoke identity in the M1 section carries coefficients 72/25, 72/25, 24/25 that give π²/10; the published identity (5.15) has 144/5, 144/5, 48/5. The elimination of the two bands must be re-derived with the corrected constants before this entry is relied on. No digit law of any classical constant is proved. Cross-provider AI review is not independent human peer review."
proof = ["notes/phase40/w1-cyclotomic-classical-sol.md"]
inputs = ["Adegoke, arXiv:1603.05810 (preprint).", "Broadhurst, arXiv:math/9803067.", "Sondow, Proc. AMS 131 (2003).", "Brent and Johansson, Math. Comp. 84 (2015).", "Davison and Shallit, Monatsh. Math. 111 (1991)."]
computation = ["scripts/phase40_cyclotomic_classical_sol.py"]
related = ["GF-225", "GF-193", "GF-207", "GF-211"]
```

## 7. Draft permanent barriers `BA-105`–`BA-116` (TOML-ready; not applied)

Format: [docs/atlas/BARRIERS_SCHEMA.md](../../docs/atlas/BARRIERS_SCHEMA.md): exactly the fourteen fields, sequential identifiers continuing from `BA-104`, unique names, enum values, existing source files. `docs/atlas/barriers.toml` is untouched; when integrated, `[meta] record_count` becomes 116 (and `status_as_of` should be updated by the Coordinator). The five categories keep at least five records each (they already did). Evidence levels follow the proofs: `Paper proof` throughout except `BA-106` (`Finite certificate`) and `BA-116` (`Lean-supported paper proof`).

```toml
[[barrier]]
id = "BA-105"
name = "Dither-convolution laws realize carry mean 1/2: moment, marginal and cylinder duals cannot force κ > 1/2 for critical squarefree E*(2)"
category = "information_limitation"
registry_ids = ["GF-229", "GF-228"]
expansion_ids = []
benchmarks = ["BF-26"]
target_property = "A strict inequality κ > 1/2 (equivalently an upper binary one-frequency below 1/2) for the carry mean of E*(2) = Σ μ(n)²/(2^n − 1), which would give simple nonnormality with a unit-scale margin."
blocked_mechanism = "Any dual or linear program built from linear constraints (moments, marginals, pairwise, triple or cylinder constraints) on the stationary law of the raw counts A_j and carries c_j of the carry recurrence A_j + c_j = d_j + 2c_(j−1)."
statement = "Let (Y_j) be any stationary process in the nonnegative integers with mean 1/2 and (B_j) iid fair bits independent of Y. Then A_j = B_j + Y_j is a stationary law of the carry-recurrence class with mean raw load 1 whose carry mean is exactly 1/2, whatever the dependence of Y. Consequently every linear family of constraints satisfied by some dither-convolution law admits a feasible law with κ = 1/2, and every proved quantitative constraint of Wave I is also satisfied by laws with κ < 1/2 and κ > 1/2; the exact stationary LP under the proved one-column constraint only gives the interval [P(A = 0)/2, 1]."
witness_or_bound = "The dither theorem (W1-A-Sonnet Theorem 4.1 and Corollary 4.2) with the replayed exact LP on bounded support, the best-minorant statement F_w (Proposition 3.1) and the sharp interval [p_0/2, 1] (Theorem 3.3)."
bypass_conditions = "A unit-scale joint-law input that excludes every dither-convolution law, for example unit-scale lower bounds on every cluster-law cylinder {A_(j+1..j+w) = a} with Σ F_w(a) ℓ_a > 1/2, or the odd-Fourier reflection formula κ − 1/2 = (2/π) Σ over odd k of E sin(2πk{T})/k applied to the actual orbit of 2^j E*(2)."
evidence_level = "Paper proof"
lean_scope = "none (paper proof only; the carry-zero coalescence of FrontierEscape.carry_zero_coalescence is an input to the recovery identity, not to this theorem)"
sources = ["notes/phase40/w1-critical-squarefree-sonnet.md", "scripts/phase40_critical_squarefree_sonnet.py"]

[[barrier]]
id = "BA-106"
name = "Single-input arc ceiling: certified slope per window length bounds the multi-scale discrepancy gap of E*(2) within a factor 1.1060"
category = "proof_mechanism_limitation"
registry_ids = ["GF-229", "GF-228"]
expansion_ids = []
benchmarks = ["BF-26"]
target_property = "A quantitative upper bound D⁺(E*(2); 2) ≤ 1 − 10⁻⁴ by amplifying certified mixed-word floors through wrapping arcs."
blocked_mechanism = "Multi-scale arc amplification that uses as its only certified input the slope θ = δ_H/(H − 1) of the mixed-word floor at one window length H."
statement = "The number of nonconstant windows of length s in a finite binary word is a concave function of s with value 0 at s = 1. A single certified input of slope θ ≈ 1.016 × 10⁻⁶ therefore cannot yield an arc gap larger than the value realized by the periodic word 0^984204 1^984204; the certified gap of Wave I lies within a factor 1.1060 of this ceiling. Reaching D⁺ ≤ 1 − 10⁻⁴ needs a certified slope of at least 0.000006159 at some window length."
witness_or_bound = "Periodic word 0^984204 1^984204 with δ_42620 ≥ 0.043303009819 (W1-A-Sonnet Theorem 5.2) and the exact concavity identity C_s = (n − s + 1) − Σ over runs of (m − s + 1)_+ (Proposition 5.1, replayed on 8188 binary words)."
bypass_conditions = "A second independent source of unit-scale mixed-word information, or an input that is not of the form of a single floor at one window length."
evidence_level = "Finite certificate"
lean_scope = "none (paper proof and exact finite replay only)"
sources = ["notes/phase40/w1-critical-squarefree-sonnet.md", "scripts/phase40_critical_squarefree_sonnet.py"]

[[barrier]]
id = "BA-107"
name = "Stationary rows with all published occupancy and carry floors reach high discrepancy for E(4), E(8), E(16) and match any bounded-window law by periodic mixtures"
category = "information_limitation"
registry_ids = ["GF-230", "GF-223"]
expansion_ids = []
benchmarks = ["BF-26"]
target_property = "Binary upper discrepancy milestones D⁺ < 0.85, 0.80, 0.75 for the ordinary Lambert series E(4), E(8), E(16), carry-mean sign for E(4), and positive lower finite-state dimension of the ordinary family."
blocked_mechanism = "Arguments whose inputs are the exact raw mean in each ergodic component, the nonnegative carry identity with actual floor carries, the Phase 38 and Phase 39 occupancy floors and the weighted carry and immediate floors, or any fixed-window collision law of the raw and carry coordinates."
statement = "For each of the three series there is a stationary row satisfying all those inputs with anchored discrepancy excess 0.864503525505, 0.800348484483 and 0.776965051054 respectively, so none of the three milestones follows from them. The E(4) rows admit carry means on both sides of the critical value (C − 1)/2. Moreover every stationary law on a countable local alphabet is matched in all window laws of a fixed length by a countable mixture of periodic joint rows, whose binary projection has entropy rate zero, so fixed-window information cannot give positive finite-state dimension."
witness_or_bound = "Periods (38, 39), (21, 22), (18, 19) with auxiliary component of weight 10⁻⁵ (W1-B-Sol Section 3) and the circulation decomposition of the overlap graph (Section 4.2)."
bypass_conditions = "Quantitative control of residue collisions of packed raw sums on a positive fraction of cuts at arbitrarily large block lengths, or a joint prime-pair count for the actual weighted column thresholds."
evidence_level = "Paper proof"
lean_scope = "none (paper proof; witnesses are exact finite certificates)"
sources = ["notes/phase40/w1-ordinary-lambert-sol.md", "scripts/phase40_ordinary_lambert_sol.py"]

[[barrier]]
id = "BA-108"
name = "Symmetric termwise prices cannot reach the base-16 threshold for E_+(8); only sign-dependent prices pass"
category = "proof_mechanism_limitation"
registry_ids = ["GF-231", "GF-209"]
expansion_ids = []
benchmarks = ["BF-26"]
target_property = "Simple nonnormality of the ordinary signed Lambert series E_+(8) in base 16."
blocked_mechanism = "Cost arguments in which the two arithmetic source populations (arithmetic sign + at valuation 0 and sign − at valuation at least 2) are charged equal prices for the two signs of a signed digit."
statement = "In base 16 the best symmetric floor minus the true optimal symmetric termwise cost is strictly negative, so a symmetric weight cone does not separate the distribution from uniform. Sign-dependent periodic prices (p, m, h) = ((2, 1, 2, 1), (1, 2, 4, 2), −1) with telescoping borrow potentials lower the mean cost per digit to at most 2.026393745 < 33/16."
witness_or_bound = "Free-end cost table 0, 2, 1, 3, 2, 4, 3, 2, 1, 3, 2, 4, 3, 2, 1, 0 of mean 33/16 against the sign-dependent mean at most 2.026393745; total variation distance at least 0.009026563 (W1-C-Astra Section 1)."
bypass_conditions = "The sign-dependent price method of W1-C-Astra; bases 4 and 8 for E_+(8) remain open for it."
evidence_level = "Paper proof"
lean_scope = "Symmetric normalization and two-state path enumeration are partly kernel-checked in NormalityChecker/FrontierEscape.lean; the asymmetric transfer is paper proof only."
sources = ["notes/phase40/w1-signed-lambert-astra.md", "scripts/phase40_signed_lambert_astra.py"]

[[barrier]]
id = "BA-109"
name = "Mersenne-ray quadratic deadline for ray-only positive dyadic partitions of the logarithm series"
category = "proof_mechanism_limitation"
registry_ids = ["GF-232", "GF-221"]
expansion_ids = []
benchmarks = ["BC-09"]
target_property = "A subquadratic closing index M_N for a positive dyadic partition of Σ 1/(n 2^n) that treats each odd-part ray separately."
blocked_mechanism = "Partitions whose every group consists of indices on a single odd-part ray {d, 2d, 4d, …} (ray-only partitions), as in the GF-221 construction."
statement = "For d = 2^k − 1 with k ≥ 2, every nonempty finite dyadic group drawn from d, 2d, 4d, … has at least k indices. In a ray-only partition this forces M_d ≥ d·2^(k−1) = d(d + 1)/2 along the subsequence d = 2^k − 1."
witness_or_bound = "M_d ≥ d(d + 1)/2 for d = 2^k − 1 (W1-GI-Astra Theorem 2), compared with the cross-ray bound M_N ≤ 16 N² of GF-232 and the universal lower bound (1 − o(1)) N log₂ N."
bypass_conditions = "Cross-ray completion of every dyadic prefix by indices in (X², 4X²] (GF-232), which gives M_N ≤ 16 N²."
evidence_level = "Paper proof"
lean_scope = "none (paper proof only)"
sources = ["notes/phase40/w1-packets-partitions-astra.md", "scripts/phase40_packets_partitions_astra.py"]

[[barrier]]
id = "BA-110"
name = "Zero scaled depth forces rate at least 1/2 for dyadic logarithm identities; only radices 2 and 3 carry a cyclotomic representation of ln 2"
category = "actual_restriction"
registry_ids = ["GF-235", "GF-215"]
expansion_ids = []
benchmarks = ["BF-23", "BC-09"]
target_property = "Rate ρ̂ below 1/2 nat per precision bit for a moment-cancelling logarithm identity of ln 2 at scaled depth δ = 0, and cyclotomic representations of ln 2 in other radices."
blocked_mechanism = "Finite rational identities ln 2 = Σ a_i ln(1 + x_i) with dyadic nodes x_i in ℤ[1/2] and any cutoff schedule of zero scaled depth, and finite combinations of ln(1 − b^(−u)) in a radix b."
statement = "If ln 2 is a finite rational combination of the numbers ln(1 − b^(−u)) then b = 2, with coefficients on a single rational line containing the Taylor and CC-01 identities, or b = 3 with (c_1, c_2) = (−2, 1). For dyadic nodes and δ = 0 the rate satisfies ρ̂ ≥ 1/2, with equality exactly for CC-01, and ρ̂ ≥ 7/12 for every other point of the line. For balanced S-unit identities, ρ̂ = 1/κ_min with κ ≤ C log u by Baker–Wüstholz type bounds, so rate ε costs scaled depth at least ε exp(1/(Cε))."
witness_or_bound = "ρ̂ = Σ over h ≥ 1 with T_h(b′) ≠ 0 of 1/(h(h + 1)), with T_1 = (1 − b′)/2, T_2 = (5 − b′)/8, T_3 = (16 − b′)/24 (W1-EF-Sonnet Theorem E40-3); exhaustive searches for S = {3} and {3, 5}."
bypass_conditions = "Positive scaled depth (the Pareto curve), non-dyadic nodes with other denominator structure, or a different moment-cancellation mechanism."
evidence_level = "Paper proof"
lean_scope = "none (paper proof; Zsigmondy and Baker–Wüstholz as External input)"
sources = ["notes/phase40/w1-joint-log-rays-sonnet.md", "notes/phase40/w1-joint-log-rays-astra.md", "scripts/phase40_joint_log_rays_sonnet.py"]

[[barrier]]
id = "BA-111"
name = "Exponentially weighted rays can fail single-ray normality: base-16 counterexample and growth obstruction for weighted rays"
category = "transfer_counterexample"
registry_ids = ["GF-235", "GF-236"]
expansion_ids = []
benchmarks = ["BF-23"]
target_property = "Transfer of normality from unweighted logarithm rays to rays with exponential weights."
blocked_mechanism = "Applying the unique-minimum criterion of CR-01 to ray-grouped decompositions of nodes x = n/2^u other than ±1/2."
statement = "For b = 16 and u = p = 3 with m = s = 1, every numerator 3^(3^j) clears 3^j in the denominator, and for shifts n up to 3M log_16(16/3) − j² the scaled tail tends uniformly to zero on an interval of positive relative length. The orbit therefore spends positive mass arbitrarily near zero along a subsequence and the weighted ray sum is nonnormal in base 16. In base 2 a node x = n/2^u has weight r^k with r = n/2^(u − 1), and ray-constancy at a prime p ≥ 3 forces n = ±1 and u = 1."
witness_or_bound = "Unconditional base-16 counterexample (W1-EF-Astra Section 5) and ray-constancy criterion |r| = 1 (W1-EF-Sonnet F40-7)."
bypass_conditions = "Weights constant on p-rays for primes p not dividing the radix modulus, as in the cyclotomic alphabet L_u = ln(1 − 2^(−u)) with the classified radix-2 line."
evidence_level = "Paper proof"
lean_scope = "none (paper proof only)"
sources = ["notes/phase40/w1-joint-log-rays-astra.md", "notes/phase40/w1-joint-log-rays-sonnet.md"]

[[barrier]]
id = "BA-112"
name = "Natural classical tails admit no positional packet reset: unbounded phase denominators and delay-lattice coverage"
category = "actual_restriction"
registry_ids = ["GF-233", "GF-219"]
expansion_ids = []
benchmarks = ["BF-23", "BF-24"]
target_property = "Sub-unit finite-state dimension of the classical logarithm tails Σ 1/(n b^n) by exact packet resets."
blocked_mechanism = "The Phase 39 rational packet method, which needs packet sums with integer or bounded-denominator fractional part, applied to consecutive blocks of Σ 1/(n b^n)."
statement = "If a block (K, K′] contains a prime q not dividing b with 2q > K′, then the q-adic valuation of the block sum of 1/(n b^n) is −1; hence the block sum is not b-adic and no bounded multiple of it is an integer. The reduced denominator of the past phase numerator grows so that log₂ of the denominator is asymptotic to N/ln 2 (modulo the prime number theorem), and the number of coefficients 1/m on a delay lattice {a/(D b^k) : a ≤ A} up to N is at most A(log_b(AN/D) + 1)."
witness_or_bound = "No reset in 57,256 blocks (finite check) and exact denominator law checked on 43,258 pairs (W1-GH-Sonnet Theorems 4.1 to 4.3 and Corollary 4.4)."
bypass_conditions = "Approximate resets with a classified defect series (GF-233 defect calculus) or a nonpositional mechanism; natural cyclotomic resets exist for the rays T_m (Theorem 3.1) but not for the classical tails."
evidence_level = "Paper proof"
lean_scope = "none (paper proof; prime number theorem as External input)"
sources = ["notes/phase40/w1-packets-information-sonnet.md", "scripts/phase40_packets_information_sonnet.py"]

[[barrier]]
id = "BA-113"
name = "Hall constraints define an up-closed region: no upper bound on dimension follows from joint-information data"
category = "information_limitation"
registry_ids = ["GF-234", "GF-217"]
expansion_ids = []
benchmarks = ["BF-05"]
target_property = "Upper bounds Dim y_i ≤ c or equalities for the finite-state dimensions of correlated normal heads from Hall-type inequalities."
blocked_mechanism = "The Hall (contrapolymatroid) inequalities Σ over i in V of Dim y_i ≥ ρ_A(V) as an inverse selection principle."
statement = "The set of vectors satisfying all Hall inequalities is up-closed in [0, 1]^m and contains (1, …, 1); raising any coordinate preserves membership. Hence no inequality of the form Dim y_i ≤ c, and no non-normality conclusion, is a consequence of the Hall constraints alone, and the distance d_b(x, N_b) ≥ 1 − dim_FS(x) is a lower bound only."
witness_or_bound = "Proposition 5.4 of W1-GH-Sonnet and its use in Corollary 5.4b: d_b(T_1 + 2T_2, N_2) ≥ 1/2, d_b(3T_1 + 2T_2, N_2) ≥ 3/4, d_b(T_20 + T_28 + T_35, N_2) ≥ 3/10."
bypass_conditions = "An arithmetic input supplying upper bounds, such as the cyclotomic reset of Theorem 3.1 (partial rank bounds dim_J ≤ r − 1 + dim of the reset combination)."
evidence_level = "Paper proof"
lean_scope = "none (paper proof only)"
sources = ["notes/phase40/w1-packets-information-sonnet.md", "scripts/phase40_packets_information_sonnet.py"]

[[barrier]]
id = "BA-114"
name = "Approximate-coefficient limit: diverging coefficient allowances realize any digit law for lacunary Euler powers"
category = "information_limitation"
registry_ids = ["GF-237"]
expansion_ids = []
benchmarks = ["BF-08", "BF-13"]
target_property = "Digit laws of E(q)^r at q = 1/b (r in {2, 4, 6, 8}), E²⁴ and θ₃⁴ from knowledge of the coefficients up to an error."
blocked_mechanism = "Any argument that only uses the coefficient sequence a_n = [q^n] E(q)^r up to an allowance M(n) tending to infinity, with a bound of order a power of log(2 + n) on the support gaps."
statement = "For every prescribed digit law there is a modified coefficient sequence with |a′_n − a_n| ≤ M(n) for any M(n) → ∞ whose value at q = 1/b has that law (Theorem 3 and Corollary 3a of W1-J-Astra). For the dense supports of E²⁴ and θ₃⁴ the coefficients can in addition be kept exact outside a set of density zero. Bounded modifications on a set of density zero preserve all weak subsequential orbit laws."
witness_or_bound = "Padding by 2Q times the sign and block substitution V′ = P + ((U − P) mod Q) with reserved places costing o(N) (W1-J-Astra Section 3); bucketed endpoint selection for the dense case."
bypass_conditions = "Exact coefficient information beyond a bounded allowance, or arithmetic structure of the actual coefficients (Hecke multiplicativity, CM prime subseries)."
evidence_level = "Paper proof"
lean_scope = "none (paper proof only)"
sources = ["notes/phase40/w1-euler-modular-astra.md", "scripts/phase40_euler_modular_astra.py"]

[[barrier]]
id = "BA-115"
name = "Level-of-distribution and sieve barrier for E_2²: first-order frequency constant 1/(4K) with K* = 2^(3/4) times a dimension-3/4 sieve factor, successor inputs blind"
category = "proof_mechanism_limitation"
registry_ids = ["GF-239", "GF-53", "GF-74"]
expansion_ids = []
benchmarks = ["BF-08", "BF-12"]
target_property = "A frequency bound above 0.1148… for the words 0^L and (b − 1)^L in E_b², and simple normality of E_2²."
blocked_mechanism = "Arguments built from the support, sign and gap-moment inputs of the weight-one CM series (sign-selected endpoint measures, successor sieve, Bonferroni-type window bounds)."
statement = "Every such argument gives exactly 1/(4K) with K = K(A, θ); K* = 1/(4c*) lies between 2.17722061861 and 2.17722061865 and factors as the level factor 2^(3/4) (Bombieri–Vinogradov at X^(1/2)) times a sieve factor in [1.294, 1.295]. Successor-sieve inputs and left-endpoint signs are blind to this limit, and the exact pair-gap identity shows Bonferroni bounds lie in the barrier class. A level θ above 0.5600 would give lower frequency above 1/8, θ at least 0.8218 gives 1/6, and 1/5 needs θ above 1 even under Elliott–Halberstam for this sieve."
witness_or_bound = "Exact slack decomposition of c* (W1-J-Sonnet Proposition 2.1 and Table 2), Theorem 3.1 (successor inputs are blind) and Proposition 3.2 (exact window identity)."
bypass_conditions = "A Bombieri–Vinogradov-type estimate for sign-selected endpoint measures at a higher level, or a lower-bound sieve for predecessor correlations."
evidence_level = "Paper proof"
lean_scope = "none (paper proof; sieve inputs are External input)"
sources = ["notes/phase40/w1-euler-modular-sonnet.md", "scripts/phase40_euler_modular_sonnet.py"]

[[barrier]]
id = "BA-116"
name = "Scale constraint on synchronized heads: uniform-in-head convergence is impossible for the full ten π² coordinates"
category = "information_limitation"
registry_ids = ["GF-243", "GF-225"]
expansion_ids = []
benchmarks = ["BC-12"]
target_property = "Transfer of joint uniformity of the synchronized ten-head tuple for π² to the actual constant by a uniform-in-head orbit estimate."
blocked_mechanism = "Estimates that converge uniformly in the heads in a tail-compatible regime for all ten coordinates, on the common ray partition."
statement = "For a nonzero difference d_m of two heads with b^N |d_m| ≤ ε < 1/2, all of its first N orbit points lie in the arc of radius ε about 0, so its discrepancy is at least 1 − 2ε. Hence no estimate that converges uniformly in the heads can hold for the full tuple; a transfer needs estimates on a complement of the forced differences or an explicit treatment of the dependence in the limiting law."
witness_or_bound = "Arc of radius ε about zero tested at length N (W1-KLM-Sol M2), with the order-two rank four of the ten-head tuple."
bypass_conditions = "Projection to the actual constant space that avoids the forced difference coordinates, or a limit law with explicit dependence."
evidence_level = "Lean-supported paper proof"
lean_scope = "Joint uniformity of the synchronized tuple uses the Phase 39 last-pole argument through GF-225 (kernel-checked fixed-support orbit estimate in SmoothOrbit.lean); the scale constraint is a short paper deduction."
sources = ["notes/phase40/w1-cyclotomic-classical-sol.md", "scripts/phase40_cyclotomic_classical_sol.py"]
```

## 8. Open problems exposed by this synthesis (Wave III and beyond)

1. **Carry mean of *E*\*(2).** Which unit-scale, non-dither feature of the arithmetic (a lower bound on one interior cylinder, or the odd-Fourier sums of Prop. 4.4 of W1-A-Sonnet) can separate κ from 1/2? Every moment-type input is blind to it (BA-105).
2. **Recovery width.** Is there a bound for the zero-run-with-positive-carry probability *z*_*h* at some *h* far below 10⁸ (W1-A-Sonnet Theorem 2.2)? Astra's width 746,060 improves the width of GF-222 by a factor of about 135, but Sonnet's sandwich shows that any further reduction needs a bound on *z*_*h* at a smaller *h*, which neither note supplies.
3. **Bases 4 and 8 for ordinary *E*₊(8).** The sign-dependent price method gives a margin of 0.009 in base 16; whether the optimal price vectors give a positive margin at widths 2 and 3 is a finite linear-programming question (§1.5.3).
4. **PAS(*p*) and block normality.** Verify Astra's block theorem independently, then decide whether Sonnet's stronger prime-power form of PAS(*p*) follows (§1.2).
5. **Normality of ln 2.** Equivalent to cancellation on diagonal heads at every fixed harmonic (W1-E-Astra §7). Which estimate on diagonal heads is plausible from the rate/depth frontier (BA-110)?
6. **Optimal positive dyadic deadline.** Between (1 − *o*(1)) *N* log₂ *N* and 16*N*². Is there a cross-ray construction with *M*_*N* = *N*^(1+*o*(1))?
7. **Euler square.** Level of distribution above 0.5600 for sign-selected endpoint measures (BA-115), or a window-emptiness estimate for prime-index windows (the heuristic barrier of W1-J-Sonnet §7).
8. **M1 repair.** Re-derive the π² fibre with the published Adegoke coefficients; decide whether the two eliminated bands survive.
9. **Li hypotheses for cap-two measures.** Does the cap-two measure satisfy the hypotheses of Li's theorem (a stationary measure of a Zariski-dense walk with a quantitative non-stationarity condition), or is GF-126 proved by another route?
10. **Completeness of (ℝ/*D*_*b*, *d*_*b*) and a non-tiling triple of dimension-1/2 reals** (W1-H-Sonnet §5.5; Open there).

## 9. What I did myself, and what this note does not establish

**Did myself.** Read the Wave I and Stage 0 notes; re-ran all eleven verifiers locally (§5.1); recomputed W1-J-Astra Theorem 4 to 200,000 bits with exact rationals; evaluated the displayed Adegoke identity and its published form; checked the K3 degrees against ST-31; audited all 77 benchmark records (§4.4); drafted and validated sixteen registry entries and twelve barriers against the repository's own checkers on a copy of the repository (§5.2); wrote this note.

**Delegated.** Four sub-agents with web access read the primary sources of §2. Their access levels are stated source by source. I did not open the sources myself; where I say "computed here" I mean that I ran a computation, not that I read a primary text.

**Does not establish.** Truth of any Wave I theorem (no proof was verified line by line); the correctness of Astra's block theorem or of any sieve constant (the constants 2^(3/4) × [1.294, 1.295] and the Selberg/Rosser-type function values were not re-derived); any Lean statement; any Hail replay; any statement about publication status or novelty beyond what the cited sources show (negative search results are not proofs of absence); and nothing is a human peer review. **Cross-provider AI review is not independent human peer review.**

**Files.** This note is the only file added. No file under `docs/`, `papers/`, `README.md`, `site/` or `notes/` other than this one is changed; `docs/registry/GF.toml` and `docs/atlas/barriers.toml` are unmodified; `manuscripts-v2.0.0` and every release tag are untouched.
