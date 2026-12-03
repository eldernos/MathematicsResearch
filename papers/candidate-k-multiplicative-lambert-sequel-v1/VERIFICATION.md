# Verification and reproduction — Candidate K (Paper E)

**Status on 3 December 2026 (after the Phase 43 Campaign IX repair pass `Repair-P3-PaperE-VIIv2-Sonnet`, which answered the R5 cross-provider review `notes/phase43/r5-review-u-p1-p3-gemini.md`).** Unreleased candidate for independent mathematical review. In the repair the front-page theorems were rescoped to the fully proved results (Theorems A–E); the route-only results are now *companion statements* in §9 of the manuscript. Source revision pinned to the Phase 42 full-gate commit `20df915da5b16ba7548c9eaa8d7c7234adaefd30` (receipt `b25ee4f`). `git diff 20df915 428e434 -- NormalityChecker` is empty, so the Lean sources on the Phase 43 baseline `428e434` are byte-identical to the pin.

**Cross-provider AI review is not independent human peer review.** Everything in this file was produced and checked by language models. No human specialist has reviewed the manuscript.

## 1. The PDF

`paper.pdf` was compiled **on Hail** (ssh alias `hail`, no WSL) from `paper.tex`, `byline.tex`, `references.bib` and `../common/preamble.tex` in a clean temporary directory `/tmp/phase43-p3-repair` on Hail (`e/` for the paper, `common/` for the preamble; deleted after the copy-back):

```sh
export PATH="$(echo ~/.TinyTeX/bin/*):$PATH" SOURCE_DATE_EPOCH=1795547923 FORCE_SOURCE_DATE=1 TZ=UTC
pdflatex -interaction=nonstopmode -file-line-error paper.tex
bibtex paper
pdflatex -interaction=nonstopmode -file-line-error paper.tex
pdflatex -interaction=nonstopmode -file-line-error paper.tex
pdfinfo paper.pdf
grep -c -E 'undefined (references|citations)|Reference .* undefined|Citation .* undefined' paper.log
grep -c Overfull paper.log
```

| Check | Result |
|---|---|
| Pages | **21** (US Letter) |
| Undefined references / citations | **0 / 0**; no `??` in the extracted text |
| BibTeX warnings | **0** (22 entries; `Hooley94` and `TZ` are now `@article` records, `Khale` carries the author's first name) |
| Overfull boxes | **0** |
| Underfull boxes | 26, cosmetic |
| LaTeX warnings of any kind in `paper.log` | **0** |
| SHA-256 of the committed `paper.pdf` | `2df4a26811d4b86b0330191381d91e3cf9b5959393c0a462017de9d05ab5048e` (identical on Hail and after `scp` to the worktree) |

The R5 repair also removed all bare `LL` tokens (now `\LL`), the empty `\widehat{\ }` accent (now `\widehat P_{N,H}`) and the undefined `Z_t` (now `Z_n`, defined in `rem:Rb`), and unified the nonprincipal character mod 4 as `χ_{-4}`. `pdftotext` shows no `??` and no bare `LL`. The build used a fixed `SOURCE_DATE_EPOCH` (the PDF creation date reported by `pdfinfo` is that fixed value). The PDF was not rebuilt twice to compare hashes, so **byte-for-byte reproducibility is not claimed**. Text, theorem numbering and references are reproducible.

## 2. Mechanical checks

| Check | Command | Result |
|---|---|---|
| Lean pins | for each `\lean{File}{line}{name}`, `git show 20df915…:NormalityChecker/File.lean` and test that line `line` contains the declaration name | **15 / 15** resolve, 0 mismatches |
| Independent finite checks | `python -B -I independent_check.py` | all checks PASS (below) |
| Portal | `python -B scripts/portal.py check` | passes |
| Release checks | `python -B papers/check_release.py --require-all` | passes (15 manuscripts; this candidate is not in the manifest and is untouched by it) |
| Whitespace | `git diff --check` | clean |

### `independent_check.py` (standard library; deterministic; ≈ 5 s)

* `r₂(n) = 4 (1*χ₄)(n)` for `n ≤ 4000` by brute-force lattice count.
* `Σ χ₄(m)/(2^m − 1) = Σ c(n)/2^n` to better than `1e-17` (exact rationals; `m ≤ 60`, `n ≤ 1200`).
* `θ₃(1/2)² = 1 + 4 L_{χ₄}(2)` to `1e-12` (value `4.532372014258974`).
* The Landau–Ramanujan constant recomputed from the paper's Euler product (eq. `Cchi`, primes up to `4·10⁶` plus a tail estimate) is `0.7642236538`, matching `0.7642236535892206` to `3·10⁻¹⁰`.
* `r_Q = w (1*χ_Δ)` for the class-number-one forms `Δ ∈ {−3, −4, −7, −8}`, `n ≤ 1500`.
* `δ* = 1/(1 + log 2) = 0.590616`.
* The digit-window lemma (`lem:digitwindow`) on 1770 admissible random instances in radices 2, 3, 10 against exact rational arithmetic.
* `1111` does not occur in the support-indicator word of `c_{χ₄}` for `n ≤ 10⁵`, and `n ≡ 3 (mod 4)` is never in the support.
* Cubic character modulo 7: `c(n) = 0` iff some prime with `χ(p) ≠ 1` has `v_p(n) ≡ 2 (mod 3)` (divisor-sum cross-check for `n ≤ 3000`); `χ(2) ≠ 1` so `n ≡ 4 (mod 8)` is never in the support; the longest supported run for `n ≤ 2·10⁵` is `7`; support density `0.75041` (finite measurement).

**These are finite certificates and exact identities on finite ranges.** They do not prove any asymptotic statement and are not evidence for an asymptotic constant. **Not rechecked by this package:** the numerical class-group factors (`1.362117` for `Δ = −23`, `1.382286`, `1.531999`, `1.588879`), the constant `C_η = 2.4185…` for Euler's square, the enclosure of `Σ p⁻²`, and the `η(12τ)²` eigenform input. They are carried over from the pinned Phase 21–22 and Phase 26 notes.

## 3. What is kernel-verified, and what is not

Only the 15 declarations in the directory of [`LEDGER.md`](LEDGER.md) §3 are cited as Lean. They are finite inequalities and counting statements. **No asymptotic statement, no sieve or prime-number-theorem input and no concentration estimate is formalized.** `lake build`, `Audit.lean`, `leanchecker` and `readme_theorems.lean` were **not** rerun in this package: the commit `20df915` carried the Phase 42 Hail eight-stage verification (receipt `b25ee4f`) and `NormalityChecker/` is unchanged on `428e434`.

## 4. External-input audit

The table in §11 of the manuscript lists each analytic input and its status. In summary: classical and published (Landau, Wirsing, Selberg–Delange, Shiu, Brun, Perelli–Pintz–Salerno, Kumchev, Landau–Page, Bernays); used only by companion statements, with titles, authors and journal data checked in the repair pass against the arXiv listings (Thorner–Zaman, arXiv:2108.10878, Math. Z. 306 (2024), Paper No. 54; Khale, arXiv:2210.06457, no journal record) and the MathDoc record (Hooley, J. Reine Angew. Math. 452 (1994), 79–110) but with **theorem numbers not rechecked**, and Huxley and Jutila **not rechecked**; **one unrefereed preprint** (Matomäki–Radziwiłł II, used only in the companion statement `comp:windowconst`(c), hence by no theorem); **unproved** (Dirichlet GRH; digit hypothesis `(R_b)`); recorded input not rederived (`η(12τ)²` as a weight-one CM eigenform). Two further preprints (Chen–Gupta–Li, one other) are mentioned only in a remark and **no statement depends on them**.

## 5. Known limitations

1. Route-only *companion statements* (not claimed as results; no theorem uses them): `comp:almostall`, `comp:windowconst`, `comp:oddwindows`, `comp:barrier`, `comp:forms`. Theorem E(ii) rests on the recorded `η(12τ)²` input.
2. The proof of `thm:odd` is compressed and should be reread line by line; the Galois-basis argument for `κ₀ ≠ 0` and the choice of `V₁` for `κ₁ < 0` are the likeliest places for an error.
3. The Lean pin check verifies that a declaration of that name stands at that line, **not** that the paper's informal statement matches the declaration's statement; this correspondence was checked by reading the declarations during drafting only.
4. No independent human check of any kind.

## 6. Reproduction

```sh
python -B -I papers/candidate-k-multiplicative-lambert-sequel-v1/independent_check.py
python -B scripts/portal.py check
python -B papers/check_release.py --require-all
git diff --check
```

The LaTeX build is a Hail task (commands above); the Lean build is described in the repository `README.md` and was not rerun here.
