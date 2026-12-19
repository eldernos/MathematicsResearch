<!-- BEGIN SUPERSEDED -->
> **Superseded.** This directory keeps version 1.0 of *The Reciprocal Fermat Constant and Increment-Doubling Words*, unchanged apart from this notice, so that links into it from posted-version records, preprints and closed phase notes stay valid. The newest version is in [candidate-l-divisibility-chain-v2](../candidate-l-divisibility-chain-v2) (version 2.0). All versions are listed in the [manuscript directories](../DIRECTORIES.md).
<!-- END SUPERSEDED -->

# Candidate L — The reciprocal Fermat constant and increment-doubling words

**Unreleased candidate. Not in `papers/manifest.toml`; no release tag; not submitted to alphaXiv or anywhere else; no mathematician has been contacted.** Notes and Lean module pinned to `9a22456fdad3d39dd9ec19500dc11494a24fa9d7`. **Cross-provider AI review is not independent human peer review.**

## The headline theorem

For integers *b*, *c* ≥ 2 let

```math
R_{b,c} = Σ_{n≥1} 1 / (b^(c^n) − 1).
```

The first *c*ᵏ base-*b* digits of *R*_{b,c} form an integer *w*ₖ with *w*₁ = 1 and *w*ₖ₊₁ = (1 + *B*ₖ + … + *B*ₖ^(*c*−1)) *w*ₖ + 1, where *B*ₖ = *b*^(*c*ᵏ). Each prefix is the previous prefix repeated *c* − 1 times, then that prefix plus one: the Thue–Morse recursion with increment in place of complement. For *b* = *c* = 2 the prefixes are `01`, `0110`, `01100111`, `0110011101101000`, …

Two constants must not be confused:

* *R*₂,₂ = Σ_{n≥1} 1/(2^(2^n) − 1) ≈ 0.40393 has binary ones-frequency *p*₁ = 0.53701074643456627… .
* The reciprocal Fermat constant *F* = Σ_{n≥0} 1/(2^(2^n) + 1) = 1 − *R*₂,₂ ≈ 0.59606 has the bitwise complementary expansion and ones-frequency 1 − *p*₁ = 0.46298925356543372… .

The frequency *p*₁ is the ruler series *p*₁ = 1 − ½ Σ_{k≥1} ν₂(*w*ₖ + 1) / 2ᵏ, built from the digits of the number itself. In general every *R*_{b,c} is simply nonnormal and disjunctive; every finite word has a positive limiting frequency with error *O*(log *N* / √*N*); the limiting orbit measure is ergodic, of full support and atomless; the limiting extreme discrepancy of *R*₂,₂ lies in (0.211787, 0.211826); and the finite-state strong dimension is zero (external theorem). Dividing by an integer *d* coprime to *b* divides the discrepancy by *d*.

## Evidence

Written proofs (**Paper proof**), with kernel-verified integer ingredients in `NormalityChecker/IntrinsicDiscovery.lean` (registry `GF-297`, `GF-298`), exact **Finite certificates** replayed by an independent script, and one **External input** (finite-state dimension). This package ran no `lake build`. Nothing here changes the status of a constant in the 50-constant benchmark roster. See [VERIFICATION.md](VERIFICATION.md) and the evidence table in the paper.

## Files

| # | File | Content |
|---|---|---|
| 1 | [paper.tex](paper.tex) | manuscript source |
| 2 | [paper.pdf](paper.pdf) | compiled on Hail; 10 pages; 467,056 bytes; SHA-256 `f7c7d65e84dd604b7d972274895e08a319c7524291510bf10458836c22cc2336` |
| 3 | [references.bib](references.bib) | bibliography; uncertain details are flagged in each entry |
| 4 | [independent_check.py](independent_check.py) | exact recomputation (11,334 assertions, standard library, no floating point) |
| 5 | [VERIFICATION.md](VERIFICATION.md) | build and check records, what is and is not verified |
| 6 | [byline.tex](byline.tex) | author block |
| 7 | [metadata.toml](metadata.toml) | manuscript metadata |
| 8 | [submission/ALPHAXIV_SETUP.md](submission/ALPHAXIV_SETUP.md) | alphaXiv AI Track setup sheet (17 items; not submitted) |
| 9 | [submission/abstract.txt](submission/abstract.txt) | plain-text abstract |

## Reproduce

```sh
python3 -I -B papers/candidate-l-reciprocal-fermat-v1/independent_check.py
```

## What is not claimed

No claim of priority over Sude's announced Lean disjunctivity proof for the reciprocal Fermat constant (not examined). No closed form or irrationality claim for *p*₁ or for the discrepancy. No statement about quotients by *d* sharing a prime with *b*. No claim of peer review.
