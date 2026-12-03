# Priority and release readiness — Candidate A

*Digit Asymmetry and Simple Nonnormality in Signed Lambert Series*, unreleased candidate v1.0, 2 December 2026. [Manuscript](paper.tex) · [Claim ledger](LEDGER.md) · [Verification receipt](VERIFICATION.md) · [Metadata](metadata.toml)

**Cross-provider AI review is not independent human peer review.** Every theorem in this candidate was written, checked and reviewed by language models from several providers; the Lean 4 kernel checked the finite declarations named in the ledger and nothing else. No human mathematician has refereed any proof here. This file records what has and has not been done; it does not turn AI review into peer review.

## §P6 release-readiness classification

Vocabulary of `papers/CANDIDATES.md` (the same scale used by Candidates I and H): Category 2 targeted specialist review, Category 3 strong candidate for a future public preprint, Category 4 merits immediate release consideration. The "§P5 package" below is the Phase 42 package checklist; the owner may replace it. An earlier draft of this file used a private A/B/C/D scale; its "B" corresponds to Category 2 / gated Category 3 below, and the scale has been withdrawn in favour of the repository vocabulary.

**Classification: Category 2 — ready for targeted independent human specialist review now; gated Category 3 (a strong candidate for a future public preprint only after the gates below). Not Category 4, and not ready for journal submission.**

Reasons for Category 2 / gated Category 3 rather than Category 4:

1. No human specialist has read the proofs. The analytic part of Theorem A (local Gaussian factorial moments, Bonferroni truncation, Mertens-only arrival counts, limit interchange) and the Halász-type phase equidistribution used for the radix floors are written proofs with AI review only.
2. Most journals that fit the topic restrict AI-generated mathematical content or require that the main ideas originate with the authors (see [submission policies](../submission/POLICIES.md): *Acta Arithmetica*, *Integers*, *Experimental Mathematics*, *Uniform Distribution Theory*). The AI-use disclosure of this paper would fail several of these rules as drafted. This is an owner decision, not a mathematical one.
3. The priority search was not exhaustive (below).
4. Granville–Soundararajan Cor. 1 was checked only in its arXiv text, not in the journal version.

Reasons it is nonetheless ready for targeted specialist review (Category 2) rather than needing mathematical work first:

1. The principal theorems have complete written proofs; the finite carry, coefficient, block-floor and base-256 statements are kernel-verified; every finite certificate replays in exact arithmetic on two machines.
2. Scope is stated precisely: the one-third law is an iterated limit, no fixed-`k` exact frequency is claimed, the conditional Poisson model is segregated, and the open range (binary `k ≤ 15`, squarefree `k ≤ 14`, `E_+(8)` in bases 2, 4, 8) is stated with its numerical ceilings.

There is no known error, and no result depends on an unverified external claim beyond classical estimates and Granville–Soundararajan Cor. 1 (used only for the least-bit phase law; see the ledger).

**What would move it from gated Category 3 to an ungated public-preprint candidate:** one independent human reading of Section 4 (the one-third law) and Section 6 (radix floors), an exhaustive literature and priority search by a specialist, and an owner decision on venue and AI-authorship policy.

## One-page summary

The Erdős–Borwein-type signed Lambert series `E_+(2^k) = Σ 1/(2^{kn}+1)` has, in base `2^{-k}`, coefficients `c(m)` that are positive for odd `m`, zero for `m ≡ 2 (mod 4)` and negative for `4 | m`. The unsigned series cannot see this. Because positive isolated atoms force a block of zeros and negative isolated atoms force a block of ones, and the arrival intensities of the two kinds are in ratio `2:1`, the binary word frequencies satisfy a **one-third law** as `N → ∞` and then `k → ∞`: `(2/3)·[w = 0^L] + (1/3)·[w = 1^L]`. Combined with exact signed-carry conservation and two-state block floors (kernel-verified), the paper obtains explicit simple nonnormality: `E_+(2^k)` for `k ≥ 16`, the squarefree-index series for `k ≥ 15`, `E_+(8)` in every base `2^ℓ` with `ℓ ≥ 4`, and `E_+^*(8)` for `ℓ ≥ 2`. The base-16 case needs carry prices that depend on the sign of the signed digit. Three barrier theorems explain why the remaining base-8 problem is hard: symmetric prices, period-3 asymmetric prices, and every separate-source termwise price of any period certify at most 98% of the arithmetic budget; the matching credit is `> 2.01×10⁻²⁸` per digit, which does not close the 2%. Open: binary `k ≤ 15` (ceiling `0.502700256`), squarefree `k ≤ 14` (`0.507045813`), and `E_+(8)` in bases 2, 4, 8.

**Evidence.** Kernel-verified: coefficient identities, carry conservation, block floors, base-256 nonnormality and disjunctivity of `E_+(2^k)`, `k ≥ 3`. Lean-supported paper proof: the radix floors. Paper proof: the one-third law and the barriers. Finite certificates: enclosures and circulation bounds. External input: Mertens, Halász 1968, Granville–Soundararajan 1999 Cor. 1, Billingsley.

**Not claimed:** that any fixed `E_+(2^k)` has one-frequency `1/3`; any digit law from the conditional fixed-stretch Poisson model; full normality of any constant here.

## §P5 package (15 items)

| # | Item | Status |
|---|---|---|
| 1 | `paper.tex` | complete |
| 2 | `paper.pdf` (compiled on Hail, 14 pages) | complete |
| 3 | `references.bib` | complete (11 cited entries) |
| 4 | `byline.tex` | complete |
| 5 | `metadata.toml` | complete |
| 6 | `LEDGER.md` | complete |
| 7 | `VERIFICATION.md` | complete |
| 8 | `PRIORITY_AND_READINESS.md` | this file |
| 9 | `checks/replay_certificates.py` | passes locally and on Hail |
| 10 | `submission/abstract.txt` | complete |
| 11 | `submission/summary.md` | complete |
| 12 | `submission/announcement.md` | draft only, not posted |
| 13 | `submission/alphaxiv.md` | draft only, not submitted |
| 14 | `submission/reviewer-inquiry.md` | draft only, not sent |
| 15 | `submission/reviewer-packet.md` | complete |

Nothing in this package has been submitted, posted or sent.

## Priority and attribution

Earlier work, all cited in the paper:

- **Erdős (1948)** introduced `E(2) = Σ 1/(2^n − 1)` and proved irrationality through arbitrarily long zero blocks.
- **Borwein (1991)** proved irrationality for series `Σ (q^n + r)^{-1}`; the `+1` series here is the signed case.
- **Bailey, Borwein, Crandall and Pomerance (2004)** analysed bit counts of algebraic numbers including the theta square, with leading order `C_0 N / √log N`.
- **Crandall (2012)** computed the googol-th bit of `E(2)` and posed the recurrence of `11`.
- **Campbell, arXiv:2605.24160 (2026, unrefereed, AI-assisted by the author's account)** proves that `11` occurs infinitely often in `E(2)`.
- **Mira Cult** (public, unrefereed): positive lower density of every fixed word on windows `H ≥ N^{7/12+ε}` for the unsigned `E(2)`. The ordinary-series local-atom method that Section 4 adapts to signs is theirs.
- **Captain Sude** (public, unrefereed): unconditional disjunctivity of the unsigned `E(2)`.
- **Halász (1968)** and **Granville–Soundararajan (1999, Cor. 1)**: mean-value theorems for multiplicative functions; external inputs.
- **Reitwiesner (1960)**: nonadjacent form minimality.

**What may be new** (not established): the sign asymmetry of the coefficients as the source of a digit-frequency law; the iterated `1/3` law; the explicit thresholds `k ≥ 16` and `k ≥ 15`; the base-16 classification by sign-dependent prices; the all-period octal separate-source price barrier. In the sources examined we found no earlier statement of any of these. No search proves novelty; the search covered the project's recorded literature audits (including the Phase 41 W2 synthesis audit) and the sources above, not a systematic database search or expert consultation.

## Specialists to approach for independent review (suggestions, not contacted)

- A probabilistic or analytic number theorist familiar with Halász-type mean-value theorems and Poisson–Dirichlet limits for multiplicative functions, for Sections 4 and 6.
- A researcher on digit expansions and normality of Lambert-type and Erdős–Borwein series (the line of Bailey, Borwein, Crandall and Pomerance).
- A researcher on signed-digit and nonadjacent-form carry structure, for Sections 3 and 6.
- A Lean/Mathlib reviewer for the statement-to-declaration correspondence (the kernel checks the declarations, not that they say what the manuscript says).
- The authors of the public notes credited above (Mira Cult, Captain Sude, Campbell), for priority comments only, if the owner chooses to contact them.

## Optional outreach draft (NOT sent)

> Subject: Request for a specialist read of a manuscript on signed Lambert series digits
>
> Dear Professor ___,
>
> I am an independent researcher. I am writing to ask whether you, or someone you would recommend, could look at a 14-page manuscript on binary and power-of-two digit frequencies of the signed Lambert series `Σ 1/(2^{kn}+1)`. The main statements are an iterated one-third law for word frequencies, explicit simple nonnormality thresholds (`k ≥ 16`, and `k ≥ 15` for squarefree indices), a classification of `E_+(8)` in bases `2^ℓ`, `ℓ ≥ 4`, and barrier theorems for base eight. I am most unsure about Section 4 and the Halász-type step in Section 6.
>
> The manuscript was produced in a project that used AI language models extensively for conjecture, proof writing and computation; AI review is not peer review and no human has checked the analytic arguments. Finite carry and coefficient identities and the base-256 statement are verified in Lean 4. The disclosure is on the last page.
>
> I would be grateful for even a short opinion on whether the argument is sound and on priority. I have not submitted the paper anywhere.
>
> With thanks, Christopher Anderson

The owner decides whether, to whom and when anything is sent; this draft has not been sent.
