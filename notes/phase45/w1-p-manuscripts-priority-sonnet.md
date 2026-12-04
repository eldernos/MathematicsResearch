# Phase 45 Campaign XIII Track P: manuscripts and priority audit

Agent `W1-P-Manuscripts-Priority-Sonnet` (Claude Sonnet 5.5), 4 December 2026. Branch `t3/phase45-manuscripts-priority-audit`, research pin `fe02fa5f5837fac2fb73bfb2631565d0c3b98145`.

**Cross-provider AI review is not independent human peer review.** Everything below was written and checked by language models. No human specialist has read any manuscript or proof listed here, and no MathSciNet or zbMATH search was possible. No external submission, upstream pull request or issue was made, and `papers/[0-9][0-9]-*/`, `papers/manifest.toml`, `papers/alphaxiv-records.toml`, `papers/SHA256SUMS` and the release tags are untouched. No benchmark status changes.

Deviation recorded: the delegation asked for `main.tex`; the existing candidate packages use `paper.tex` (and the tooling and READMEs refer to it), so the two new packages follow the siblings.

## P1. Reassessment of the candidate batch

The measurements are of the committed PDFs in this worktree (page counts and SHA-256 re-read with `pypdf`/`sha256sum`). The categories use the vocabulary of `papers/CANDIDATES.md` (2 targeted specialist review; 3 strong candidate for a future public preprint; 4 merits immediate release consideration). Archived manuscripts were not altered.

| Package | Pages | SHA-256 (16) | Maturity | Specialist readiness and remaining gaps | Recommendation |
| --- | ---: | --- | --- | --- | --- |
| `candidate-l-divisibility-chain-v2` (new, P2) | 13 | `4d6164ece658749e` | Complete; new exact check (450,102 assertions); Lean reflection kernel-verified in finite form | Needs a transcendence or automatic-sequences reader and a human check of the Sude comparison; Lean archive of Sude not opened; no second-model review of the Phase 44 repairs | Category 2; first to send for human review (named constant, short proofs) |
| `candidate-i-qseries-automata-v2` (Paper A) | 16 | `4913993ee3311e6b` | Complete; R5 repairs in `ea74ba4`, direct gambler proof added | G1 human reading of one-clock lemmas, G2 audit of multi-clock reductions (AI-reviewed only), G3 priority search; ceiling *b*<sup>*k*</sup> ≤ *d*+1 may be folklore | Category 2 ready; Category 3 gated |
| `candidate-j-automatic-discrepancies-v1` (Paper C) | 19 | `1a59a0cf905885f7` | Complete; exact closed forms; R6 repairs plus `6219ed4` | Human reading of Theorem A and §6; priority search | Category 2 ready; good second package, exact discrepancy values are checkable by a reader |
| `candidate-a-signed-lambert-v2` (Paper D) | 23 | `fbe9fddb2958920f` | Complete but long; replay script `checks/replay_certificates.py` rather than an independent check | Analytic Theorem A (Granville–Soundararajan input, Halász-type phase step) unread by humans; G2 human confirmation of the cited corollary | Category 2; gated Category 3; send after L v2 and Paper C |
| `candidate-h-positive-partitions-v2` (Paper B) | 17 | `6045bf5f5569044e` | Complete; elementary bank rewritten free of the prime number theorem in `6219ed4`; **the new text is unread by any reviewer** | Principal part needs human review; heavy disclosure | Category 2 for the elementary part only; last in the primary batch |
| `candidate-k-multiplicative-lambert-sequel-v1` (Paper E) | 21 | `2df4a26811d4b86b` | Rescoped to proved theorems in `c96b3ff` | G1 human reading of §§3–5 (width law and Theorems A, B) open; sequel to Paper VI | Not a primary-batch paper; owner decision |
| `many-source-lambert-collisions-v1` | no PDF in git | n/a | `paper.tex` (24 KB), ledger, metadata and verification record dated 30 November; Phase 33 rated it Category 4 | Numerical deficit constants unspecified; specialist priority assessment outstanding; **no `paper.pdf` is committed**, so a reader cannot see it without building it | Rebuild a PDF on Hail before any release decision; otherwise unchanged |
| `candidate-m-polynomial-phase-v1` (new, P3) | 12 | `bc7538413da7d1ce` | Complete self-contained exposition; new exact check (36,379 assertions) | Bracket-word specialist for priority; long Fourier and Euler–Frobenius proofs have one model review (R3) only; algorithm exercised to *d* ≤ 3 by the verifier | Category 2 after L, J and A; novelty is the criterion and the exact order, the family is prior art |

**Recommended ordering for human review (not for submission).** (1) L v2, (2) Paper A, (3) Paper C, (4) Paper D, (5) M, (6) Paper B (elementary part), (7) many-source after a PDF is built and its constants are specified, (8) Paper E. This changes the Phase 43 order A, C, D, B only by adding L v2 first and M fifth. No category is promoted: all remain gated on human reading and a priority search, and no repair from Phase 44 has had a second-model re-review.

**Venue suggestions** (indicative, subject to the owner's decision on AI-authored submissions): L v2 to a number-theory venue that handles digit expansions; M to a uniform-distribution or bracket-words venue; Papers A, C to automatic-sequences and discrepancy venues; D and many-source to analytic number theory.

## P2. Candidate L version 2

Package [`papers/candidate-l-divisibility-chain-v2/`](../../papers/candidate-l-divisibility-chain-v2/): `paper.tex`, `paper.pdf`, `references.bib`, `byline.tex`, `independent_check.py`, `README.md`, `VERIFICATION.md`, `PRIORITY_AND_READINESS.md`, `metadata.toml`, `submission/abstract.txt`. [`candidate-l-reciprocal-fermat-v1`](../../papers/candidate-l-reciprocal-fermat-v1/) is untouched.

*Arithmetic Reflection and Exact Digit Laws in Divisibility-Chain Lambert Series.* For a chain 2 ≤ *a*₁ | *a*₂ | … it proves the reflection identity *w*ₖ = *k* + Σ ν(*i*) *b*ⁱ, the counter law, the run bound *t*ₖ ≤ *k* with *t*ₖ = ν₂(*k*+101) in the binary geometric case for 3 ≤ *k* ≤ 154, a carry-free block structure (valid when *w*ₖ + *J* < *B*ₖ, with an explicit overflow example), exact frequencies of all words with counting error *O*_L(log² *N*), sparse support and order caps, ergodicity and atomlessness of the limit measure, and an extreme discrepancy with 27-digit enclosures (*D*∞(2,2) ∈ [0.211806683357029269532497753, …755]). The Lean correspondence is `lambert_chain_reflection`, `lambert_chain_cleared_prefix` and `lambert_chain_prefix_from_tail` (finite statements, R7 clean).

**Priority position (provisional).** Sude's public announcement of 8 September 2026 (four-page PDF read in full; Lean archive not opened) gives the *b* = *c* = 2 block formula and, for P(ν_c(n)), disjunctivity, positive lower frequencies and non-normality. The manuscript therefore claims no priority for those qualitative geometric statements, and says so. Claimed as new: arbitrary divisibility chains, existence and exact series of all word frequencies, counting remainders, ones-frequencies, order caps, ergodicity, atomlessness, *D*∞. Not covered: Sude's general polynomial weights. The classical papers (Golomb, Duverney, Coons, Mahler, Kempner) were not read.

**Hail TinyTeX receipt.** Throwaway `/tmp/cand-build.*`, `pdflatex`, `bibtex`, `pdflatex` ×2, `SOURCE_DATE_EPOCH=1796342400 TZ=UTC`: **13 pages**, 522,342 bytes, SHA-256 `4d6164ece658749e8a76d41a1b3412a5217acd96dd28a6ea3c178294bb3e4bcc`, 0 undefined references, 0 undefined citations, no BibTeX warnings, 0 overfull boxes, one harmless underfull box in the bibliography. First-page text extraction was checked. Independent check: `python -I -B independent_check.py`, about 26 s, exit 0, 450,102 assertions.

## P3. Candidate M version 1

Package [`papers/candidate-m-polynomial-phase-v1/`](../../papers/candidate-m-polynomial-phase-v1/): same file set as P2.

*Exact Finite Orders of Normality in Polynomial-Phase Digit Sequences* (GF-341). Self-contained proofs of: the limit law as a polytope volume (Weyl, Fejér kernels, Newton rows); the iff divisibility criterion at *d*+1 offsets via the slice mass and Euler–Frobenius polynomials, including the separate binary argument; the prime-power bound *d* + ⌊*d*/2⌋ with the (2,4), *L* = 7 hand proof of non-sharpness; degree one has order exactly 1 (a short pair-law proof for all *b*); every real cubic with irrational leading coefficient has order exactly 4 in base 3, with the witness *F*₅(00000) = (121 − 162δ)/1944 < 3⁻⁵ at δ = 1/√2; the cutoff (5) and the exact algorithm; the grid enclosure *G*_L ≤ *D*∞ ≤ *G*_L + 2*b*⁻ᴸ; worked tables (consecutive-length uniformity for *b* = 2…12, *d* = 1…10; four certificate rows; finite measurements, labelled as such); the three Lean declarations; open questions.

**A presentational point found by the independent check.** The certificate rows *F*₄(0000) = 13/6 − 3δ and *F*₃(000) = δ/2 − 23/72 are the reductions at δ² = 1/2 of quadratics in δ valid on a chamber: *F*₄(0000) = 7/6 − 3δ + 2δ² (binary quadratic) and *F*₃(000) = −7/36 + δ/2 − δ²/4 (ternary quadratic), while *F*₅(00000) = (67 − 162δ + 108δ²)/1944. They are not linear in δ for general δ; evaluating the displayed linear forms at another δ gives a false mismatch (a first draft of the check script did exactly this, and a direct comparison with the polygon area showed it). The manuscript states the reduction explicitly (Table 3 caption). No statement of the Phase 44 note is wrong; the note says "with δ = 1/√2".

**Not reproduced.** The binary-quartic value *F*₅(00000) = 1/32 and the polytope algorithm in dimension ≥ 4 (only *d* = 2 polygon recomputation and slice-formula comparisons were done here).

**Priority (provisional).** The family is prior art (Adamczewski–Konieczny, *Bracket words*, Trans. AMS 376 (2023) 4979–5044, whose polynomial subword-complexity theorem already gives non-disjunctivity; journal data confirmed on 4 December 2026, paper not read in detail). Leads not read: Hofer–Ramaré, Mukhopadhyay–Ramaré–Viswanadham, Madritsch–Tichy, Davenport–Erdős; Janson (identification confirmed). Submitted for priority review: the divisibility criterion, the prime-power bound with non-sharpness, order 4 for all real cubics in base 3, the exact order algorithm.

**Hail TinyTeX receipt.** Same recipe: **12 pages**, 502,428 bytes, SHA-256 `bc7538413da7d1ce98c13650a8186ea3ba018efbfdb2871280767b80309cc1a1`, 0 undefined references and citations, no BibTeX warnings, `paper.log` free of warning lines. (A first build produced `T1/lmr/m/scit` font warnings from small caps inside italic theorem text; fixed with `\upshape`.) Independent check: about 4 s, exit 0, 36,379 assertions; it audits its own source for floats and true division and imports no project module. Page images were not inspected (no PDF rasteriser on the host).

Hail cleanup: `/tmp/cand-build.*`, `/tmp/paper_b64.txt.*`, `/tmp/M-cand.tar` and `/tmp/L2-cand.tar` were removed; none remains.

## P5. GF-101 priority audit (the question labelled "Phase 45 Q70")

The repository contains no definition of "Q70" (a search of `notes/` and `docs/` finds only Phase 44 labels), so this section answers the question as delegated: *what is previously known, what is new or strengthened, and what priority uncertainty remains for GF-101.*

**The claim.** GF-101: given a computably presented ordered real closed field *K* with a uniformly computable real embedding, one algorithm selects a computable transcendental *x* over *K* with partial quotients in {1, 2} such that every real algebraic over *K*(*x*) outside *K* is absolutely normal; uniform iteration from the real algebraic numbers gives a computably presented real closed field of countably infinite transcendence degree, every transcendental element of which is absolutely normal. Evidence label: **Paper proof**, with **External input** Baker–Banaji (Math. Ann. 392 (2025), polynomial Fourier decay for pushforwards, Theorem 1.2) and real closed field quantifier elimination. Scope limits: no uniform effective onset for the discrepancy estimate; absolute normality of the starting field's irrational algebraic constants remains open. "Absolutely normal" (all integer bases) implies simple normality in each base, so the simply-normal statement is a corollary rather than a separate result.

**Previously known (per this and earlier audits; sources read are marked in `notes/phase29/paper16-end-to-end-audit.md`).**

- *Existence of normal numbers with bounded partial quotients:* Kaufman 1980 (alphabets with Hausdorff dimension above 2/3, i.e. at least three digits), Queffélec–Ramaré 2003 (alphabet {1, 2}, via Fourier decay above dimension 1/2), Jordan–Sahlsten 2016 (Gibbs measures), Hochman–Shmerkin 2015 (almost-everywhere β-normality for quasi-product measures), Montgomery 1994 Problem 45 with Baker's remark, the 2006 survey of Queffélec which states that no *explicit* normal number with bounded partial quotients was then known. All of these are non-effective as stated.
- *Computable absolutely normal numbers:* Turing's unpublished algorithm (as reported by Becher–Figueira–Picchi), Levin 1999, Becher–Figueira 2002, Becher–Heiber–Slaman 2013 (polynomial time), Figueira–Nies 2015, Lutz–Mayordomo 2021. These produce digit expansions and do not control partial quotients.
- *Computable and continued-fraction normal:* Scheerer 2017, Becher–Yuhjtman 2019, Becher–Madritsch 2021/22. Continued-fraction normality forces unbounded partial quotients, so these sit on the opposite side of the comparison.
- *Neighbouring notions found in 2026 searches:* Manai, *Transcendence Meets Normality* (arXiv:2508.09319, Aug.–Oct. 2025): "transcendentally normal" numbers, i.e. *p*(*x*) normal for every nonconstant integer polynomial *p*, with an explicit Sierpiński-covering construction. This concerns polynomial images of one number, with no bounded quotients, no field structure and no computable real closed field; it is a different statement from GF-101 and should be cited as nearby. Miller–Ocasio González, *Degree spectra of real closed fields* (arXiv:1807.07489): computability structure of real closed fields, with no normality statement. Brown–Moran–Pearce, Moran–Pearce and Schmidt 1960–62 concern the set of bases to which a number can be normal. Martin, *Absolutely abnormal numbers* (arXiv math/0006089), concerns the opposite phenomenon.

**What is new or strengthened by GF-101, relative to the above.**

1. *Effectivity at cap two:* a computable *x* with all partial quotients in {1, 2} that is absolutely normal. Each known existence route (Kaufman, Queffélec–Ramaré) is a measure-existence argument, and the 2006 survey records the absence of explicit examples. This is the headline and the one most sensitive to priority.
2. *Relative selection:* the normality is not only of *x* but of every real algebraic over *K*(*x*) outside *K*, for an arbitrary computably presented real closed *K*; this needs Fourier decay for algebraic pushforwards (the External input of Baker–Banaji, which postdates the older searches).
3. *The field tower:* uniform iteration gives a computably presented real closed field of infinite transcendence degree all of whose transcendental elements are absolutely normal. No source found in the searches states anything of this shape.
4. *The pointwise joint rate:* the associated discrepancy rate *o*(*N*<sup>−1/2</sup>(log 2*N*)<sup>*d*+3/2+ε</sup>) for fixed *d*-tuples is recorded in the principal manuscript (Paper XVI v2), not re-audited here.

**What is not new, or is weaker than it may look.** Existence of cap-two normal numbers (and of non-effective fields of this kind) is classical or follows from the known tools; computable absolute normality is classical; the effective-onset gap means the algorithm does not give a *rate* that can be checked at a given stage; and Lebesgue-typical numbers already have all algebraic functions normal, so the content is the combination of cap two, computability and field closure.

**Remaining priority uncertainty.**

- A human search of MathSciNet and zbMATH (2006–2026) is required and was not done by any agent; the repository's own mandatory gate (Phase 29) says the same. Names to include: Becher, Slaman, Bugeaud, Scheerer, Madritsch, Yuhjtman, Levin, Kristensen, Figueira, Nies, Lutz, Mayordomo, Hochman, Shmerkin, Queffélec, Ramaré, Jordan, Sahlsten, Baker, Banaji, Manai.
- Kaufman 1980 and Queffélec–Ramaré 2003 were not read at the source (paywall and HTTP 403 in earlier passes); the exact hypotheses and whether any constant is effective come from secondary reading.
- It is possible that a specialist already knows an effective version of the Queffélec–Ramaré selection (for example inside the Becher–Slaman school), which would reduce item 1; an effective version of Baker–Banaji for specific IFS would affect items 2–4.
- The names "Grigorieff" and "Pearce–Crump" in the delegation could not be located by web searches on 4 December 2026 (the closest results were Brown–Moran–Pearce on bases and Pearce-related normal-number literature). They are not cited and nothing in this audit depends on them; a human should supply the reference if it exists.
- The cap-two computable normal number is a corollary-level statement that answers the 2006 "no explicit example" remark only if "computable by a selection algorithm" counts as explicit, which is a judgment for specialists.

**Verdict.** Provisional only: the ingredients are prior art, the effective cap-two selection, the relative form and the field tower appear new relative to everything found, and priority cannot be asserted until the human search. No benchmark status is affected.

## P6. Registration

`papers/CANDIDATES.md` has a new "Phase 45 updates" section registering `candidate-l-divisibility-chain-v2` (13 pages, `4d6164ec…`) and `candidate-m-polynomial-phase-v1` (12 pages, `bc753841…`) alongside the reassessed batch. `papers/manifest.toml` and `papers/alphaxiv-records.toml` are not changed (the guardrail forbids it, and the new packages are unreleased candidates).

## Limits of this report

Written proofs are not formal proofs; the Lean statements are finite identities and inequalities. The check scripts support the exact arithmetic of the tables and the stated identities, and no finite digit statistic was used as evidence for a limit. The two new manuscripts have had no second-model review. Cross-provider AI review is not independent human peer review, and priority assessments here are provisional.
