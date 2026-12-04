# Verification and reproduction — Candidate L, version 2

**Status on 4 December 2026.** Unreleased candidate for independent mathematical review. Notes and Lean module pinned to `fe02fa5f5837fac2fb73bfb2631565d0c3b98145`. Written by the Phase 45 agent `W1-P-Manuscripts-Priority-Sonnet` (Claude Sonnet 5.5). [Metadata](metadata.toml).

**Cross-provider AI review is not independent human peer review.** Everything in this package was produced and checked by language models. No human specialist has reviewed the manuscript.

## 1. The PDF

`paper.pdf` was compiled **on Hail** (no WSL) from `paper.tex`, `byline.tex` and `references.bib` in a throwaway directory under `/tmp` (deleted afterwards). Tools: TinyTeX in `~/.TinyTeX/bin/x86_64-linux`. The PDF was returned as gzip and base64 over SSH, not by `scp`.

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
| Pages | **13**, US Letter |
| Size | 522,342 bytes |
| Undefined references / citations | **0 / 0** |
| BibTeX warnings | none |
| Overfull boxes | **0** (one harmless underfull in the bibliography) |
| SHA-256 of `paper.pdf` | `4d6164ece658749e8a76d41a1b3412a5217acd96dd28a6ea3c178294bb3e4bcc` |

If `paper.tex` or `references.bib` change, rebuild and replace the hash. Page 1 was checked by text extraction (title and abstract). No page image was inspected for clipping beyond the log checks; a reader should look at the rendered displays.

## 2. What is kernel-verified, and what is not

Three declarations in `NormalityChecker/ArithmeticBalance.lean` (0-indexed levels): `lambert_chain_reflection` (for `StrictMono a`, `0 < a 0`: the cleared Lambert numerator equals `k+1 + Σ chainDivisorCount a i · b^i`), `lambert_chain_cleared_prefix` and `lambert_chain_prefix_from_tail` (over `x : ℚ`; its hypothesis `0 ≤ T < 1` is the tail enclosure). Review R7 of Phase 44 found each statement true, nonvacuous and standard-axiom clean. **Kernel-verified covers exactly these hypotheses.** The infinite-series tail enclosure, the cyclic-step lemma, the counting estimates, the support bound, the caps, ergodicity, atomlessness and the existence and value of *D*∞ are **written proofs**. This package ran no `lake build`.

## 3. Reproducing the finite certificates

```sh
python3 -I -B papers/candidate-l-divisibility-chain-v2/independent_check.py
```

Standard library only; integers and `Fraction`; the script parses its own source to confirm that it contains no float, true division, `math`, `eval` or `exec`, and **imports no project verifier**. Result on the Windows host: about 26 s, exit status 0, **450,102 assertions**, ending `all independent checks passed`. It checks the prefix law and reflection identity, `t_k = ν₂(k+101)` for 3 ≤ k ≤ 154 (a_n = 2ⁿ, b = 2), the carry-free block identity (including the overflow case at (2,2), k = 1, J = 3), the cyclic step, occurrence counts for N ≤ 4096, the tabulated digit laws (ones-frequencies for 2ⁿ, 3ⁿ, (n+1)!, and m₁ = 50), the support bounds, caps and waiting times, and the five 27-digit *D*∞ enclosures of Table 1 of the paper.

## 4. Not verified

Not re-reviewed by a second model after the Phase 44 repairs; no human specialist read; the classical literature was not read (see [PRIORITY_AND_READINESS.md](PRIORITY_AND_READINESS.md)); no MathSciNet/zbMATH search; no Lean build in this package. Finite digit statistics, where present, are finite measurements only.
