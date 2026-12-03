# Historical priority, plain summary and release readiness: Candidate I, version 2.0

[Manuscript](paper.pdf) · [Claim ledger](LEDGER.md) · [Verification record](VERIFICATION.md) · [alphaXiv preparation](submission/ALPHAXIV_SETUP.md)

**Cross-provider AI review is not independent human peer review.** No human has assessed priority or checked any proof in this package. The literature picture below is inherited from the repository's own audits (`notes/phase41/w2-synthesis-literature-sonnet.md`, `notes/phase40/w2-synthesis-literature-sonnet.md`, `notes/phase42/w2-synthesis-literature-registry-gemini.md`) and the v1 priority note [../candidate-i-qseries-automata-v1/PRIORITY_AND_READINESS.md](../candidate-i-qseries-automata-v1/PRIORITY_AND_READINESS.md). **No systematic literature search was performed in producing this package.** Every "new" below means "not found in the sources consulted", never "known to be new".

## 1. Historical-priority assessment

### Classical inputs (used, not claimed)

| Input | Role | Status |
| --- | --- | --- |
| Normality of order *k* (Borel; Niven and Zuckerman 1951) | the notion of exact order | bibliographic details taken from audits; primary texts not read in this task |
| Cyclic de Bruijn words; periodic decimals in which every *k*-block is equally frequent (de Bruijn 1946; Good 1946) | the building block of Theorem C(c); shows that **every exact finite order is realized by a rational number** | not read in this task |
| Block-entropy characterization of finite-state dimension (Dai, Lathrop, Lutz, Mayordomo 2004; Bourke, Hitchcock, Vinodchandran 2005; Schnorr and Stimm 1972) | Theorem A(d): dimension 0 | External input; the finite-alphabet normalization is a remaining gate |
| Weyl equidistribution (1916; Kuipers and Niederreiter 1974) | independent uniform phases of √*t* clocks | classical; the Euler–Maclaurin estimate used is proved in the paper |
| Jacobi's φ; pentagonal and Rogers–Fine identities | the series themselves | classical |

### Prior art inside the project (not external publications)

`GF-04`, `GF-16`, `GF-20`, `GF-238` (single-clock Euler/Jacobi automata); `GF-254`, `GF-255`, `GF-256`, `GF-257` (v1 content: one clock, ceiling, sharp attainment, 9/16 and 5/9 joint laws). **New relative to v1 is the content of `GF-272`**: the several-clock algorithm; rationality of all nonconstant words; irrational constant-word frequencies of degree 2^*r*; the dense spectrum; the minimal denominators 255 and 527; the kernel-verified denominator-seven exclusion; the fixed-function classification (ψ(1/2)/*d* order 0 for all *d*; φ(−1/2)/*d* simply normal for all *d*).

### Results claimed as new in this manuscript (subject to a human priority search)

1. A single exact finite procedure for every word frequency of rational combinations of quadratic-exponent series with *several incommensurable leading coefficients*, with values in the multiquadratic field (Theorem A).
2. The dichotomy that nonconstant words have rational frequency while the two constant words may have algebraic irrational frequency of unbounded degree 2^*r* (Theorem B).
3. The dense algebraic spectrum of maximal-digit frequencies (Theorem B(e)).
4. The sharp ceiling *b*<sup>*k*</sup> ≤ *d*+1 with oriented sites, exact attainment at *d* = *b*<sup>*k*</sup>−1, minimal denominators 1, 5, 15, 255 (527 with numerator 1) in the binary Jacobi family and the order-two exclusion at *d* = 7 (Theorem C).
5. Fixed-function classification at *q* = 1/2 and the exact joint laws with discrepancies 9/16 and 5/9 (Theorems D and E).

### Uncertain priority (most likely to overlap with existing work)

* **Existence of every exact finite order** is classical and elementary. The manuscript says so. A reader may regard Theorem C(c) as decoration of an old fact by an explicit series; the sharp denominator classification and the algebraic-frequency theorem are the content.
* **The ceiling *b*<sup>*k*</sup> ≤ *d*+1** is close to trivial for rationals with denominator *d*; its interest is that it survives for the irrational series. It may be folklore for specialists in automatic sequences.
* **Digit laws of theta-type series at rational arguments.** The literature on automatic and algebraic numbers (Adamczewski, Bugeaud and coauthors) and on digit expansions of lacunary series was **not** searched. A statement that the base-*b* expansion of a lacunary quadratic-exponent series has a computable word law with algebraic frequencies may exist in other terms.
* **Weyl-type equidistribution of several square-root phases** is standard; the novelty, if any, lies in the finite exact reduction and the polyhedral-volume formula.

## 2. One-page plain summary (for a mathematician outside the area)

Write a number as the sum of a series whose *n*th term sits at binary position about *n*², for example the sum of 2<sup>−*n*²</sup>. Such numbers have very sparse nonzero digits at first sight, but after multiplying by a fixed rational and combining a few of them the digits of the sum become a delicate mixture. The paper shows that the frequency of each block of digits can be computed exactly in finitely many steps: a small residue machine (with at most *d*+1 "oriented" states for denominator *d*) reads the digits, and the only place irrational numbers can enter is in the long runs of 0s and of 1s, where the frequencies are algebraic numbers built from square roots such as 1 − √2/4 − √3/6 + √6/18. All other blocks have rational frequency. Consequently these numbers are never normal, but they can be normal of any chosen finite order *k*, and the least denominator achieving order *k* is exactly *b*<sup>*k*</sup> − 1. The denominator 7 provably cannot give order two. The results do not touch the normality of π, *e* or any classical constant.

## 3. Suggested specialist readership

* Symbolic dynamics and automata: finite-state dimension, residue automata, block entropy.
* Metric number theory: normality of order *k*, exact discrepancy, digit expansions of explicit series.
* *q*-series and theta functions: Jacobi, false theta and pentagonal series at rational arguments.
* Transcendence and automatic numbers: algebraic versus transcendental frequencies.

## 4. Release-readiness classification (§P6 vocabulary of `papers/CANDIDATES.md`)

Category 2 is targeted specialist review, Category 3 a strong candidate for a future public preprint, Category 4 merits immediate release consideration.

| Category | Assessment |
| --- | --- |
| 2 (targeted specialist review) | **Ready.** The manuscript and ledger are self-contained and the kernel-verified, finite-certificate and paper-proof parts are separated. |
| 3 (strong candidate for a future public preprint) | **Yes, gated.** The headline algorithm and spectrum are new in this version; gates G1 to G6 below remain. |
| 4 (immediate release consideration) | **No.** Not before at least G1, G3 and G5 are cleared. |

**Verdict: Category 3, gated (and Category 2 now). Not Category 4.**

Strengths: a clear exact algorithm with explicit algebraic outputs; a sharp, simple ceiling; a Lean-kernel exclusion at denominator 7; every stated value reproduced by a separately written exact script that does not import any repository verifier.

## 5. Remaining gates

* **G1.** Human reading of the one-clock lemmas (periodicity, dominance of the next term, reading a word) and of the equidistribution step with independent uniform √*t* phases.
* **G2.** Human audit of the multi-clock reductions: merging of bounded-distance terms, closing period *Pd*/gcd(*d*, *C*), the phase boxes and the polyhedral-volume formula. The multi-clock theorem is AI-reviewed only (R3-Sonnet).
* **G3.** Human priority search (section 1), after which the "new" wording may need to change.
* **G4.** Check the block-entropy theorem of Bourke, Hitchcock and Vinodchandran against the published statement for a *b*-letter alphabet, or replace the dimension claim with a direct gambler argument; verify the bibliographic details of the cited primary sources (none was read in this task).
* **G5.** The CM section of the Phase 42 note (E² and E⁴ digit laws) was audited by `S0-Audit-Banks-CM-Automata-Sol` (Sound with repairs; fourth-power digit implication Conditional) but is unused here; do not add it to this paper without integrating the audit's repairs. The five-term value 5/12 + √3/72 stays in Candidate G1.
* **G6.** Owner decisions: release label and numbering, AI-Track classification and disclosure wording ([submission/ALPHAXIV_SETUP.md](submission/ALPHAXIV_SETUP.md)), license, and whether to cite the repository note by pinned URL.

Not a gate but a caveat: exact finite order is not normality; the paper says so, and the order theorem is simultaneously a positive result and a barrier.

## 6. Optional outreach

Drafts for a specialist inquiry and a reviewer packet are in [submission/reviewer-inquiry.md](submission/reviewer-inquiry.md) and [submission/reviewer-packet.md](submission/reviewer-packet.md). **NOT SENT.**
