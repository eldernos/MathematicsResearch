# Verification record — Near-linear positive dyadic partitions of the logarithm series

Scope: [paper.tex](paper.tex) / [paper.pdf](paper.pdf), pinned to Phase 41 commit `b4c8865f9730b58d84492848d8964e804d87f74b` (receipt `343979cae3cd25d5fc50e4895a34ef37505b59a2`). The claim-by-claim map is [LEDGER.md](LEDGER.md). **Cross-provider AI review is not independent human peer review.** This record states what was re-run in the Phase 42 task that produced this directory and what is inherited from the Phase 41 receipt.

## 1. What is kernel-verified

Only the declarations in the table below. Their exact formal statements are in LEDGER.md §3.

| Manuscript item | Lean declaration (file) |
|---|---|
| Theorem D(a), `M_N ≤ 16 N²` (complete statement) | `quadratic_dyadic_partition`, `prime_power_helper_bank`, `subset_sums_cover_prime`, `eliminate_prime_power_level`, `dyadic_subset_completion` (`NormalityChecker/JointArithmeticFrontiers.lean`) |
| Lemma 2.1, Lemma 4.1 (depth invariance), Prop 4.3 | `dyadic_fermat_self_similarity`, `denominator_depth_add_integral`, `group_binary_depth_le`, `group_binary_depth_eq_of_unique` (`NormalityChecker/ArithmeticSynthesis.lean`) |
| §8 prime-support lemmas | `factorial_top_gap_prime_support`, `factorial_penultimate_prime_support`, `factorial_consecutive_prime_support` |
| Theorem F conservation | `unfinished_odd_denominator`, `regrouping_conserves_odd_denominator` |

**Not kernel-verified:** Theorem B (bank), Theorems A, C, D(b),(c), E, the PNT counts and every external input.

**Provenance of the Lean verification (inherited, not re-run here).** The Phase 41 Hail gate at `b4c8865` ([notes/phase41/verification.md](../../notes/phase41/verification.md)): `bash scripts/verify.sh` exit 0 with 384 tests, `lake build` 8,868 jobs and 0 warnings, `Audit.lean` standard axioms only (`propext`, `Classical.choice`, `Quot.sound`; 0 `sorry`/`admit`; 3,526 audited declarations including all 107 `ArithmeticSynthesis` entries), full `leanchecker` replay, README theorem index of 2,840 public theorems; Stage 6 `lake env leanchecker NormalityChecker.ArithmeticSynthesis` → `LEANCHECKER_ARITHMETICSYNTHESIS=PASS`. GitHub Actions run `47002588968` (Lean verification) `success` on `b4c8865`. All of `NormalityChecker/` and all cited Phase 41 scripts remain byte-identical to `b4c8865` (commits after `eb33c18` add only `papers/candidate-*` and `scripts/phase42_*.py`), so these results apply to the files used here. **I did not re-run Lean in this task.**

To re-run on Hail (Lean toolchain `4.36.0`):

```bash
ssh hail
cd ~/math-research-build          # checkout of the repository at b4c8865 (verify with git rev-parse HEAD)
export PATH="$HOME/.elan/bin:$PATH"
lake build NormalityChecker.JointArithmeticFrontiers NormalityChecker.ArithmeticSynthesis
lake env leanchecker NormalityChecker.JointArithmeticFrontiers
lake env leanchecker NormalityChecker.ArithmeticSynthesis   # prints nothing / PASS, exit 0
# full gate: bash scripts/verify.sh
```

## 2. Finite certificates (re-run on Hail for this task)

Environment: `Hail`, Linux x86_64, Python 3.14.4; run on 2026-12-02 from a clean temporary copy of `scripts/` taken from this worktree (identical to `b4c8865`), `python3 -B`, no WSL. The three scripts were run concurrently and all exited 0. Temporary directory removed afterwards.

| Script (sha256) | Command | Result |
|---|---|---|
| `scripts/phase41_partitions_astra.py`<br>`dede022b…b7354` | `python3 -B scripts/phase41_partitions_astra.py` | exit 0, < 1 s. AST audit passed (0 float/complex literals, true divisions or forbidden references). Table below. `Exact dyadic sums and every prefix deadline through N=512 passed.` |
| `scripts/phase41_partitions_sonnet.py`<br>`d12669c7…8795d` | `python3 -B scripts/phase41_partitions_sonnet.py` | exit 0, 19 s. Final line `ALL CHECKS PASSED: 476802 exact checks (finite computations only; no asymptotic statement is certified)`. |
| `scripts/phase41_cross_track_exploitation_astra.py`<br>`d92624a3…b06b` | `python3 -B scripts/phase41_cross_track_exploitation_astra.py` | exit 0, ~1 s. Includes `BC-25 radix-six native prefix 35 group size 32 last 4131`, the order-three masses, `rectangle discrepancy 5/9` (parts of this script concern other candidates). |

Output of the Astra partition replay (stage table used in §11 of the paper):

| Cutoff X | H(X) | Banks | Offered | Selected helpers | Closing index | Reduced exponent | First bit | Numerator width |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | 1 | 0 | 0 | 0 | 8 | 11 | 1 | 11 |
| 8 | 7 | 3 | 12 | 5 | 256 | 264 | 3 | 262 |
| 64 | 13 | 21 | 152 | 50 | 4096 | 4108 | 12 | 4097 |
| 512 | 15 | 108 | 1199 | 380 | 32768 | 32783 | 71 | 32713 |

Also reported: true prefix carries through column 512: max 2, 280 columns nonzero; `Li_2(1/3)` prefix 4 closed by two mod-4 descent steps, max index 2916. (The manuscript uses only the stage rows and the exact exponents `m + log₂ m`: `8+3 = 11`, `256+8 = 264`, `4096+12 = 4108`, `32768+15 = 32783`.)

These are **finite computations**. Nothing certifies an asymptotic statement. In particular the table does not establish the exponent of Theorem A and says nothing about the digits of `log 2`.

Full SHA-256 digests (Hail, 2026-12-02):

```text
dede022bf329d3d8058c4ff08cf44fb0474bc65c31012cfe4d706fec40cb7354  scripts/phase41_partitions_astra.py
d12669c7c77f1ba1f0dff31f9b2cf8554f5957b6d2ac8531a75d3f66568d795d  scripts/phase41_partitions_sonnet.py
d92624a369ba80a131ec3642ccfe55dc7eb7e6a2bf3098fa9e2532b8aa93b06b  scripts/phase41_cross_track_exploitation_astra.py
fc98df13f333e533dfcd71d82a88234a11ad1643809d2ddc87ba47e8605ee0c1  output of phase41_partitions_astra.py (incl. trailing "exit=0 seconds=0" line)
53a9f901509b4dd0857d940b25d389aaa7e7e355634caea06143d69177e5a254  output of phase41_partitions_sonnet.py (incl. trailing exit line)
8b5fa6b7128e0de9d338ba86b38486aa07e100a3ae85c1555a2ad2921aa2a6b5  output of phase41_cross_track_exploitation_astra.py (incl. trailing exit line)
```

The output files are not committed.

### What the replays cover, by manuscript claim

| Claim | Replay | Coverage |
|---|---|---|
| Theorem A construction (stage banks, descent, markers, deadline `64NH(8N)`) | Astra script | stages `X = 1, 8, 64, 512`; every `N ≤ 512` |
| Theorem D(b) covering for small primes, collision lemma, DdSH sanity check | Sonnet script S1–S4 | 61 odd primes `< 300`; 86,784 windows; 9,587 DdSH cases for `p ∈ {5,7,11}` (a sanity check of the cited statement, **not** a proof of it) |
| Theorem C | Sonnet S5 | identity `p ∣ num(c_S)` for all `S ∋ 1` in `[1,k]`, `k ∈ {6,9,12}`; explicit bounds at `N = 1024…65536` |
| Theorem E(b) `F(b,u)` | Sonnet S3–S4 | seven pairs `(b,u)`; 47,316 pool checks |
| Theorem E(c) | Sonnet S6 | exhaustive `b = 2`, tops `≤ 16`; Størmer replication |
| Theorem F | Sonnet S7 | census `N = 50, 100, 200, 400` |
| Theorem E(a) | cross-track script | two native BC-25 radix-six groups |

**The bank theorem (Theorem B) has no replay for large primes.** The scripts measure `h(p)`-type quantities for small `p` only.

## 3. Rebuilding the PDF (Hail only)

No TeX on the Windows host and no WSL. On Hail (TeX Live 2026 via TinyTeX):

```bash
ssh hail
export PATH="$HOME/.TinyTeX/bin/x86_64-linux:$PATH" SOURCE_DATE_EPOCH=1795547923 FORCE_SOURCE_DATE=1 TZ=UTC
mkdir /tmp/phase42-candh-pdf && cd /tmp/phase42-candh-pdf
# copy paper.tex byline.tex references.bib from papers/candidate-h-positive-partitions-v1/
pdflatex -interaction=nonstopmode -halt-on-error paper.tex
bibtex paper
pdflatex -interaction=nonstopmode -halt-on-error paper.tex
pdflatex -interaction=nonstopmode -halt-on-error paper.tex
grep -c undefined paper.log            # 0
pdfinfo paper.pdf | grep Pages         # 13
sha256sum paper.pdf                    # 171b5aaa1678b56b2108ce9098330e48724d7f917bdf7d955f9353be2726feaa
```

Result of the committed build (Candidate H Phase 42 repair pass, rebuilt on Hail with TinyTeX, `pdflatex`, `bibtex`, `pdflatex` ×2): 13 pages, **0 undefined references or citations**, **0 BibTeX warnings** (the `Stormer` entry now folds `No.~2` into the journal field), 0 overfull boxes, two harmless underfull-box warnings. `papers/check_release.py --require-all` and the pins checker are unaffected because the directory is not listed in `papers/manifest.toml`. The temporary directory on Hail was deleted after the PDF was copied back.

## 4. Repository gates (Windows, this worktree)

```text
PYTHONUTF8=1 python scripts/portal.py check
python papers/check_release.py --require-all
git diff --check
```

Results are recorded in the commit message of this directory's commit and repeated in the task report. They were green on the baseline before the directory was added and the directory adds no registry, benchmark, topic-map or figure change, so `portal.py build` was not needed.

## 5. Theorem verification map

| Theorem / item | Label | Lean | External inputs | Reproduce |
|---|---|---|---|---|
| B (bank) | Paper proof | — | — (Leibniz determinant expansion, Fourier inversion, Gauss lemma, interpolation, divisor bound proved inline) | read §3 of the paper; no replay at large `p` |
| A (partition, `2 log 2`) | Paper proof | Fermat, depth invariance | B | Astra script (finite stages) |
| C (lower bound) | Paper proof | — | PNT, Rosser–Schoenfeld | Sonnet S5 (finite) |
| D(a) `16N²` | **Kernel-verified** | `quadratic_dyadic_partition` | none | §1 above |
| D(b) `64N^{3/2}+64N` | Paper proof; External input; Finite certificate | `subset_sums_cover_prime` (Cauchy–Davenport step) | DdSH | Sonnet S3–S4 |
| D(c) barrier | Paper proof | — | — | Sonnet 2.4 statements; no replay |
| E(a) radix six, dissections | Paper proof | — | PNT | cross-track script (two groups) |
| E(b) `F(b,u)` | **Conditional**; Finite certificate (7 pairs) | — | DdSH | Sonnet S3–S4 |
| E(c) factorial | Lean-supported paper proof | three prime-support lemmas | Størmer, Lehmer | Sonnet S6 |
| F unfinished aggregate | Lean-supported paper proof | conservation lemmas | PNT | Sonnet S7 |

## 6. Independent review status

- **Cross-model reviews already on record (all by AI models; none is human peer review).** [r2-astrasol-part1-sonnet](../../notes/phase41/reviews/r2-astrasol-part1-sonnet.md): Astra Theorem 1, the `H = ⌈exp(60L/l)⌉` bookkeeping and the stage-window disjointness, no Critical finding. [r5-w3-exploitation-sonnet](../../notes/phase41/reviews/r5-w3-exploitation-sonnet.md): re-derived the `2 log 2` bank lemma (item 10), native lower bound (item 11) and dissections (item 12), no Critical finding. [r1-sonnet-tracks-sol](../../notes/phase41/reviews/r1-sonnet-tracks-sol.md) and [r1b](../../notes/phase41/reviews/r1b-sonnet-repair-verification-sol.md): the Sonnet track.
- **Completed cross-provider AI reconstruction.** [s0-audit-bank-log-gemini](../../notes/phase42/s0-audit-bank-log-gemini.md) (`S0-Audit-Bank-Log-Gemini`, commit `becdbe4`) reconstructed `GF-245` from its statement and returned `sound with explicit minor repairs` (0 mathematical gaps; zero-float verifier `scripts/phase42_audit_bank_log_gemini.py`; confirmation that the bank lemma uses no Weil bound). **This is cross-provider AI review and is not independent human peer review.**
- **Pending:** a primary-source check of Dias da Silva–Hamidoune, a fuller literature search, and human specialist review in additive combinatorics / exponential sums (including a human reading of §3 Steps 3–5).
- **Baseline boundary.** `paper.tex` is pinned to the Phase 41 baseline `b4c8865`; later Phase 42 Track C work ([w1-partitions-astra](../../notes/phase42/w1-partitions-astra.md), commit `2202e53`, polylogarithmic banks) is excluded and unreviewed here.
- **Author-side check.** While drafting this manuscript the bank proof was re-derived and unified (LEDGER.md §4 item 1) and no gap was found. This is not independent.

Until those are complete the manuscript must not be submitted or announced.
