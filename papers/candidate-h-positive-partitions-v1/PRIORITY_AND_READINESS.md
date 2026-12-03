# Priority assessment and release readiness — Candidate H

[paper.tex](paper.tex) · [LEDGER.md](LEDGER.md) · [VERIFICATION.md](VERIFICATION.md). Pinned to Phase 41 `b4c8865f9730b58d84492848d8964e804d87f74b`. **Cross-provider AI review is not independent human peer review.** Nothing here has been sent to anyone.

## 1. One-page plain summary

**The question.** The series `log 2 = Σ 1/(n·2ⁿ)` has terms with odd denominators. Can we group the terms, using each exactly once, into finite groups whose sums are all dyadic rationals (denominator a power of 2), and how far out must the groups reach? `M_N` is the largest index needed to finish every group that contains one of the first `N` terms.

**What is proved (paper-level, one lemma awaiting independent checking).**
- A single such grouping exists with `M_N ≤ N · exp(C · log N / log log N)` for every `C > 2 log 2`. That is `N^(1+o(1))`: almost linear. Earlier in this project the best bounds were `16N²` (fully machine-checked in Lean) and `64 N^(3/2)` (using a deep theorem of Dias da Silva and Hamidoune).
- Every such grouping needs `M_N ≥ N(log₂N − 2 log₂log₂N − O(1))`. The gap to the upper bound is a factor `N^{o(1)}`; whether `O(N log N)` is attainable is open, and `2 log 2` is not claimed optimal.
- The engine is a subset-sum theorem for the sequence `B^m/m` modulo a prime `p`: a window of only `exp(C log p/ log log p)` consecutive `m` (far shorter than `√p`) already makes every residue a subset sum, for **every** nonzero `B`. The proof: if some target were missed, Fourier analysis forces a few consecutive terms of a geometric progression to be tiny modulo `p`; a determinant argument forces them to satisfy an exact integer recurrence; that pins the ratio into a small set, and a divisor count then contradicts the many surviving indices.
- Side results: native radix-6 partitions for the odd rows of `log 3` and `L(1,χ₈)`; no partition of `Σ 1/(n! bⁿ)` in any radix (a Størmer-type obstruction); and the odd part of the denominator of the unfinished part is the same for every grouping and has about `0.72 N` to `1.44 N` bits, so a better closing index cannot shrink it.

**What is not claimed.** Nothing about the digits of `log 2` (no normality, no digit frequencies, no finite-state dimension). Exponent one does not give `N log N`. The result concerns partitions of one specific series.

**What could be wrong.** The bank theorem's proof is the single new, delicate step. It was re-derived by cross-model reviewers, by one completed cross-provider AI reconstruction (`S0-Audit-Bank-Log-Gemini`, `notes/phase42/s0-audit-bank-log-gemini.md`, commit `becdbe4`, `sound with explicit minor repairs`) and by the author of this manuscript, but not by a human specialist; cross-provider AI review is not independent human peer review. If it failed in a quantitative step, Theorem A would fall back to the `3/2` result (which depends only on a classical theorem) or the machine-checked `16N²`.

## 2. Historical-priority assessment (additive combinatorics)

**Caveat.** A failed search does not establish novelty. The assessment below was made from the repository record, the bibliographic checks listed in LEDGER.md and a small number of web queries. No zbMATH or MathSciNet search was possible from this environment, and no specialist was consulted.

### Classical material this paper builds on, not claims of novelty
- Subset sums and restricted sums in `ℤ/p`: Cauchy–Davenport (Davenport 1935), the Erdős–Heilbronn problem (1964) and its resolution by Dias da Silva–Hamidoune (1994, Bull. London Math. Soc. 26, 140–146). Nathanson's book (GTM 165) is the standard exposition. **The primary DdSH article has not been opened.**
- Fourier inversion for subset-sum covering, divisibility of determinants of rank-one-mod-`p` matrices, pigeonholing of small-height polynomials, Gauss's lemma and divisor bounds: standard techniques; none is claimed new.
- Størmer's theorem on consecutive smooth integers (1897; Lehmer 1964): classical.
- The counting-only `√p` window (Theorem D(c)) is a direct consequence of sharpness of the Dias da Silva–Hamidoune bound for arithmetic progressions and is not presented as new.

### Candidate new contributions (provisional)
1. **Theorem B**, a base-uniform subset-sum bank for `B^m/m` on a window of length `exp(C log p/log log p)`: not located in the sources examined. Related literature (not the same statement): short-interval character and exponential sums with geometric parameters (Bourgain and others), subset-sum problems over finite fields via additive characters. A specialist in exponential sums may know a short-window bound for `m ↦ g^m/m` that implies or supersedes this; the note behind BA-119 records that none was known to the authors.
2. **Theorem A**, the `N^{1+o(1)}` positive dyadic partition of `log 2`, a problem posed inside this project; not located in the literature. The problem itself looks nonstandard, so the lack of antecedents is not strong evidence of novelty or importance beyond the bank theorem.
3. **Theorem C**, the lower bound `N(log₂N − 2 log₂log₂N − O(1))`: elementary (primes in a short band plus counting); likely new only as a statement about this specific problem.
4. **Theorem F**, odd-denominator conservation: elementary (Lean-checked); its content is the interpretation, not the algebra.
5. **Theorem E(c)**, factorial impossibility: a short application of Størmer's theorem; the same circle of ideas (consecutive smooth numbers and denominators of partial sums of `Σ 1/n!`) may already exist for related questions.

### Within-repository antecedents
GF-204 (Phase 38: `M_N ≤ N 2^{N−1}`), GF-221 (`2^{O(N/log log N)}`), GF-232 (Phase 40: `16N²` Lean-verified, `384 N^{3/2}`), GF-246 (Phase 41: constant `64`, general-radix criterion), GF-245 (Phase 41: the subpower bank). The paper cites none of these by phase name; its body is self-contained.

### Search record
- Web queries run for this assessment (standard mode, one pass each): (i) the Dias da Silva–Hamidoune citation (confirmed bibliographic data and the statement `|Σ_h(A)| ≥ min{p, h(|A|−h)+1}` from papers citing it; primary not opened); (ii) Lehmer 1964 (confirmed via Project Euclid metadata and DOI); (iii) Rosser–Schoenfeld 1962 (confirmed metadata and DOI); (iv) "subset sums cover `F_p`, sequence `g^m/m`, short interval, uniform in the base" (only adjacent literature found: short-interval exponential sums, sums over consecutive powers of a fixed element, `k`-subset sum problem over finite fields; nothing stating Theorem B); (v) "partition of the `log 2` Taylor series into finite blocks with dyadic sums" (nothing relevant found).
- **Not done:** zbMATH/MathSciNet, Google Scholar, arXiv listing search by category (`math.NT`, `math.CO`), reference trails from papers on exponential sums over short segments of consecutive powers and with `g^x/x`-type phases, examination of public repositories (including Mira Cult's gists and Captain Sude's repositories) for this candidate.

## 3. Suggested specialist readership

1. **Additive combinatorics of subset sums in `ℤ/p`** (restricted sumsets, Erdős–Heilbronn-type problems, complete sequences): to confirm that Theorem B is not a corollary of known covering results and to review Steps 1–2.
2. **Exponential sums and analytic number theory over finite fields** (short-interval and Weil-type bounds for sequences like `g^m/m`): to judge whether known exponential-sum bounds on windows below `√p` imply the bank theorem, and to review the determinant/recurrence step.
3. **Arithmetic of series and denominators** (Størmer-type results, `p`-adic valuations of partial sums, Lean/formalization): for §§8–9.

## 4. Optional outreach draft — NOT SENT

> Not sent, not to be sent without the owner's explicit approval. `[Name]` and `[their paper]` are placeholders; no real address is given.
>
> Subject: A question about short-window subset sums of `B^m/m` modulo `p`
>
> Dear `[Name]`,
>
> Your work on `[their paper: a specific paper on subset sums or on exponential sums with geometric phases modulo p]` is close to a question that arose in an AI-assisted project on partitions of the series for `log 2`. The claim I would like to ask about is this. For every `C > 2 log 2`, all large primes `p`, all nonzero `B ∈ F_p` and every `H` with `exp(C log p/log log p) ≤ H < p/2`, the subset sums of the `H` residues `B^m/m`, `H ≤ m < 2H`, fill `F_p`. The proof is elementary (Fourier inversion, a determinant argument giving an integer recurrence for a short geometric progression, a count of ratios and a divisor-bound), written out in full in the attached note. It has been checked only by AI models, not by a human referee.
>
> Do you know of a known bound for exponential sums over `m ↦ g^m/m` on a window shorter than `√p` that would give this result (or contradict it)? I would be grateful for any pointer, and for a view on whether Step 3 of the proof (the integer determinant argument) is sound.
>
> With thanks,
> Christopher Anderson (Independent Researcher; corrections via the repository issue tracker)

## 5. Release-readiness classification

**Classification: Provisional Category 3 — compiled unreleased candidate, ready for specialist review only; NOT cleared for external release, submission, alphaXiv posting or announcement.** (The repository's Candidate H entry in [CANDIDATES.md](../CANDIDATES.md) already uses this classification; the section labels P5/P6 of the Phase 42 plan were not available to me, so the criteria applied are listed explicitly.)

| Criterion | Status |
|---|---|
| Complete package (paper, PDF, bib, ledger, verification record, priority file) | **Met** |
| PDF builds on Hail with 0 undefined references/citations | **Met** (13 pages) |
| Every headline theorem has exactly one evidence label | **Met** |
| Scope discipline (not a digit/normality theorem; exponent one ≠ `N log N`; `2 log 2` not optimal) | **Met** |
| Kernel-verified portion limited to what Lean states | **Met** (`16N²`, prime-support and conservation lemmas) |
| Cross-provider AI reconstruction of the bank lemma | **Met** (`S0-Audit-Bank-Log-Gemini`, commit `becdbe4`: `sound with explicit minor repairs`; AI review, **not** independent human peer review) |
| Primary-source check of DdSH, Størmer/Lehmer, PNT/Rosser–Schoenfeld statements | **NOT met** (primary texts not opened) |
| Human specialist review | **NOT met** |
| Exhaustive prior-art search | **NOT met** |
| `papers/manifest.toml`, tags, release artifacts | Untouched by design |

**Baseline boundary.** `paper.tex` is intentionally pinned to the verified Phase 41 baseline `b4c8865` (so its statement that a polylogarithmic bank bound is open reflects that baseline). It deliberately excludes later Phase 42 Track C work ([`notes/phase42/w1-partitions-astra.md`](../../notes/phase42/w1-partitions-astra.md), commit `2202e53`, polylogarithmic banks), which has not been reviewed for this manuscript.

**Blocking items for any external release:** (1) the bank lemma is read and confirmed by a human specialist (the cross-provider AI reconstruction of commit `becdbe4` is complete but is not a substitute); (2) primary check of the DdSH statement; (3) at least one human read of Steps 3–5 of Section 3; (4) a fuller literature search. If (1) fails (a human-found gap), restrict the paper to Theorems C, D, E(c) and F and the `3/2` partition (which depend only on DdSH and classical inputs) and remove Theorems A, B and E(a).
