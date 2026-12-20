# Phase 79 · Package D review (Lambert transfer in Lean)

**Reviewed revision.** Commit `18e009f1cbb06823ee75c2609238f690b045280c`. `git rev-parse HEAD` matched before any edit. Reviewed files: `notes/phase79/Lambert/README.md` (152 lines), `Phase79LambertInterface.lean`, `check.py`, `expected_output.txt`.

**Reviewer.** Claude Sonnet 5.5 (Anthropic) as the Wave 2 cross-provider referee. This is cross-model review. It is not independent human peer review.

**Method.** I rebuilt the claims from the primary sources and not from the README's summary of them:

* Ringer, Hexagon 2612.01141v1. On Hail I fetched the PDF (SHA-256 `06c876ab…1711c`, equal to the README's value), the Hexagon source archive and the pinned Git section. I read Definition 3.1, Lemma 3.2, Propositions 3.3 and 3.4, Lemma 3.5, Theorem 3.6, Lemma 3.7, Theorem 3.8, Corollaries 3.9, 3.10, 3.13–3.16, Remark 3.17, §9 (Corollaries 9.1, 9.2, 9.4) and the abstract. I checked the printed page numbers against the PDF.
* `notes/phase69/lambert/{README.md,LOCK.toml,lean/Five.lean}`, `notes/phase72/Crossing.md` with `crossing.py`, `notes/phase74/Results.md` §6, `docs/benchmarks/open-problems.toml` (EOP-06), `docs/constants/bc-3{7,8,9}.md`, `docs/external-inputs.md`, `docs/data/external-inputs.toml`, `docs/phase79-dispatch.md` §D, `NormalityChecker/{SimpleNormalityKernel,ConstraintSynthesis,LambertDisjunctivity,Phase72Mixture,DigitMassTransfer,ExpansionArchitecture}.lean` and `docs/data/lean-units.toml`.

Evidence of my own, all outside the repository, run on Hail over SSH (never WSL; nothing under `~/wave3b-timing` or `~/phase78-hail` modified; temporary directories under `/tmp/p79D*` removed afterwards):

* `check.py` under `python3 -I -B` and `-I -B -O`.
* The draft compiled with `lake env lean` in `~/phase78-hail`, plus a probe copy with extra `example`s and `#check`s.
* Blob-level comparison of all 385 tracked files under `NormalityChecker/` plus `lean-toolchain`, `lake-manifest.json` and `lakefile.toml`, between Hail's checkout and the assigned SHA.
* `#check @Five.…` for the eight Phase 69 bridge names against the prebuilt objects in `~/p69bridge/out-lean` (read only), plus source diff of the six local files.
* Mutation tests of `check.py`, a rerun of `crossing.py` and a Monte Carlo sanity check of the cell bounds for signed models.

## Verdicts

| Id | Section | Claim | Verdict |
|---|---|---|---|
| D-1 | Source audit | Ringer v1 premise: Theorem 3.6(iii) at period one, Lemma 3.7, Corollary 3.13, page and number map, bridge types, register status | ACCEPT WITH MINOR REVISIONS |
| D-2 | Dependency tables | Six coefficient rows, zero conventions, signs, mark laws δ, `Five.Case` scope, reach to BC-37, BC-38, BC-39, EOP-06 | ACCEPT WITH MINOR REVISIONS |
| D-3 | Lean interface | `complete_blocks`, `remainder_bound`, `overlapping`, `overlapping_of_offsetMass`: type-to-claim match, premise minimality, axioms | ACCEPT WITH MINOR REVISIONS |
| D-4 | Removing an external step | Successive parity conditioning gives atomlessness and full support for all six models | MATHEMATICS ACCEPTED; ATTRIBUTION AND FRAMING NEED CORRECTION |
| D-5 | Negative controls | Omitted offset, changed sign, unsupported progression, finite error versus sampling rate | ACCEPT |
| D-6 | Phase 80 target | Coupling argument, budget 0.0015 < 0.00159613, scope of the proposed estimate | ACCEPT (arithmetic and logic); SCOPE WARNING |
| D-7 | Replay | `check.py` normal and `-O`, Lean replay | ACCEPT |

No finding is a false statement or an inapplicable citation. I found no first faulty implication. Every item is a wording, labelling, attribution or promotion-cleanup correction, except the scope warning in D-6, which the coordinator should reflect in the Phase 80 hand-off.

## D-1 · Ringer premise and source reconstruction

**What I reconstructed.** With *c* = 2, **r** = *k*, **t** = 1 and *S*₀ = {2}, Definition 3.1 is satisfied by all six coefficient sequences. The phase period **t**′ = **t**/gcd(**r**, **t**) is 1. The subcell intensity (the display after Lemma 3.2) is λ = (**t**/**r**)π = π/*k*. This reproduces the README's model: independent Poisson arrivals at (*j*, ρ) with mean Pr(*U* = *u*)/*k*, weight *u*·2^(ρ−*kj*), and the indices *kj* − ρ covering the positive integers once. Theorem 3.6(iii) gives, for each fixed base-*B* word, the natural frequency over 1 ≤ *m* ≤ *X* for real *X* → ∞ in the digits of |α|. At **t**′ = 1 this is the unconditional frequency. The model uses the odd part *U* of the coefficient and absorbs the 2-exponent into the height (ordinary at an odd prime power *p*^*v* contributes the exponent of 2 in *v* + 1). That is exactly what the README's *o*(·) and *W* encode.

**Numbering and pages (checked in the PDF).** Theorem A p. 2; Definition 3.1 p. 10; Lemma 3.2 p. 11; Propositions 3.3 and 3.4 pp. 13–14; Lemma 3.5 and Theorem 3.6 p. 15; Lemma 3.7 p. 16; Corollary 3.9 p. 17; **Corollary** 3.13 and Corollary 3.14 p. 20; Corollary 3.15 p. 21; Theorem E.1 p. 84; Corollaries 9.1 and 9.2 p. 34. The dispatch's "Theorem 3.13" is Corollary 3.13, as the README says. The README's page ranges are consistent with these.

**Hypotheses.** Proposition 3.4 needs κ₀ ≠ 1/2 or the distance hypothesis of E.16(i). With every odd prime active, κ₀ = 1. The README's remark that the density δ < 1 of the coefficient support is a different quantity from prime activity is correct. Corollary 3.13 needs *g* in the class M*_a (Section 2.2): **H**₂(0) ≠ 0, *G*_p ≥ 0 with *G*_p(1) = *a* = 2 and *G*_p(*v*) ≤ 2^*v*, |**H**₂(*v*)| ≤ *C*·2^*v*. All five `Five.Case` rows and CC-69 satisfy this (*v* + 1 ≤ 2^*v*; *f*(*v*) ≤ 2^*v*; |1 − *v*| and 2 are bounded by 2^*v* up to a constant). The README's remark that Corollaries 9.1 and 9.2 give the classification for the ordinary, 2^ω and plus rows directly is accurate (Corollary 9.1 states it for the ordinary and 2^ω sums, Corollary 9.2 for the plus sum). Corollary 9.4 filters the support by *n*, not the divisors of *n*, so it cannot replace Corollary 3.13 for the odd or squarefree-index rows; the README's exclusion is right. Corollary 3.16 is the ordinary Pisot statement only.

**Version and provenance.** The Hexagon record still lists only v1 (148 occurrences of `2612.01141v1`, none of another version; `…/pdf/2612.01141v2` returns 404). `git ls-remote` on the pinned repository returns `c71cbfc0…` for HEAD, equal to LOCK.toml. The Hexagon source member `sections/binary_digit_laws.tex`, the pinned Git blob (fetched from `raw.githubusercontent.com` at the lock commit) and the local clone at `~/p69bridge/upstream` all hash to `ed64c49e…7000`, as stated. The Git PDF in that clone (`f7edce94…`) differs from the Hexagon PDF, as stated. A Crossref bibliographic query returned no entry for the title and author. The bounded status claim ("no journal version") is supported. Neither of these checks re-proves anything analytic, and the README says so.

**Bridge types.** In `~/p69bridge/out-lean`, `Five.named_eq`, `scale`, `atomless`, `named_positiveLaw`, `plus_named_law`, `named_phaseDiagram`, `ordinary_endpoint` and `squarefree_endpoint` have exactly the types the README describes. In particular `named_positiveLaw` is stated for `wordNaturalFrequency (2^k) (Five.named s (2^k)) L v` with `v < (2^k)^L`, and `ordinary_endpoint` and `squarefree_endpoint` pin `natWordFrequencyReal 2 1 … 0` into [50754291/10⁸, 50754579/10⁸] and [5140071734829/10¹³, 5140071734830/10¹³]. The Axiom logs for `Bridge` and `Controls` list only `propext`, `Classical.choice` and `Quot.sound`. The six local sources agree with the committed copies up to final blank lines. The release's `wordAt B r x n = ⌊B^r · fract(B^n x)⌋₊` is definitionally the project's `wordAt` (`shift b x n = Int.fract (b^n x)`). `wordNaturalFrequency … X` counts `Ioc 0 ⌊X⌋₊` and divides by the real *X*; for integer *X* = *M* it differs from the project's `wordFreq` (starts 0 … *M* − 1) by at most 1/*M*. This conversion is on paper only (see D-3).

**Minor corrections.**

1. The register carries a 17 December `checked` date. The README correctly says to retain it. Recording the 20 December recheck is a coordinator decision for the phase close (`check_external_inputs.py --online`).
2. In the five-row evidence column the entries "direct" and "project" are not labels of the evidence guide. Use `Kernel-verified with external imports` or `External input` for the two direct endpoints (Lean statements on the release at the pinned commit) and `Paper proof` with `Finite certificate` for the three others, which is what the Phase 69 table says.

**Remaining obligation.** The aligned premise itself (Theorem 3.6(iii) for the six data, which rests on Proposition 3.4 and Appendix E) is an unrefereed external input. Nothing in this package reduces it.

## D-2 · Dependency table

**Coefficients.** For *m* = 2^*v*·*b* with *b* odd, I recomputed each row from the original sum Σ 1/(*B*^*d* + σ) over the allowed divisors *d* (coefficient of *B*^(−*m*) = Σ_{*d*|*m*, *d* allowed} 1 for σ = −1 and (−1)^(*m*/*d*−1) for σ = +1). The filters and the sign function of the quotient, *s*(*n*) = 1 for odd *n* and −1 for even *n*, are multiplicative on coprime arguments, so the convolution is multiplicative, as stated.

| Row | At 2^*v* | At odd *p*^*j* | Check |
|---|---|---|---|
| ordinary − | *v* + 1 | *j* + 1 | τ at both |
| odd − | 1 | *j* + 1 | odd divisors of 2^*v* is {1} |
| squarefree − | *f*(*v*) | *f*(*j*) | squarefree divisors {1, 2} or {1, *p*} |
| plus | 1 − *v* | *j* + 1 | only the quotient 2^0 is odd; all quotients at odd *p*^*j* are odd |
| squarefree plus | 1, 0, −2 | *f*(*j*) | quotients 2^*v*, 2^(*v*−1) for *d* = 1, 2 |
| CC-69 | +1 at *v* = 0, −1 for *v* ≥ 1 | *f*(*j*) | every odd squarefree divisor of 2^*v b* has the same sign |

These agree with Phase 69 step 2 and `Five.lean` (`G`, `H`) and with the independent loop of `check.py` (below). The plus rows vanish exactly at *v* = 1 (`check.py` asserts both zero patterns and finds 1024 zeros among 1 ≤ *m* ≤ 4096 for each plus row and none elsewhere). The mark law is correct: nonzero marks are the signed odd parts, and δ = Pr(*V*₂ ≠ 1) = 1 − 1/4 = 3/4 for the two plus rows, 1 for the others and for CC-69. The Poisson parity probability (1 − e^(−2δ/*k*))/2 uses only the count of nonzero marks and does not depend on their signs or values.

**CC-69.** The coefficient *g*(*n*) = (−1)^[2|*n*]·2^(ω(*q*)) of Phase 74 §6.1 is the sixth row, and the README's reading of the minus-denominator form (weight +1 on odd squarefree divisors, −2 on even squarefree ones) agrees with Phase 74. The marks are ±1 with probability 1/2 each, and Phase 74's mean λ/2 = 1/(2*k*) for each sign matches. The sign-of-cosine identity 4*p* − 1 = e^(−3λ)(1 − 2*q*_λ), *q*_λ ≤ λ/3 and *p* > 1/4 for λ = 1/*k* ≤ 1 (the lower bound is (1 + e^(−3λ)(1 − 2λ/3))/4 > 1/4 because λ ≤ 1) hold as Phase 74 §6.2 states. The README is right that these data satisfy Definition 3.1 but are outside `Five.Case`. Any Lean transport of the sixth aligned law would need a new case in the release bridge. Nothing here supplies one.

**Reach.** BC-37 and EOP-06 rest on Theorem A and Corollary 3.9 (ones in [0.49245421, 0.49245709], the complement of the abstract's interval); BC-38 rests on CC-51 and the odd CC-52 comparison; BC-39 rests on Corollary 3.15 for the word law and on the separate CC-52 comparison for strict bias, as the README and `bc-39.md` say. The links `open-problems.toml#L170` (the `EOP-06` entry) and `classical-constants.toml#L921` (`BC-37`) hit the right lines. GF-57 supplies the independent disjunctivity statement for all three. No roster edit is implied.

**Minor corrections.**

1. The "scaled truncated sums" check in `check.py` regroups the same geometric terms as the direct expansion. It is a code-path check (different squarefree test, separate filter logic) and not an independent numerical check of the identity. The README's own text lists it among "finite certificates"; that is acceptable but it should say "regrouping check".
2. The statement that the coefficient 2-exponent "is absorbed into the height" would help a reader of the table. A one-line gloss on *e* versus *h*(*n*) = *n* − ⌊κ(*n*)/**r**⌋ (Ringer, display after Definition 3.1) is worth adding.

## D-3 · Lean interface

**Compilation and axioms.** On Hail, `~/.elan/bin/lake env lean` (Lean 4.36.0, commit `611c117b…`) in `~/phase78-hail` compiled the draft with no warnings. `#print axioms` gives `[propext, Classical.choice, Quot.sound]` for all four public theorems. The checkout's HEAD (`525e3394`) differs from the assigned base, but I compared the blob hash of every tracked file under `NormalityChecker/` (385 files) and of `lean-toolchain`, `lake-manifest.json` and `lakefile.toml`. All are identical to the assigned SHA. The README's narrower check (two direct imports, toolchain, manifest) is therefore strengthened to the whole import closure.

**Type-to-claim.**

* `score k L n v w` is the fraction of offsets *r* < *k* with ⌊*w*/2^(*kL*−*r*−*n*)⌋ mod 2^*n* = *v*. My probes (`example`s in a scratch copy) gave 1, 1/2, 1/2, 0 for *w* = 0, 1, 2, 3 at (*k*, *L*, *n*, *v*) = (2, 1, 1, 0) and 1/3 for *w* = `000100` at (3, 2, 2, 1), matching the string reading.
* `complete_blocks` is an equality for every *M*: `wordFreq 2 n x v (k*M) = ∑ w, wordFreq (2^k) L x w.val M * score k L n v w`, under `k - 1 + n ≤ k * L`. It also holds, by direct instantiation, for the degenerate `n = 0` and `k = 0` (both sides are zero or trivially equal). It uses `read_offset`, which is `wordAt_two_pow_eq`, `wordAt_prefix` and `wordAt_suffix` combined with the identity `kL = (r + n) + (kL − (r + n))`. The proof does read ahead of the block for the last offsets, as claimed.
* `remainder_bound` is |`wordFreq 2 n x v (A + R)` − `wordFreq 2 n x v A`| ≤ *R*/(*A* + *R*) for *A* > 0. This is the sharp statement. `overlapping` applies it with *A* = *k*⌊*N*/*k*⌋ and *R* = *N* mod *k* < *k*, so the error is at most *k*/*N*.
* `overlapping` has the explicit premise `AlignedLaw x k L n v p`. The conclusion is the limit ∑ *p*(*w*)·`score`(*w*) of `wordFreq 2 n x v`. It does not follow from any additional hypothesis hidden in the statement: `hk : 0 < k` and `h` are explicit, `p` is an arbitrary real table, and `x` is an arbitrary real.
* `overlapping_of_offsetMass` adds `OffsetMass k L n v p a` (for every *r* < *k*, ∑ *p*(*w*)·[offset *r* reads *v*] = *a*) and concludes the limit *a*. The proof is a finite interchange of two sums, and I find it correct.

**Is `AlignedLaw` the weakest used specialization?** It asks convergence of exactly the aligned cells *w* with `score ≠ 0`, at one length *L* and one *n*, with no positivity, no normalization and no relation among the *p*(*w*). It is strictly weaker than the all-cells statements `Five.named_positiveLaw` supplies, so it is implied by what the bridge delivers. Any weaker premise that is not cellwise (a single weighted convergence of ∑ `wordFreq`·`score`) is the conclusion along multiples of *k* by `complete_blocks`, as the README says. I did not find a tautological restatement: the conclusion adds the passage from aligned to overlapping starts, the `score` bookkeeping and the incomplete-block estimate. I accept "weakest *cellwise* specialization".

**Edge cases, all consistent.**

* *k* = 0: `overlapping` excludes it by `hk`; `complete_blocks` still holds trivially.
* *n* = 0: legal in Lean and harmless (every word is the empty word, `v = 0` has score 1). The README says *n* ≥ 1; say so in the docstring of the promoted module instead of adding a hypothesis.
* *L* = 0: `h` forces *n* = 0 and *k* ≤ 1 (so the table has one cell and every score is trivial).
* *v* ≥ 2^*n*: every score is zero and so is the limit; consistent with `wordAt 2 n x i < 2^n`.
* *w* is a `Fin ((2^k)^L)`, so *w* ≥ *B*^*L* cannot occur, and `score` is only meaningful under `h` because of natural-number subtraction in `k * L - (r + n)`; every theorem carries `h`.
* Negative *x*: the theorems hold for `Int.fract` digits (two's-complement reading), not for the digits of |*x*|. The application uses positive sums only. Ringer's reflection (Lemma 3.5) is not formalized and not needed.

**Cleanup before promotion into `NormalityChecker/Phase79LambertTransfer.lean`.**

1. Rename the module and namespace (`NormalityChecker.Phase79LambertTransfer`), remove the four `#print axioms` lines and put them in the unit audit via `Audit.lean` and `python3 scripts/lean_units.py sync` and `check`.
2. The module imports `NormalityChecker.ConstraintSynthesis` and `NormalityChecker.LambertDisjunctivity`, both in the `NormalityGeneral` unit (`docs/data/lean-units.toml`). The new module must live in `NormalityGeneral`; `NormalitySupplement` does not import that unit, and `NormalityLogSeries` (where `Phase72Mixture` is) cannot import it either. The registry family of the result does not decide the unit. `LambertDisjunctivity` is a very large import used for three small lemmas; accept it for now.
3. Add a docstring to `score` and `OffsetMass` that records the proviso `k - 1 + n ≤ k * L` (truncated subtraction).
4. Consider two small kernel lemmas that remove paper steps the README currently relies on: (i) the index-convention conversion between the release's `wordNaturalFrequency … (M : ℝ)` (starts 1 … *M*, divided by *M*) and `wordFreq … M` (starts 0 … *M* − 1), with the bound 1/*M*; (ii) from `AlignedLaw` hypotheses for all cells to the cellwise one (trivial, but makes the connection to `named_positiveLaw` explicit).
5. `OffsetMass` is only the *conclusion* of the invariance argument. Nothing in Lean ties it to doubling invariance of a measure. The label "invariant-model specialization" for `overlapping_of_offsetMass` therefore overstates the formal content. State it as "overlapping limit from per-offset marginals"; the invariance step (and ergodicity of the progression argument) remains a Paper proof. This is a wording correction and does not affect the verdict.

**Prior art.** The project already has kernel-verified aligned-to-bit transfers for **weighted bit counts**: `popcount_word_identity` and `sum_range_mul_eq` (private, `DigitMassTransfer.lean`) feeding `erdosBorwein_two_pow_not_simplyNormal_pow`, and `tendsto_blockWeight_average` (`ExpansionArchitecture.lean`). Those cover the digit-sum observable on complete blocks. The new part here is the *arbitrary overlapping word* with read-ahead, the exact complete-block identity for every word and offset, and the incomplete-block remainder estimate. The README's prior-art paragraph cites only the paper arguments of Phases 69 and 71; add these two kernel-level precedents for fairness.

## D-4 · The removed external step

**Claim.** Every depth-*n* dyadic cell has mass in [*q*^*n*, (1 − *q*)^*n*], *q* = (1 − e^(−2δ/*k*))/2, for all six models, including the signed ones, by successive parity conditioning.

**Proof check.** Write *T* = ∑_{*i*≤*n*} 2^(−*i*)*S*_*i* + 2^(−*n*)*R*_*n*, with *R*_*n* the rescaled tail, independent of *S*₁, …, *S*_*n*. Then ⌊2^*n*{*T*}⌋ ≡ ∑_{*i*≤*n*} 2^(*n*−*i*)*S*_*i* + *C* (mod 2^*n*) with *C* = ⌊*R*_*n*⌋ an integer, including *C* < 0. Bit *m* (from the right) is the parity of *S*_(*n*−*m*) plus the current carry, and the carry after each step is ⌊(*S*_(*n*−*m*) + carry)/2⌋, a function of earlier variables. Given the σ-field generated by *C* and *S*_*n*, …, *S*_(*n*−*m*+1), the next bit is the parity of an independent *S* shifted by a measurable integer, so each value has conditional probability *q* or 1 − *q*. Since *q* ≤ 1/2, both lie in [*q*, 1 − *q*], and induction gives the two bounds. I tried to break it on the signed cases and it did not fail:

* Zero marks play no role: only the number of nonzero (hence odd) marks matters, Poisson(δ/*k*), whose parity is odd with probability (1 − e^(−2δ/*k*))/2 regardless of the signs.
* CC-69 has no zero marks (δ = 1) and ±1 marks; plus and squarefree-plus have δ = 3/4, and negative marks make *T* and the tails negative, which is handled by floors.
* Independence across columns holds because the arrival counts at distinct (*j*, ρ) are independent and identically distributed (**t** = 1 removes the phase).
* Doubling invariance (*S*₁ ∈ ℤ drops out mod 1) and mixing of every power (doubling is a factor of the one-sided Bernoulli shift of the columns) are correct.

Monte Carlo check (3×10⁶ samples, 70 columns, depths 1–7): CC-69 at *k* = 1, 3, 10 and a signed odd-mark model with δ = 3/4 at *k* = 4 satisfied *q*^*n* ≤ mass ≤ (1 − *q*)^*n* in every cell (after clipping a rounding artefact at *T* ≈ 0⁻ in my script). This is only a sanity check.

**Attribution and framing (minor, must fix).** The README presents this under "Removing an external step". Two corrections:

1. Ringer's Corollary 3.9 (p. 17) proves the same bounds *p*^|*w*| ≤ μ(*I*_*w*) ≤ *q*^|*w*| by "successively integrating the independent columns" for *k* = 1, δ = 1, and Theorem 3.6(ii) with Lemma 3.7 already give atomlessness and full support for all pure data of Definition 3.1, including signed marks and **r** = *k*, δ < 1. The README should call this an independent re-derivation with explicit constants for the six models (and for CC-69, which Ringer does not state), not a removal of a dependency.
2. The logical dependency does not shrink. The chain still needs Theorem 3.6(i) or (iii) for each datum. The README says this in its last sentences ("the remaining external step is…"), and I agree with it. Passing from (i) to natural averages, as the README sketches, is the same kind of bounded-test dyadic summation that Ringer uses for (iii) and Corollary 3.10; it needs scale convergence through all real *Y* (which (i) provides) and a finite dyadic decomposition.

**Verdict.** The mathematics is correct. Replace "removes an external step" by "re-derives atomlessness and full support (Theorem 3.6(ii), Lemma 3.7) without citing them, with explicit cell bounds; Ringer's Corollary 3.9 uses the same method at *k* = 1".

## D-5 · Negative controls

* **Omitted offset.** The control uses the periodic string 0101… at *k* = 2: the stride-2 sample sees only the zero bits (frequency 1) while the full orbit has 1/2. This tests the finite identity. It does not show the control fails for an invariant model, where an omitted offset has the same marginal, as the README notes. Accept.
* **Changed sign.** At *m* = 4 the squarefree-plus coefficient is −2 and at *m* = 2 the odd-squarefree-plus coefficient is −1. I ran mutations of `check.py` on Hail. Each of these changes is caught: sign +2 at *v* ≥ 2 (first mismatch *m* = 4), sign +1 at *v* ≥ 1 in the sixth row (*m* = 2), plus factor *v* − 1 (*m* = 1), dropping the oddness filter in the regrouping check, replacing the alternating sign by +1 (*m* = 2). The README's own assertion (`direct[4][4] == -2 and direct[2][5] == -1`) is a positive check of the true values; the table equality over 1 ≤ *m* ≤ 4096 is what rejects the mutants. Accept; suggest adding one explicit mutation to `check.py` so that the "reject" line is a real rejection test.
* **Unsupported progression.** The shift 1/3 gives phases {1/3, 2/3}; the even stride sees only 1/3 (2^(2*i*) ≡ 1 mod 3). Correct. I also checked the positive statement the README relies on: ergodicity of μ for every power of doubling, plus invariance of every residue-class limit under the *d*th power (telescoping), makes each residue-class limit equal to μ, since an ergodic measure is extreme in the convex set of invariant measures. Accept. The order of 2 modulo 3^*j* is 2·3^(*j*−1) by lifting-the-exponent from 2² − 1 = 3.
* **Finite error versus sampling rate.** A fixed limiting word law is unchanged by any finite prefix. With *H* zeros prepended, the zero-frequency error is 1/2 at *N* = *H*, so no rate follows from qualitative convergence plus exact model knowledge. The argument is correct, and the README rightly adds that it does not exclude an arithmetic rate for the particular number.

## D-6 · Phase 80 quantitative target

**Arithmetic.** The coupling accounting is: mismatch ≤ 1/1000, bad straddling cells ≤ (1 − *q*)^(*D*−*r*−*n*), incomplete block ≤ *R*/*N*. I checked each:

* *k* = 1000, δ = 1, so *q* = (1 − e^(−1/500))/2 ≥ 1/1002 because e^(1/500) ≥ 501/500; thus 1 − *q* ≤ 1001/1002.
* With *D* = 10000, *r* ≤ 999 and *n* ≤ 163 the residual depth is at least 8838; (1001/1002)^8838 ≈ 1.47·10⁻⁴ < 1/4000. `check.py` verifies this with exact rationals.
* *N* ≥ 4·10⁶ gives *R*/*N* ≤ 999/(4·10⁶) < 1/4000.
* Total 1/1000 + 2/4000 = 3/2000 = 0.0015 < 159613/10⁸ = 0.00159613.
* The gap 159613 is the minimum over the five crossings and their predecessors of the distance of the CC-68 enclosures to the thresholds. I replayed `crossing.py` on Hail (both modes, byte-identical output) and the ten enclosures 154–163 agree with `Crossing.md` and with the pairs hard-coded in `check.py`. The binding pair is 0.80 − 0.79840387 at length 162; the next smallest margin is 0.82042313 − 0.80 = 0.0204 at length 163, and all other margins exceed 0.046.

**Logic.** On a good depth-*D* cell the translated word is constant: the boundaries of the translated grid in the aligned coordinate are spaced by 2^(−(*r*+*n*)) and share one origin, the map *y* ↦ ⌊2^*n*{2^*r*(*y* + *c*)}⌋ is right continuous and constant on a half-open depth-*D* cell with no boundary in its interior, and the bad cells are exactly the preimage of **one** depth-(*D* − *r* − *n*) cell under *y* ↦ {2^(*r*+*n*)*y*}. Doubling invariance and the bound (1 − *q*)^depth then give the stated model mass, per residue and offset. Time residues *kj* + *r* cover *kd* consecutive values with **P** | *kd* (*d* = **P**/gcd(**P**, *k*) = 3⁹⁹ since gcd(2·3⁹⁹, 1000) = 2), so the model phase is uniform on the cycle. Projection to shorter words makes the sample TV nondecreasing in length for fixed *N*. I agree that the stated estimate would suffice and that it is not proved.

**Scope warning.** The hypothesis is a TV bound between the empirical measure of *M* pairs (*j* mod *d*, depth-*D* cell) and the product of the uniform law on *d* = 3⁹⁹ classes with the cell table of μ. An empirical measure of *M* points is within TV ε of a measure whose atoms are all tiny only if *M* is at least about (1 − ε) divided by the largest atom; already the residue coordinate alone gives TV ≥ 1 − *M*/*d*. So no *M* < 0.999·3⁹⁹ ≈ 1.7·10⁴⁷ can satisfy the hypothesis, and *N* ≥ 1.7·10⁵⁰. The cell table adds a further factor of at least the exponential of its entropy. The statement is therefore a valid sufficient condition, but it can never apply to any sample size that has been or can be computed. That does not invalidate the package: the README calls the hypothesis unproved and "the first discriminating test", not a plausible one. I recommend one sentence recording this, and a note that any useful Phase 80 target will need a coarser statistic (a bounded-Lipschitz or smoothed distance on the cell coordinate and a modulus coarser than 3⁹⁹, or a direct estimate of the word law), together with the accompanying loss in the straddling estimate.

## D-7 · Replay

On Hail with Python 3.14.4, in a fresh directory under `/tmp`:

* `python3 -I -B check.py` and `python3 -I -B -O check.py` both exit 0. Both outputs are byte-identical to `expected_output.txt` (SHA-256 `44b3b323…eae`, `cmp` clean).
* The draft compiles on Lean 4.36.0 with the three-axiom report above.
* `crossing.py` replays identically in both modes.
* The 1114 test blocks: Σ over *k*, *n* ∈ {1, …, 4} of 2^(*k*⌈(*k*−1+*n*)/*k*⌉) = 30 + 100 + 200 + 784 = 1114, as printed. The check tests only the minimal aligned *L*; the identity for larger *L* is the same finite statement and the Lean theorem covers all *L*.

## Corrections to the package (smallest set)

1. **README, "Removing an external step".** Attribute the method to Ringer's Corollary 3.9 and Theorem 3.6(ii) with Lemma 3.7; say "independent re-derivation" and keep the sentence that the arithmetic identification (Theorem 3.6(i) or (iii)) remains external.
2. **README, strongest prior result.** Add the project's kernel-verified aligned-to-bit transfers (`DigitMassTransfer.popcount_word_identity`, `ExpansionArchitecture.tendsto_blockWeight_average`) as precedent for complete blocks and weighted bit counts.
3. **README, five-row table.** Replace "direct" and "project" in the evidence column by evidence-guide labels.
4. **README, Phase 80 paragraph.** Record that the TV hypothesis cannot hold for *M* below 0.999·3⁹⁹ and that the target is therefore formal; leave the verdict "unproved" unchanged.
5. **Lean draft, before promotion.** Rename module and namespace; remove `#print axioms`; document the `k - 1 + n ≤ k * L` proviso on `score` and `OffsetMass`; describe `overlapping_of_offsetMass` as a per-offset-marginal statement; place the module in `NormalityGeneral`; optionally add the index-convention lemma (starts 1 … *M* versus 0 … *M* − 1).
6. **`check.py`.** Optional: add an explicit mutation test (a mutated table must raise) and relabel the scaled-sum check as a regrouping check.

## Remaining obligations (not discharged by this package)

* The aligned arithmetic law for each datum (Ringer 2612.01141v1, Theorem 3.6(iii), resting on Proposition 3.4 and Appendix E). External input; unrefereed preprint; re-check for any revised version at phase close.
* The conversion of the release's real-*X*, one-based natural frequency to `wordFreq` (paper step, ≤ 1/*M*).
* Doubling invariance of μ, the identity of the per-offset marginals with the cylinder mass, and ergodicity of every power for the progression argument. Paper proof; nothing in Lean ties `OffsetMass` to a measure.
* The sixth aligned law (CC-69). No Lean bridge exists (`Five.Case` has five constructors).
* Strict bias for *k* ≥ 2 and every row (Phase 69 steps 8–9). Finite certificates (*k* ≤ 19) plus paper tail. Not touched here.
* The quantitative joint estimate of D-6, and anything finer than it. Open.

## Separation of prior art and new work

* **Prior art.** Ringer v1 (Theorems A and 3.6, Lemma 3.7, Corollaries 3.9, 3.13–3.15, 9.1, 9.2, and the same cell-bound method); Phase 69 steps 1–7 (coefficient identities, offset argument, five specializations); Phase 71 §2 (fixed rational phases); Phase 72 CC-67/CC-68 (mixture bound, five limiting crossings); Phase 74 §6 (CC-69 model and bounds); project Lean aligned-to-bit transfers for weighted bit counts.
* **New in Package D (verified).** The exact complete-block identity for every overlapping binary word and every offset, with read-ahead, as a Lean theorem on the project's `wordFreq`; the sharp incomplete-block bound; the limit theorem from an explicit cellwise premise; the per-offset-marginal corollary; the six-row coefficient/mark table with its checker; the CC-69 reading as a sixth specialization; the explicit negative controls; the conditional TV budget for CC-68, including the arithmetic 0.0015 < 0.00159613.
* **Not new, though presented as a removal.** Atomlessness and full support (see D-4).

Cross-model review is not independent human peer review.
