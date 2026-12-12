# Priority and release readiness — Candidate A, version 2.0

*Digit Asymmetry and Simple Nonnormality in Signed Lambert Series*, unreleased candidate v2.0, 3 December 2026. [Manuscript](paper.tex) · [Claim ledger](LEDGER.md) · [Verification receipt](VERIFICATION.md) · [Metadata](metadata.toml). Supersedes the [v1.0 readiness file](../candidate-a-signed-lambert-v1/PRIORITY_AND_READINESS.md), which is unchanged.

**Cross-provider AI review is not independent human peer review.** Every theorem in this candidate was written, checked and reviewed by language models from several providers; the Lean 4 kernel checked the finite declarations named in the ledger and nothing else. No human mathematician has refereed any proof here. This file records what has and has not been done; it does not turn AI review into peer review.

## §P6 release-readiness classification

Vocabulary of `papers/CANDIDATES.md`: Category 2 targeted specialist review, Category 3 strong candidate for a future public preprint, Category 4 merits immediate release consideration.

**Classification: Category 2 — ready for targeted independent human specialist review now; gated Category 3 (a strong candidate for a future public preprint only after the gates below). Not Category 4, and not ready for journal submission.** Version 2.0 does not change the classification of v1.0: it adds results and a provenance gate but does not add human review.

Reasons for Category 2 / gated Category 3 rather than Category 4:

1. No human specialist has read the proofs. The analytic part of Theorem A (local Gaussian factorial moments, Bonferroni truncation, Mertens-only arrival counts, limit interchange), the Halász-type phase equidistribution for the radix floors, and the new Stage 6 accounting and coupled-recoding sieve are written proofs with AI review only.
2. Most journals that fit the topic restrict AI-generated mathematical content or require that the main ideas originate with the authors (see [submission policies](../submission/POLICIES.md)). The AI-use disclosure of this paper would fail several of these rules as drafted. This is an owner decision, not a mathematical one.
3. The priority search was not exhaustive (below).
4. **Granville–Soundararajan Cor. 1 gate.** The journal version of Corollary 1 (Canad. J. Math. 55 (2003) 1191–1230, p. 1193) was read in the Phase 44 cross-provider AI review and the manuscript derives the least-bit phase law from it; no human has checked the journal text, so every result that uses the phase law (Theorem C(a) at 4 ≤ ℓ ≤ 7, Theorem D(a)–(c), and the comparison constant in D(d)) remains subject to that human check.

Reasons it is nonetheless ready for targeted specialist review (Category 2):

1. The principal theorems have complete written proofs; the finite carry, coefficient, block-floor, clamping and base-256 statements are kernel-verified; every finite certificate replays in exact arithmetic on two machines.
2. Scope is stated precisely: the one-third law is an iterated limit, no fixed-`k` exact frequency is claimed, the conditional Poisson model is segregated, the open range is stated with its numerical ceilings (now `0.502541799` and `0.506904887`), and the coupled saving is described as structural, 24 orders of magnitude below what base eight needs.
3. The use of Granville–Soundararajan is classified result by result, so a reviewer can see exactly what depends on it.

There is no known error, and no result depends on an unverified external claim beyond classical estimates and Granville–Soundararajan Cor. 1 (used only for the least-bit phase law).

**Gates before any public preprint.**

- **G1.** One independent human reading of Section 4 (the one-third law), Section 7 (radix floors) and the Stage 6 and coupled-recoding arguments (Sections 6 and 8).
- **G2.** Have a human specialist confirm Corollary 1 of the journal version of Granville–Soundararajan (read by AI review in Phase 44) and the derivation in §11, or rewrite the phase-law step with the qualitative Halász–Delange theorem.
- **G3.** A specialist priority and literature search.
- **G4.** Owner decisions: venue and AI-authorship policy, byline, the alphaXiv AI Track setup (see [`submission/ALPHAXIV_SETUP.md`](submission/ALPHAXIV_SETUP.md)).

## One-page summary

The Erdős–Borwein-type signed Lambert series `E_+(2^k) = Σ 1/(2^{kn}+1)` has, in base `2^{-k}`, coefficients `c(m)` that are positive for odd `m`, zero for `m ≡ 2 (mod 4)` and negative for `4 | m`. The unsigned series cannot see this. Because positive isolated atoms force a block of zeros and negative isolated atoms force a block of ones, and the arrival intensities of the two kinds are in ratio `2:1`, the binary word frequencies satisfy a **one-third law** as `N → ∞` and then `k → ∞`: `(2/3)·[w = 0^L] + (1/3)·[w = 1^L]`. Combined with exact signed-carry conservation and two-state block floors (kernel-verified), the paper obtains explicit simple nonnormality: `E_+(2^k)` for `k ≥ 16`, the squarefree-index series for `k ≥ 15`, `E_+(8)` in every base `2^ℓ` with `ℓ ≥ 4`, and `E_+^*(8)` for `ℓ ≥ 2`. Version 2.0 sharpens the ceilings at the two first open stretches (`0.502541799` for `k = 15`, `0.506904887` for squarefree `k = 14`; both still above 1/2, so neither is decided) by a virtual-band clamping of displaced marks whose key lemma is kernel-verified. Barrier theorems explain why base eight for `E_+(8)` is hard: symmetric prices, period-3 asymmetric prices, every separate-source termwise price of any period, and every widening of a single signed unit over several radix blocks cannot decide it. A new coupled, source-disjoint recoding does save a positive amount (more than `9.1243×10⁻²⁶` per octal digit, 450 times the earlier credit), which shows separate-source pricing is not optimal, but the saving is about 24 orders of magnitude too small. Open: binary `k ≤ 15`, squarefree `k ≤ 14`, and `E_+(8)` in bases 2, 4, 8.

**Evidence.** Kernel-verified: coefficient identities, carry conservation, block floors, base-256 nonnormality and disjunctivity of `E_+(2^k)`, `k ≥ 3`, the clamping and cyclic-carry lemmas. Lean-supported paper proof: the radix floors and the single-unit minimality. Paper proof: the one-third law, the barriers, the coupled saving. Finite certificates: enclosures and circulation bounds. External input: Mertens, Halász 1968, Granville–Soundararajan 1999 Cor. 1 (conditional gate), Billingsley.

**Not claimed:** that any fixed `E_+(2^k)` has one-frequency `1/3`; any digit law from the conditional fixed-stretch Poisson model; full normality of any constant here; that the coupled saving closes the octal gap.

## §P5 package (version 2.0)

| # | Item | Status |
|---|---|---|
| 1 | `paper.tex` | complete |
| 2 | `paper.pdf` (compiled on Hail, 23 pages) | complete |
| 3 | `references.bib` | complete (11 cited entries; `GS1999` with journal data) |
| 4 | `byline.tex` | complete (unchanged) |
| 5 | `metadata.toml` | complete |
| 6 | `LEDGER.md` | complete |
| 7 | `VERIFICATION.md` | complete |
| 8 | `PRIORITY_AND_READINESS.md` | this file |
| 9 | `checks/replay_certificates.py` | passes locally and on Hail |
| 10 | `README.md` | complete |
| 11 | `submission/ALPHAXIV_SETUP.md` | draft only, not submitted |
| 12 | `submission/abstract.txt` | complete |
| 13 | `submission/summary.md` | complete |
| 14 | `submission/announcement.md` | draft only, not posted |
| 15 | `submission/reviewer-inquiry.md` | draft only, not sent |
| 16 | `submission/reviewer-packet.md` | complete |

Nothing in this package has been submitted, posted or sent. The 15-row table of v1.0 is superseded by this one; `submission/alphaxiv.md` of v1.0 is replaced here by `submission/ALPHAXIV_SETUP.md`.

## Priority and attribution

Earlier work, all cited in the paper (details as in the v1.0 file; bibliographic entries not rechecked in this task unless the ledger says so):

- **Erdős (1948)** introduced `E(2) = Σ 1/(2^n − 1)` and proved irrationality through arbitrarily long zero blocks.
- **Borwein (1991)** proved irrationality for series `Σ (q^n + r)^{-1}`; the `+1` series here is the signed case.
- **Bailey, Borwein, Crandall and Pomerance (2004)** analysed bit counts of algebraic numbers including the theta square.
- **Crandall (2012)** computed the googol-th bit of `E(2)` and posed the recurrence of `11`.
- **Campbell (2026, unrefereed, AI-assisted by the author's account)** proves that `11` occurs infinitely often in `E(2)`.
- **Mira Cult** (public, unrefereed): positive lower density of every fixed word on windows `H ≥ N^{7/12+ε}` for the unsigned `E(2)`. The ordinary-series local-atom method that Section 4 adapts to signs is theirs.
- **Captain Sude** (public, unrefereed): unconditional disjunctivity of the unsigned `E(2)`.
- **Halász (1968)** and **Granville–Soundararajan (2003; arXiv 1999, Cor. 1)**: mean-value theorems for multiplicative functions; external inputs.
- **Reitwiesner (1960)**: nonadjacent form minimality.

**What may be new** (not established): the sign asymmetry of the coefficients as the source of a digit-frequency law; the iterated `1/3` law; the explicit thresholds `k ≥ 16` and `k ≥ 15`; the base-16 classification by sign-dependent prices; the all-period octal separate-source price barrier; **in v2.0**, the virtual-band clamping ceilings, the multi-block single-unit minimality and the coupled recoding saving. In the sources examined we found no earlier statement of any of these. No search proves novelty; the search covered the project's recorded literature audits and the sources above, not a systematic database search or expert consultation.

## Specialists to approach for independent review (suggestions, not contacted)

- A probabilistic or analytic number theorist familiar with Halász-type mean-value theorems and Poisson–Dirichlet limits for multiplicative functions (Sections 4, 7, and the Granville–Soundararajan gate).
- A researcher on digit expansions and normality of Lambert-type and Erdős–Borwein series (the line of Bailey, Borwein, Crandall and Pomerance).
- A researcher on signed-digit and nonadjacent-form carry structure (Sections 3, 7 and 8).
- A combinatorial or sieve-theory reader for the Stage 6 accounting and the coupled-recoding packet argument (Sections 6 and 8.4).
- A Lean/Mathlib reviewer for the statement-to-declaration correspondence, including the five new `ArithmeticOptimization` declarations (the kernel checks the declarations, not that they say what the manuscript says).
- The authors of the public notes credited above (Mira Cult, Captain Sude, Campbell), for priority comments only, if the owner chooses to contact them.

## Optional outreach draft (NOT sent)

> Subject: Request for a specialist read of a manuscript on signed Lambert series digits
>
> Dear Professor ___,
>
> I am an independent researcher. I am writing to ask whether you, or someone you would recommend, could look at a 23-page manuscript on binary and power-of-two digit frequencies of the signed Lambert series `Σ 1/(2^{kn}+1)`. The main statements are an iterated one-third law for word frequencies, explicit simple nonnormality thresholds (`k ≥ 16`, and `k ≥ 15` for squarefree indices), a classification of `E_+(8)` in bases `2^ℓ`, `ℓ ≥ 4`, and barrier theorems for base eight, including a coupled recoding that shows separate-source pricing is not optimal. I am most unsure about Section 4 and the Halász-type step in Section 7, and I have not read the journal version of the Granville–Soundararajan corollary that the step uses.
>
> The manuscript was produced in a project that used AI language models extensively for conjecture, proof writing and computation; AI review is not peer review and no human has checked the analytic arguments. Finite carry, coefficient and clamping identities and the base-256 statement are verified in Lean 4. The disclosure is on the last page.
>
> I would be grateful for even a short opinion on whether the argument is sound and on priority. I have not submitted the paper anywhere.
>
> With thanks, Christopher Anderson

The owner decides whether, to whom and when anything is sent; this draft has not been sent.
