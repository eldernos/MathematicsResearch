# Historical priority, plain summary and release readiness: Candidate H, version 2.0

[Manuscript](paper.pdf) · [Claim ledger](LEDGER.md) · [Verification record](VERIFICATION.md) · [alphaXiv preparation](submission/ALPHAXIV_SETUP.md)

**Cross-provider AI review is not independent human peer review.** No human has assessed priority or checked any proof here. The literature picture is inherited from the repository's own audits and the v1 note [../candidate-h-positive-partitions-v1/PRIORITY_AND_READINESS.md](../candidate-h-positive-partitions-v1/PRIORITY_AND_READINESS.md). **No systematic literature search was performed in producing this package.** "New" means "not found in the sources consulted".

## 1. Historical-priority assessment

### Classical inputs (used, not claimed)

| Input | Role | Status |
| --- | --- | --- |
| Cauchy–Davenport (Davenport 1935) | units cover; the 16*N*² partition | classical; Lean `subset_sums_cover_prime`; primary text not read |
| Erdős–Heilbronn; Dias da Silva–Hamidoune; Nathanson | subset sums in 𝔽<sub>*p*</sub> and the 3/2 counting barrier | recalled from secondary sources; not read |
| Prime number theorem, Chebyshev, Rosser–Schoenfeld | counting primes in windows; lower bound | classical; constants quoted from memory of the literature |
| **Breuillard–Varjú, Acta Math. 223 (2019), Prop. 24** | the large-order step of the principal bank | **External input; primary text not read here; audit pending** |
| **Dobrowolski (1979)** | excludes non-cyclotomic factors of small Mahler measure | **External input; primary text not read here; audit pending** |
| Størmer's theorem (Lehmer 1964 for effective versions) | finiteness for the factorial rows | classical; not read |

### Prior art inside the project

`GF-232`, `GF-245` to `GF-248` (v1: the 16*N*² and *N*^(3/2) partitions, the *N*^(1+o(1)) bank via Fourier, determinant and divisor count, radix-six native results, factorial impossibility, aggregate denominator). New in v2 is `GF-269`: the scalar polylogarithmic bank, the elementary joint bank, the polylogarithmic closing index, standalone slot and selective-localization partitions, the doubled-log floor.

### Results claimed as new (subject to a human priority search)

1. Uniform polylogarithmic width in the scalar subset-sum bank for twisted reciprocals, and the resulting *N*(log *N*)⁴(log log *N*)²⁰ closing index.
2. An elementary alternative (two short recurrences, primorial extrapolation) giving *N*(log *N*)⁹(log log *N*)².
3. Common partitions of finitely many positive rows with exponent 4*S*+5, standalone slots, and selective localization rescuing Li₃(2/3) and Li₄(3/4).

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
| 3 (strong candidate for a future public preprint) | **Yes, gated.** The principal bound depends on two unaudited external inputs. |
| 4 (immediate release consideration) | **No.** |

**Verdict: Category 3, gated, with an extra gate on the Breuillard–Varjú / Dobrowolski reading. Not Category 4.**

## 5. Remaining gates

* **G1 (new).** Primary-source reading of Breuillard–Varjú Proposition 24 and Dobrowolski, confirming the single-coordinate specialization, constants, logarithm convention and unconditional status. Pending audit `S0-Audit-Banks-CM-Automata-Sol` (Wave II/III merge). Until then the principal bound is conditional on those inputs; the elementary bound is unaffected.
* **G2.** Human reading of the small-order step and of the elementary joint-bank argument (two recurrences, primorial extrapolation).
* **G3.** Full proofs, in the manuscript or an appendix, of the residue-class bank and of the (*S*, *A*) joint bank, which are only described here.
* **G4.** Human priority search in additive combinatorics and analytic number theory.
* **G5.** Verify bibliographic details of Davenport, Dias da Silva–Hamidoune, Erdős–Heilbronn, Rosser–Schoenfeld, Størmer and Lehmer (none read here).
* **G6.** Owner decisions: release label and numbering, AI-Track classification and disclosure ([submission/ALPHAXIV_SETUP.md](submission/ALPHAXIV_SETUP.md)), license, and whether the GF-270 sequel should be announced.

## 6. Optional outreach

Drafts are in [submission/reviewer-inquiry.md](submission/reviewer-inquiry.md) and [submission/reviewer-packet.md](submission/reviewer-packet.md). **NOT SENT.**
