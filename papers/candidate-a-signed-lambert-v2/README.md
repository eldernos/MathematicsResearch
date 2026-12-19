<!-- BEGIN SUPERSEDED -->
> **Superseded.** This directory keeps version 2.0 of *Digit Asymmetry and Simple Nonnormality in Signed Lambert Series*, unchanged apart from this notice, so that links into it from posted-version records, preprints and closed phase notes stay valid. The newest version is in [candidate-a-signed-lambert-v3](../candidate-a-signed-lambert-v3) (version 3.0). All versions are listed in the [manuscript directories](../DIRECTORIES.md).
<!-- END SUPERSEDED -->

# Candidate A, version 2.0 — Digit asymmetry and simple nonnormality in signed Lambert series

**Unreleased candidate. Not in `papers/manifest.toml`; no release tag; not submitted; no mathematician has been contacted.** Pinned to the Phase 42 commit `20df915da5b16ba7548c9eaa8d7c7234adaefd30` (baseline receipt `b25ee4f655c9362c70478028b3d3f03fd16108d6`). This version supersedes the unreleased candidate [v1.0](../candidate-a-signed-lambert-v1/), which is left unchanged. Cross-provider AI review is not independent human peer review.

## The headline theorem

Let *k* ≥ 1 and let E₊(2^*k*) be the signed Lambert series: the sum over *n* ≥ 1 of 1/(2^(*kn*) + 1). Write its expansion in powers of 2^(−*k*) as the sum over *m* ≥ 1 of *c*(*m*)·2^(−*km*). The integer coefficient *c*(*m*) is positive for every odd *m*, equal to zero when *m* ≡ 2 (mod 4), and negative when 4 divides *m*. For a binary word *w* of length *L* let *f*(*w*; *N*) be the proportion of positions among the first *N* digits at which *w* occurs. Letting *N* → ∞ first and then *k* → ∞,

```math
lim f(w; E₊(2^k)) = 2/3 if w is the all-zero word,   1/3 if w is the all-one word,   0 otherwise.
```

So the proportion of digit one tends to 1/3 along the family. The order of limits matters, and **no claim is made that any fixed E₊(2^*k*) has digit-one frequency 1/3.** From the same mechanism the number E₊(2^*k*) is not simply normal in base two for every *k* ≥ 16 (and the squarefree-index series for every *k* ≥ 15).

## What version 2.0 adds to v1.0

| Addition | Statement | Evidence | Registry |
|---|---|---|---|
| Open-stretch ceilings | the binary one-frequency is at most 0.502541799 at *k* = 15 and at most 0.506904887 at *k* = 14 (squarefree); both exceed 1/2, so neither stretch is decided | Paper proof; Finite certificate; clamping lemma kernel-verified | `GF-274` |
| Virtual-band clamping | a displaced mark keeps at least 2^(−*d*) of its load; the clamped load of a mark-one source is 0 or 2^(−*r*) | Kernel-verified (`mark_one_clamp_exact`, `mark_one_clamp_dyadic`) | `GF-274` |
| Coupled source-disjoint recoding | a collective recoding of packets of negative sources saves more than 9.1243 × 10^(−26) price units per octal digit, 450 times the earlier matching credit | Paper proof; Finite certificate; carry inequalities kernel-verified | `GF-274` |
| Multi-block minimality | no nonnegative integer price congruent to a signed bit value modulo 2^ℓ − 1 can lower the price of a single signed unit, however many radix blocks the replacement spans | Lean-supported paper proof | `BA-132` |
| Bounded Fourier criterion | exact fixed-stretch digit laws exist if and only if the cluster-set diameters of odd-frequency prefix means tend to 0 | Paper proof | `GF-274` |
| Granville–Soundararajan provenance | every use of Corollary 1 of arXiv math/9911246 is classified; Corollary 1 of the journal version (Canad. J. Math. 55 (2003) 1191–1230, p. 1193) was read by the Phase 44 AI review, not by a human | External input; **conditional gate (human check pending)** | — |

The coupled saving is about 24 orders of magnitude too small for base eight (about 0.1182 price units per octal digit would be needed), so the base-eight problem for E₊(8) stays open. The result is about structure, not size: separate-source pricing is not optimal.

## Files

| # | File | Content |
|---|---|---|
| 1 | [paper.tex](paper.tex) | manuscript source |
| 2 | [paper.pdf](paper.pdf) | compiled on Hail (`pdflatex`, `bibtex`, `pdflatex` ×2), 23 pages, 0 undefined references |
| 3 | [references.bib](references.bib) | bibliography (11 entries, all cited) |
| 4 | [LEDGER.md](LEDGER.md) | claim-by-claim evidence ledger, Lean inventory, GS provenance table, changes from v1.0 |
| 5 | [VERIFICATION.md](VERIFICATION.md) | build, Lean map, replay certificates, review status, repository gates |
| 6 | [PRIORITY_AND_READINESS.md](PRIORITY_AND_READINESS.md) | priority assessment, plain summary, readership, unsent outreach draft, readiness classification |
| 7 | [checks/replay_certificates.py](checks/replay_certificates.py) | exact replay of the finite identities (Python standard library; section 7 is new) |
| 8 | [byline.tex](byline.tex) | author block (owner-approved wording; unchanged from v1.0) |
| 9 | [metadata.toml](metadata.toml) | manuscript metadata |
| 10 | [submission/ALPHAXIV_SETUP.md](submission/ALPHAXIV_SETUP.md) | alphaXiv AI Track setup sheet (17 items; not submitted) |
| 11 | [submission/abstract.txt](submission/abstract.txt) | plain-text abstract |
| 12 | [submission/summary.md](submission/summary.md) | one-paragraph summary |
| 13 | [submission/announcement.md](submission/announcement.md) | announcement drafts (not posted) |
| 14 | [submission/reviewer-inquiry.md](submission/reviewer-inquiry.md) | inquiry templates (not sent) |
| 15 | [submission/reviewer-packet.md](submission/reviewer-packet.md) | what to read and which steps need review |
| 16 | README.md | this index |

## Survey of the results

| Result | Statement (short form) | Evidence | Proof |
|---|---|---|---|
| A | Iterated one-third law (`GF-176`) | Paper proof; coefficient identities and cubic minorant kernel-verified | [paper.tex §4](paper.tex) |
| B | Binary thresholds: *k* ≥ 16 (ordinary), *k* ≥ 15 (squarefree); open-stretch ceilings (`GF-188`, `GF-209`, `GF-224`, `GF-274`) | Lean-supported paper proof; Finite certificate | §5–6 |
| C | Radices: E₊(8) in base 2^ℓ for ℓ ≥ 4; squarefree for ℓ ≥ 2; base 256 and disjunctivity (`GF-66`, `GF-231`) | Lean-supported paper proof; base 256 Kernel-verified | §7 |
| D | Barriers for base eight: symmetric cone, period three, all-period octal 98% obstruction, coupled recoding, single-unit minimality (`BA-108`, `BA-117`, `BA-118`, `BA-132`) | Paper proof; Finite certificate; parts kernel-verified | §8 |
| E | Proportion spectrum (`GF-191`) | Paper proof; Finite certificate | §9 |

**Scope.** Open: binary *k* ≤ 15 (ordinary) and *k* ≤ 14 (squarefree), E₊(8) in bases 2, 4, 8, exact fixed-*k* frequencies. Mathlib-only kernel verification covers the finite identities named in the ledger; the passage to the infinite series is a written proof. No benchmark status changes.

**Related Phase 42 documents.** [`w1-lambert-astra.md`](../../notes/phase42/w1-lambert-astra.md) · [`w3-cross-track-exploitation-astra.md`](../../notes/phase42/w3-cross-track-exploitation-astra.md) · reviews [R5](../../notes/phase42/r5-review-lambert-gemini.md), [R7](../../notes/phase42/r7-review-w3-util-gemini.md), [R8](../../notes/phase42/r8-review-lean-sonnet.md).
