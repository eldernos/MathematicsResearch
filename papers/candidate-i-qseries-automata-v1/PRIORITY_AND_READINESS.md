# Historical priority, plain summary and release readiness — Candidate I

[Manuscript](paper.tex) · [Claim ledger](LEDGER.md) · [Verification receipt](VERIFICATION.md)

**Cross-provider AI review is not independent human peer review.** No human has assessed priority. The literature picture below comes from the repository's own audits (`notes/phase41/w2-synthesis-literature-sonnet.md`, `notes/phase40/w2-synthesis-literature-sonnet.md`) plus a few targeted web searches in Phase 42 that confirmed only bibliographic details. **No systematic literature search was performed.** Every "new" below means "not found in the sources the agent could consult", never "known to be new".

## 1. Historical-priority assessment

### Classical inputs (used, not claimed)

| Input | Role | Source and status |
|---|---|---|
| Definition of normality of order `k`; equivalence with Borel's | the notion of exact order | Borel 1909 (recalled); Niven–Zuckerman 1951, Pacific J. Math. 1, 103–109 (details checked) |
| Cyclic de Bruijn words; periodic decimals in which every `k`-block is equally frequent | the building block of Theorem B(c); also shows that **every exact finite order is realized by a rational number** | de Bruijn 1946 (checked in a secondary listing); Good 1946, J. London Math. Soc. 21, 167–169 (checked in secondary listings). Neither paper was read in Phase 42. |
| Finite-state dimension and its block-entropy characterization | Theorem A(b), `Dim_FS = 0` | Dai–Lathrop–Lutz–Mayordomo 2004 and Bourke–Hitchcock–Vinodchandran 2005 (bibliographic details **recalled, not rechecked**); Schnorr–Stimm 1972 (details checked). |
| Weyl equidistribution; first-order Euler–Maclaurin for `e(lambda sqrt t)` | Theorem C(a) | Weyl 1916 (recalled); the estimate is proved in the paper. |
| Jacobi's theta function `phi`; pentagonal and Rogers–Fine identities | the series themselves; the false-theta identification | Jacobi 1829 (classical); Andrews–Berndt 2005 section and page numbers are **unverified** and no result depends on them. |

### Prior art inside the project (not external publications)

`GF-04` (Euler lacunarity), `GF-16` (Euler scaling automaton), `GF-20` (oriented Euler word laws), `GF-238` (Euler derivative scalings, terminating test at `j = 1`), Phase 20 Theorem E (triangular alternating sum). Candidate I's new content relative to these is the all-words classification **including all denominators and all clocks**, the ceiling and its sharp attainment, and the same-argument joint laws.

### Results claimed as new in this manuscript (subject to a human priority search)

1. A single finite procedure giving every word frequency, the extreme interval discrepancy and finite-state dimension `0` for the whole admissible class (Theorem A).
2. The ceiling `b^k <= d + 1` for the admissible class, **with the oriented site count `d + 1` rather than `d`**, and exact attainment at `d = b^k - 1` (Theorem B(a),(b)), including the exact discrepancy `2 b^{-k}`.
3. Every exact order inside rational multiples of dilations `phi(-b^{-b^k})` of one Jacobi function (Theorem B(c)); the explicit examples `phi(-2^{-4})/5` (order 2), `phi(-2^{-4})/15` (order 3, discrepancy `7/30`) and `23 phi(-2^{-8})/255`.
4. The same-argument joint laws, with discrepancy `9/16` (`Psi/3`, `U/3`) and `5/9` (`DE/3`, `V/3`) at `q = 1/2`.

### Uncertain priority — assessed as the most likely to overlap with existing work

* **Existence of every exact finite order** is classical and elementary (periodic de Bruijn decimals, see above). The manuscript says so in the abstract. A reader may reasonably regard Theorem B(c) as a decoration of an old fact by an explicit irrational series; the sharp denominator classification of Theorem B(a),(b) is the real content.
* **The ceiling `b^k <= d + 1`** is close to trivial for rationals with denominator `d` (a rational `r/d` has at most `ord_d(b)` distinct `L`-windows in its repetend). Its interest is that it survives for the irrational series with the extra oriented site. It may be folklore for automatic-sequence specialists.
* **Digit laws of theta-type series at rational arguments.** A search of the finite-state, automatic-number and Mahler-type literature (for example the work of Adamczewski and Bugeaud on automatic and algebraic numbers, and the literature on digit expansions of lacunary series) was **not** carried out. A result of the form "the expansion of a lacunary series at a rational point has a computable word law" may already be known in other terms.
* **Sets of reals normal of order `k` but not `k+1`** have been studied in Hausdorff-dimension terms. A web search in Phase 42 returned a 2016 arXiv paper on Cantor series (arXiv:1607.07164) that attributes such a result to a theorem of Colebrook; that attribution was **not verified** and Colebrook's paper was not located. These are results about large sets, not explicit values, and do not overlap with Theorem B directly.

## 2. One-page plain summary (for a mathematician outside the area)

Write a real number in base `b`. It is *simply normal* if each digit occurs with frequency `1/b`, and *normal of order `k`* if each block of `k` digits occurs with frequency `b^{-k}`. Normal numbers are the numbers that are normal of every order. We ask about the exact order of a real number given by a very sparse series such as `phi(-q) = 1 + 2 sum_{n>=1} (-1)^n q^{n^2}` at `q = b^{-M}`, divided by an integer `d` that is coprime to `b`.

*What the theory gives.* The series has gaps between consecutive nonzero terms that grow linearly, so at a position `t` the digits after position `t` are determined, up to an error that is tiny except for about `log t` positions per gap, by two pieces of data: the residue modulo `d` of the sum of the terms already passed (multiplied by `b^t`), and whether the next term is positive or negative. That is a finite automaton with at most `d + 1` outputs: the residues `0, 1, ..., d - 1` over `d`, and the residue `0` is split in two according to the side from which the number approaches it. Averaging over a period of the automaton gives the exact limiting frequency of every digit block. In particular at most `d + 1` blocks of each length ever occur with positive frequency, so these numbers are far from normal: they have finite-state dimension `0`.

*Orders of normality.* If all `b^k` blocks of length `k` occur, then `b^k <= d + 1`. This is sharp. A series with exponents `k n^2` and coefficients `-d, 1, 1, ..., 1` (repeating) with `d = b^k - 1` visits each of the `d + 1` outputs equally often, and so has exact order `k`; no smaller denominator can do that. For Jacobi's function itself, rational multiples of `phi(-b^{-M})` with `M = b^k` and a numerator coming from a de Bruijn word give exact order `k` for every `k`. For example, in binary `phi(-2^{-4})/5` has exact order 2 and `phi(-2^{-4})/15` has exact order 3.

*Two series at once.* If two such series are read at the same shift, then because the row structures of two quadratic exponents with irrational ratio of leading coefficients are independent after fixing a clock, the pair has an exact joint law. For the false theta series `sum (-1)^n q^{n(n+1)/2}` and the alternating pentagonal series at `q = 1/2`, scaled by `1/3`, the maximum discrepancy of the joint distribution over rectangles is exactly `9/16`.

*Honest scope.* An exact finite order of normality is far from normality. The values are at one fixed rational argument. Rational coefficients matter: for real coefficients no such statement can hold. The finite statements about the automata are verified by a proof assistant; the passage to infinite series is a written proof checked by AI only.

## 3. Suggested specialist readership

Based on the kinds of published work the repository's audits and the agent know; **the agent did not check any person's current activity, availability or interest, and no one has been contacted.**

* **Normal numbers and normality of explicit constants** (digit distributions of lacunary and Lambert-type series; definitions and notions of order and simple normality; work of the type found in Bugeaud's monograph on distribution modulo one, and the normal-numbers and effective-randomness literature of Becher, Heiber and Slaman).
* **Finite-state dimension and automatic randomness** (the dimension statement and the block-entropy theorem are the main external input).
* **Combinatorics on words** (the sharp ceiling is a statement about the number of distinct factors of a "residue automaton" sequence).
* **`q`-series** (a reader of Andrews–Berndt style false-theta material could confirm the identification of the pentagonal series; no result here depends on it).

## 4. Optional outreach draft (NOT sent)

The standalone drafts (abstract, summary, announcement, alphaXiv, reviewer inquiry templates and reviewer packet) are in [`submission/`](submission/) and are indexed by the package [README](README.md). All are marked not submitted / not sent / not posted.

> **Subject:** Short note on exact orders of normality for quadratic-exponent q-series — request for a critical read
>
> Dear [Name],
>
> I am an independent researcher. I have a short manuscript (12 pages) on the digit expansions of values such as φ(−2^{−4})/5 and related theta-type series at rational arguments: a finite residue automaton computes every word frequency, normality of order k forces b^k ≤ d + 1 for the denominator d, this is sharp, and every finite order occurs inside rational multiples of one Jacobi theta function. I would be grateful for a critical look at Lemmas 2.1–2.3 and at whether the results are already known to specialists in normal numbers or automatic sequences. The manuscript was developed with extensive AI assistance and has only had AI review. The paper and a reproducible verification package are at [link].
>
> Thank you for your time. — Christopher Anderson

*Owner decision required: whether, when and to whom to send. Nothing was sent or posted.*

## 5. Scope decision: the irrational Euler frequency `5/12 + sqrt(3)/72`

**Decision: exclude it from Candidate I; place it in Candidate G as a headline section (`GF-256`, Phase 41 Euler note §2). A separate short note is possible but not recommended.**

* **Different method.** It concerns the sum of two Euler-type series (`DE` and `D(E^3)`) with *different* exponent systems (pentagonal and triangular), whose next terms compete. Candidate I's Theorem A needs a single series with linearly growing gaps, in which the next term dominates. The frequency comes from comparing two incommensurable square-root schedules by a polygon-area computation in `Q(sqrt 3)` (Phase 41 Euler note §2), which Candidate I does not otherwise need.
* **Overlap.** Candidate G already carries the Euler derivative classification (`GF-238`, `GF-256`: every denominator coprime to the radix, the family `D^j E^3(1/2)/(3e)`, the denominator-17 order-two law, lattice theta series, the K2 decision test, BA-125). The irrational frequency completes that story. A concluding section in Candidate I would duplicate the setup and dilute Candidate I's single message (the sharp classification of orders).
* **A standalone note** would still need the full Euler-derivative head machinery of `GF-256` §1 and the `E`/`E^3` coupling of §2, so it would be about as long as the section in Candidate G and would split the claim from its context.
* **What Candidate I says instead.** Remark 5.3 states precisely why the example is not an instance of Theorem A and points to the Phase 41 note. It claims nothing about the value `5/12 + sqrt(3)/72`.

## 6. §P6 release-readiness classification

Vocabulary of `papers/CANDIDATES.md`: Category 2 targeted specialist review, Category 3 strong candidate for a future public preprint, Category 4 merits immediate release consideration.

**Classification: Category 3 — strong candidate for a future public preprint, gated. Not Category 4.** It may be shown to a targeted specialist reader (Category 2) now.

Strengths: a short, self-contained statement with a clean sharp answer (`d = b^k - 1`); a kernel-verified finite core; every example independently recomputed in this task (and two Phase 41 verifiers replayed on Hail); the main theorem accessible without reading prior phase notes.

Gates before any public preprint:

* **G1.** A human reading of Lemmas 2.1–2.3 (the generalization to interleaved rows is new to this manuscript, ledger U1) and of the equidistribution step of Theorem C(a).
* **G2.** Check the block-entropy theorem against the published statement for a `b`-letter alphabet (ledger U2), or replace the dimension claim with a direct finite-state gambler argument. Verify the volume and page details of the two finite-state-dimension citations (and Borel, Weyl, Kuipers–Niederreiter).
* **G3.** A human priority search in the literature of automatic numbers, digit expansions of lacunary series and normality orders (section 1 above), after which the "new" claims may need to be reworded.
* **G4.** Owner decisions: manuscript numbering, release label, whether the Euler remark stays as written.

The Stage 0 reconstruction [`notes/phase42/s0-audit-automata-ray-lambert-sol.md`](../../notes/phase42/s0-audit-automata-ray-lambert-sol.md) §3 found `GF-254`, `GF-255` and `GF-257` sound and the Phase 42 cross-provider manuscript review [`r4-review-manuscripts-gemini.md`](../../notes/phase42/r4-review-manuscripts-gemini.md) §1 found the mathematical core sound; both are AI review, and neither lowers gates G1–G4. The review's two Moderate findings are repaired (see [`VERIFICATION.md`](VERIFICATION.md) §6).

Not a gate but a caveat: an exact finite order of simple normality is not normality, and the paper says so; the order theorem is positive and a barrier at the same time.
