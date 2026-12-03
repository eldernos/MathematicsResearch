# Verification and reproduction — Candidate I

**Status on 2 December 2026.** Unreleased candidate for independent mathematical review. Source revision pinned to the verified Phase 41 baseline `b4c8865f9730b58d84492848d8964e804d87f74b` (receipt `343979cae3cd25d5fc50e4895a34ef37505b59a2`). The Phase 42 branch tip has no change under `NormalityChecker/` or `scripts/` since that baseline. [Claim ledger](LEDGER.md) · [Priority and readiness](PRIORITY_AND_READINESS.md) · [Metadata](metadata.toml).

**Cross-provider AI review is not independent human peer review.** Everything in this file was produced and checked by language models. No human specialist has reviewed the manuscript.

## 1. The PDF

`paper.pdf` was compiled **on Hail** (no WSL) from `paper.tex`, `byline.tex` and `references.bib` in a clean temporary directory `/tmp/phase42-candi-pdf`, which was deleted afterwards. Tools: pdfTeX 3.141592653-2.6-1.40.29 and BibTeX 0.99e, both TeX Live 2026 (`~/.TinyTeX`).

```sh
set -eu
export PATH="$HOME/.TinyTeX/bin/x86_64-linux:$PATH"
d=$(mktemp -d)                       # the actual run used /tmp/phase42-candi-pdf
cp paper.tex byline.tex references.bib "$d/"
cd "$d"
pdflatex -interaction=nonstopmode -halt-on-error paper.tex
bibtex paper
pdflatex -interaction=nonstopmode -halt-on-error paper.tex
pdflatex -interaction=nonstopmode -halt-on-error paper.tex
pdfinfo paper.pdf
grep -n "undefined\|Overfull\|Underfull\|Missing character" paper.log
```

Result of the committed build:

| Check | Result |
|---|---|
| Pages | **12**, US Letter |
| Undefined references / citations (`paper.log`) | **0 / 0**; no `??` in the extracted text |
| BibTeX warnings | none; all 11 entries cited |
| Overfull boxes | none |
| Underfull boxes | 4 cosmetic (badness 1721 in the byline; three in the kernel-verified item list) |
| SHA-256 of the committed `paper.pdf` | `9bded7f79c7d4960e54c3a060174d61d9d68952e828a420a6cb76b50b6c7a748` |

The PDF was not rebuilt twice with `SOURCE_DATE_EPOCH`, so byte-for-byte reproducibility is **not** claimed; the text, theorem numbering and references are reproducible. Pages 1, 3, 9 and 10 (title and abstract, the theorem statements, the joint-law section with Table 1, and the remarks) were inspected as rendered images; no lost braces, literal commands, missing symbols or clipping were seen. The remaining pages were not inspected visually.

## 2. What is kernel-verified, and what is not

The only Lean file this paper relies on is `NormalityChecker/ArithmeticSynthesis.lean` (registry `GF-254`). The declarations are listed with line numbers and exact formal scope in the [ledger](LEDGER.md#lean-declaration-inventory-normalitycheckerarithmeticsynthesislean-at-b4c8865-lines-unchanged-on-the-phase-42-branch). They are finite statements about oriented residue sites and grids. **They contain no infinite series.** The Lean 4.36.0 build and the axiom audit (`propext`, `Classical.choice`, `Quot.sound` only) are the Phase 41 receipts: [Phase 41 verification](../../notes/phase41/verification.md), GitHub Actions runs `47002588968` (Lean) and `47002308658` (manuscript), both `success`. **This task did not rebuild Lean.** If a fresh check is wanted, on Hail from a built project root:

```sh
lake build NormalityChecker.ArithmeticSynthesis
lake env leanchecker NormalityChecker.ArithmeticSynthesis
lake env lean --run Audit.lean      # axiom audit as in docs/verification.md
```

The passage from a finite automaton to the infinite series (Lemmas 2.1–2.3, Theorems A–C, the Jacobi dilation construction, the dimension statement, the discrepancy formulas) is a **written proof**, reviewed by AI only.

## 3. Reproducing the finite certificates

Run from the repository root at the pinned revision; the scripts need only the Python standard library.

```sh
python3 -B scripts/phase41_qseries_automata_wildcard_astra.py
python3 -B scripts/phase41_cross_track_exploitation_astra.py
python3 -I -B papers/candidate-i-qseries-automata-v1/independent_check.py
```

All three were run in this task **on Hail** (Python 3.14.4, from a temporary copy of `scripts/` and the check script in `/tmp/phase42-candi-verify`, deleted afterwards) and **on the Windows host**. Exit status 0 each time, and the Windows and Hail outputs were identical line for line after normalizing line endings (checked with `diff` for all three scripts).

* `phase41_qseries_automata_wildcard_astra.py` — the series verifier of the Phase 41 note §6 (50 ordinary and 2 dilated theta prefixes, 2,384,413 interior positions, the order-two and order-three examples, the sharp-denominator replays, the paired prefixes). Relevant output lines: `theta order 2 D 2/5`, `theta order 3 D 46/255`, `tri pent 0 3 ... D 9/16`.
* `phase41_cross_track_exploitation_astra.py` — includes the line `Order-three masses [1, 1, 1, 1, 1, 1, 1, 1] joint grid /72 [[12, 4, 4, 0], [0, 8, 8, 6], [0, 8, 8, 6], [0, 4, 4, 0]] rectangle discrepancy 5/9` and a 262,144-bit digit comparison within `1/100` of the predicted masses. (It also contains Lambert and partition checks that are irrelevant to this manuscript.) Its direct dependency chain (`phase40_cross_track_exploitation_astra.py`, `phase41_lambert_residues_sol.py`, `phase41_captwo_audit_sol.py`) must be present, so copy the whole `scripts/` directory.
* `independent_check.py` (new, added by this manuscript). It uses only integers and `Fraction` and **does not import the Phase 41 verifiers**. It recomputes: (1) brute-force 200,000-bit word frequencies of `phi(-2^-4)/5` and `phi(-2^-4)/15`; (2) the `(DE/3, V/3)` joint site grid and rectangle discrepancy (`[[12,4,4,0],[0,8,8,6],[0,8,8,6],[0,4,4,0]]/72`, `5/9`) by direct enumeration of heads, signs and gap weights over four closed 12-row periods; (3) the `(Psi/3, U/3)` binary pair masses `(1/4, 3/8, 1/8, 1/4)` and discrepancy `9/16`; (4) the extreme interval discrepancy from site weights: `phi(-2^-4)/15 -> 7/30`, `phi(-2^-4)/5 -> 2/5`, sharp series `1/2, 1/4, 2/9`; (5) brute-force 40,000-digit checks of the three sharp-denominator series, in which the words of length `k` are within `0.004` of `b^{-k}` and the longer words that the theory says are absent have frequency below `0.002` except at edge shifts. These agree with the manuscript.

**Finite certificate caveat.** Every digit-prefix comparison is a finite measurement with an `O(log N / sqrt N)` edge error; none of them is evidence for a limit. The limits follow from the proofs.

## 4. Independent proof-review summary

* **Method.** The manuscript was written from the Phase 41 proofs (`notes/phase41/w1-qseries-automata-wildcard-astra.md`, `notes/phase41/w3-cross-track-exploitation-astra.md`, `notes/phase41/w1-euler-automata-astra.md`) and registry entries `GF-254`–`GF-257`, by `claude-sonnet-5-5`. The Phase 41 proofs had previously received cross-provider review (`notes/phase41/reviews/r3b-mopq-sonnet.md`, `r3a-ghijkl-sonnet.md`, `r5-w3-exploitation-sonnet.md`). The manuscript's proofs were re-derived by the writing agent, not copied: in particular the multi-jump generalization (Definition 1.1), the explicit dominance estimate (Lemma 2.2), the irrationality argument, the discrepancy bound of the sharp series and the example discrepancies `7/30` and `2 b^{-k}` are written fresh.
* **Errors found during writing and corrected before the PDF.** (a) A draft irrationality argument and a draft sharp-series discrepancy step were sloppy and were rewritten; (b) a draft sentence about the open unit square of the `5/9` pair was garbled and was replaced by the exact mass `4/9`; (c) the draft remark on the Euler sum wrongly implied that the dominance lemma fails because "the next terms compete" — the merged exponent sequence is not of the admissible form, and the remark was reworded; (d) the scope claim "existence of every finite order is classical" was sharpened to the elementary fact that periodic de Bruijn decimals already have every exact finite order.
* **Not done.** No line-by-line audit of the `Q(n)` integer-valuedness conventions for rational leading coefficients beyond the examples; no independent AI reviewer of this specific manuscript text other than the writing agent. **Cross-provider AI review is not independent human peer review.** An independent human reading of Lemmas 2.1–2.3 and the equidistribution step in Theorem C(a) is the recommended next gate.

## 5. Repository gates run for this commit

Run on the Windows host in this worktree, which contains only the new files under `papers/candidate-i-qseries-automata-v1/` and `notes/phase42/p2-candidate-g-outline-sonnet.md`.

```sh
python scripts/portal.py check               # Portal verified: 443 registered results, 301 Markdown files ... (exit 0)
python papers/check_release.py --require-all # Verified source companions and SHA-256 for 15 manuscripts (exit 0)
git diff --check                             # clean
```

The 15 released manuscripts in `papers/manifest.toml` are unaffected: no file in that manifest, no archived directory, no release tag and no `main` ref was touched, and `papers/manifest.toml` was not edited. The portal check linked `LEDGER.md` to the other files of this package; it was re-run after all files existed: `Portal verified: 443 registered results, 303 Markdown files, links, anchors, identifiers, topics and figures.` (no missing-path warning), `check_release.py --require-all` again verified 15 manuscripts, and `git diff --check` on the staged files was clean.
