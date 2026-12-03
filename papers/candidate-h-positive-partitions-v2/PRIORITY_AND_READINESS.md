# Historical priority, plain summary and release readiness: Candidate H, version 2.0

[Manuscript](paper.pdf) · [Claim ledger](LEDGER.md) · [Verification record](VERIFICATION.md) · [alphaXiv preparation](submission/ALPHAXIV_SETUP.md)

**Cross-provider AI review is not independent human peer review.** No human has assessed priority or checked any proof here. The literature picture is inherited from the repository's own audits and the v1 note [../candidate-h-positive-partitions-v1/PRIORITY_AND_READINESS.md](../candidate-h-positive-partitions-v1/PRIORITY_AND_READINESS.md). **No systematic literature search was performed in producing this package.** "New" means "not found in the sources consulted".

## 1. Historical-priority assessment

### Classical inputs (used, not claimed)

| Input | Role | Status |
| --- | --- | --- |
| Cauchy–Davenport (Davenport 1935) | units cover; the 16*N*² partition | classical; Lean `subset_sums_cover_prime`; primary text not read |
| Erdős–Heilbronn; Dias da Silva–Hamidoune; Nathanson | subset sums in 𝔽<sub>*p*</sub> and the 3/2 counting barrier | recalled from secondary sources; not read |
| Prime number theorem, Chebyshev, Rosser–Schoenfeld; Kronecker | Theorem B (fixed-ratio prime counts; measure-one factors) and Theorem D (lower bound). Theorem C needs only the Chebyshev-type bounds of Lemma 4.1, proved inline | classical; constants quoted from memory of the literature |
| **Breuillard–Varjú, Acta Math. 223 (2019), Prop. 24** (pp. 220–221) | the large-order step of the principal bank | **External input; verified against the primary text by AI audit `S0-Audit-Banks-CM-Automata-Sol` (`c8d554b`, `R1-Gemini`); no human verification** |
| **Dobrowolski (1979)** (Thm. 1, pp. 391–392) | excludes non-cyclotomic factors of small Mahler measure | **External input; verified against the primary scan by the same AI audit; no human verification** |
| Størmer's theorem (Lehmer 1964 for effective versions) | finiteness for the factorial rows | classical; not read |

### Prior art inside the project

`GF-232`, `GF-245` to `GF-248` (v1: the 16*N*² and *N*^(3/2) partitions, the *N*^(1+o(1)) bank via Fourier, determinant and divisor count, radix-six native results, factorial impossibility, aggregate denominator). New in v2 is `GF-269`: the scalar polylogarithmic bank, the elementary joint bank, the polylogarithmic closing index, standalone slot and selective-localization partitions, the doubled-log floor.

### Results claimed as new (subject to a human priority search)

1. Uniform polylogarithmic width in the scalar subset-sum bank for twisted reciprocals, and the resulting *N*(log *N*)⁴(log log *N*)²⁰ closing index.
2. A fully elementary alternative (two short recurrences, primorial extrapolation, no prime number theorem) giving *N*(log *N*)⁷(log log *N*)² and the joint bank at width *L*^(4*S*+3)*l*² for all (*S*, *A*).
3. Cited, not proved here: common partitions of finitely many positive rows with exponent 4*S*+3, standalone slots, and selective localization rescuing Li₃(2/3) and Li₄(3/4) (exponents 15 and 19).

### Uncertain priority

* This is a problem constructed inside the project; there is no established external literature on the "closing index of positive dyadic partitions". Subset-sum covering in 𝔽<sub>*p*</sub> is standard, and an equivalent statement for geometric progressions of twisted reciprocals may exist in additive combinatorics.
* The reduction from a short-window bank to a Breuillard–Varjú statement about small residues of geometric progressions is the genuinely nonstandard step.

## 2. One-page plain summary (for a mathematician outside the area)

Write log 2 as the sum of 1/(*n*2<sup>*n*</sup>). A "positive partition" groups the terms into finite blocks so that each block sums to a number whose denominator is a power of 2, using only the original terms with coefficient 1. A block that contains the *n*th term must stay open until its largest index; how far beyond *N* must it reach? The paper shows that polylogarithmic factors suffice: *N* times a power of log *N*. The heart is a statement about residues modulo a prime *p*: for every nonzero *B*, a short window of consecutive *m* of length about (log *p*)⁴ already has subset sums covering all residues of *B*<sup>*m*</sup>/*m* (up to a power of log log *p*). The same mechanism handles related series (log 3, some BBP-type slots), shows that a factorial series admits no such partition, and shows that the odd part of the denominator of the unfinished remainder cannot be changed by any partition. The results do not concern the digits of log 2.

## 3. Suggested specialist readership

* Additive combinatorics and subset sums in cyclic groups.
* Analytic number theory (primes in short windows, Mahler measure, Dobrowolski, Breuillard–Varjú).
* Arithmetic of series and BBP-type formulas.

## 4. Release-readiness classification (§P6 vocabulary)

| Category | Assessment |
| --- | --- |
| 2 (targeted specialist review) | **Ready for the elementary part; ready for the principal part only with the stated gate disclosed.** |
| 3 (strong candidate for a future public preprint) | **Yes, gated** by human review (no human has read the proofs). The two external inputs were verified by AI audit; the audit does not replace human verification. |
| 4 (immediate release consideration) | **No.** |

**Verdict: Category 3, gated on human review. Not Category 4.**

## 5. Remaining gates

* **G1 (closed by AI audit; human check still open).** Primary-source reading of Breuillard–Varjú Proposition 24 and Dobrowolski was carried out by `S0-Audit-Banks-CM-Automata-Sol` (`c8d554b`, cross-checked by `R1-Gemini` in `d0cc84b`): single-coordinate specialization, constants, natural logarithms, inclusive sum, no GRH and no height restriction were confirmed. The principal bound is no longer treated as conditional on unread sources. A human reader should still check the specialization.
* **G2.** Human reading of the small-order step and of the elementary joint-bank argument (two recurrences, primorial extrapolation).
* **G3 (closed for the banks; extensions demoted).** The manuscript now contains complete proofs of the residue-class scalar bank (Theorem B, both parts) and of the PNT-free (*S*, *A*) joint bank (Theorem C). The several-row theorem, the standalone-slot theorem, selective localization and the doubled-logarithm floor are no longer stated as headline theorems: they are marked as cited results (Cited extension E, doubled-log paragraph) whose proofs are in the Phase 42 note and are not reproduced. Reproducing them in full remains optional future work.
* **G4.** Human priority search in additive combinatorics and analytic number theory.
* **G5.** Verify bibliographic details of Davenport, Dias da Silva–Hamidoune, Erdős–Heilbronn, Rosser–Schoenfeld, Størmer, Lehmer, Kronecker and Selberg (none read here; Breuillard–Varjú and Dobrowolski were read by the Phase 43 audit).
* **G6.** Owner decisions: release label and numbering, AI-Track classification and disclosure ([submission/ALPHAXIV_SETUP.md](submission/ALPHAXIV_SETUP.md)), license, and whether the GF-270 sequel should be announced.

## 6. Optional outreach

Drafts are in [submission/reviewer-inquiry.md](submission/reviewer-inquiry.md) and [submission/reviewer-packet.md](submission/reviewer-packet.md). **NOT SENT.**
