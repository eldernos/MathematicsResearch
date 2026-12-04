# Verification and reproduction — Candidate L, version 2

**Status on 4 December 2026.** Unreleased candidate for independent mathematical review. Notes and Lean module pinned to `fe02fa5f5837fac2fb73bfb2631565d0c3b98145`. Written by the Phase 45 agent `W1-P-Manuscripts-Priority-Sonnet` (Claude Sonnet 5.5) and revised after the Phase 45 cross-provider review R6 ([`notes/phase45/r6-review-p-manuscripts-sol.md`](../../notes/phase45/r6-review-p-manuscripts-sol.md)). [Metadata](metadata.toml).

**Cross-provider AI review is not independent human peer review.** Everything in this package was produced and checked by language models. No human specialist has reviewed the manuscript.

## 1. The PDF

`paper.pdf` was compiled **on Hail** (no WSL) from `paper.tex`, `byline.tex` and `references.bib` in a throwaway directory under `/tmp` (deleted afterwards). Tools: TinyTeX in `~/.TinyTeX/bin/x86_64-linux`. The source was streamed over SSH and the PDF returned as gzip and base64, not by `scp`.

```sh
set -eu
export PATH="$HOME/.TinyTeX/bin/x86_64-linux:$PATH"
export SOURCE_DATE_EPOCH=1796342400 TZ=UTC
d=$(mktemp -d /tmp/cand-build.XXXXXX)
cp paper.tex byline.tex references.bib "$d/"
cd "$d"
pdflatex -interaction=nonstopmode -halt-on-error paper.tex
bibtex paper
pdflatex -interaction=nonstopmode -halt-on-error paper.tex
pdflatex -interaction=nonstopmode -halt-on-error paper.tex
pdfinfo paper.pdf
grep -n "undefined\|Overfull\|Underfull\|Missing character\|Warning" paper.log
```

| Check | Result |
|---|---|
| Pages | **17**, US Letter |
| Size | 550,672 bytes |
| Undefined references / citations | **0 / 0** |
| BibTeX warnings | none |
| Overfull boxes | **0** (one harmless underfull in the bibliography) |
| SHA-256 of `paper.pdf` | `a50ef98c5d57a296e7789ab74fa5c4afc8e8985273136dab8db169700c940001` |

The SHA-256 of the pulled bytes was recomputed locally and agrees with the value computed on Hail; the page count was re-read from the local file. If `paper.tex` or `references.bib` change, rebuild and replace the hash. Page text was inspected by text extraction (theorem statements, the new corollary and proposition, the priority section). No page image was inspected for clipping beyond the log checks; a reader should look at the rendered displays.

## 2. What is kernel-verified, and what is not

Three declarations in `NormalityChecker/ArithmeticBalance.lean` (0-indexed levels): `lambert_chain_reflection` (for `StrictMono a`, `0 < a 0`: the cleared Lambert numerator equals `k+1 + Σ chainDivisorCount a i · b^i`), `lambert_chain_cleared_prefix` and `lambert_chain_prefix_from_tail` (over `x : ℚ`; its hypothesis `0 ≤ T < 1` is the tail enclosure). Review R7 of Phase 44 found each statement true, nonvacuous and standard-axiom clean. **Kernel-verified covers exactly these hypotheses.** The infinite-series tail enclosure, the cyclic-step lemma, the counting estimates, the support bound, the caps, simple nonnormality, ergodicity, atomlessness and the existence and value of *D*∞ are **written proofs**. This package ran no `lake build`.

## 3. Reproducing the finite certificates

```sh
python3 -I -B papers/candidate-l-divisibility-chain-v2/independent_check.py
python3 -I -B -O papers/candidate-l-divisibility-chain-v2/independent_check.py
```

Standard library only; integers and `Fraction`; the script parses its own source to confirm that it contains no float, true division, `math`, `eval` or `exec`, and **imports no project verifier**. The checker uses its own `ok` predicate rather than `assert`, so `-O` runs the same checks. Result on the Windows host: about 16 s, exit status 0, ending `all independent checks passed`, with the following **current-replay** counts:

| Section | Count |
|---|---:|
| (chain, base, level) triples: prefix law, reflection identity, floor, concatenation, counter law, run bound, *t*ₖ from digits and from *u*∞ (ten chains, six bases) | 426 |
| carry-free block identities, plus the overflow control at (2,2), *k* = 1, *J* = 3 | 824 |
| cyclic-step triples against brute-force window counts | 408 |
| (chain, word, *N*) instances, *N* ≤ 4096, each tested against the elementary and the logarithmic count bound | 349,850 |
| seed and support instances; schedule instances | 580; 593 |
| (chain, base, level) and (chain, base) instances for simple nonnormality (729 chains × bases 2, 3, 4) | 29,889 |
| **total predicate evaluations** | **907,735** |

The rows count instances (each instance evaluates several predicates); the total counts predicate evaluations, not independent proof steps; some are routine sanity predicates (for instance that a mass table sums to *a*_K). The replay contains genuine comparisons between independently computed finite objects: recurrence numerators against separately enclosed floors of direct rational sums, and the cyclic edits against brute-force histograms. It also checks *t*ₖ = ν₂(*k*+101) for 3 ≤ *k* ≤ 154 (*a*ₙ = 2ⁿ, *b* = 2), the tabulated digit laws, the support bounds, caps and waiting times, the five 27-digit *D*∞ enclosures of Table 1 of the paper, the level-by-level facts and bias enclosures behind the simple-nonnormality corollary, and the exact one-count remainder for (2,2), *N* ≤ 2¹⁶ (maximum at *N* = 29,045, strictly between 3.4771 and 3.4772; proof bounds 407 and 164 at that *N*, 514 and 186 at *N* = 2¹⁶ and the coarse form 1087).

**Inherited, not replayed here.** The earlier Phase 44 verifier recorded 232 prefix levels, 269 cyclic triples and 933,888 count instances for a different bank and cutoff. Those figures appear in the manuscript's replay ledger only as inherited. The R6 review replayed this checker on Hail and counted 450,102 evaluations for the earlier version; the counts above are for the revised checker.

## 4. Not verified

Not re-reviewed by a second model after the Phase 44 repairs and the Phase 45 revision; no human specialist read; the classical papers (Kempner, Golomb, Duverney, Coons) were not read by the writing agent and are described from the Phase 45 notes and R6 (see [PRIORITY_AND_READINESS.md](PRIORITY_AND_READINESS.md)); no kernel replay of Sude's Lean archive; no MathSciNet/zbMATH search; no Lean build in this package. Finite digit statistics, where present, are finite measurements only.
