# Candidate P v4 · Verification

Hail built this 26-page US Letter PDF in a fresh temporary directory with TinyTeX, pdfLaTeX, BibTeX and two further pdfLaTeX passes. Each LaTeX pass used `-halt-on-error -file-line-error -interaction=nonstopmode`. The environment was `TZ=UTC`, `SOURCE_DATE_EPOCH=1796601600`, `FORCE_SOURCE_DATE=1`. The final LaTeX and BibTeX logs contained zero errors, undefined citations or references, and overfull boxes. All 26 pages were rendered for layout inspection. PDF SHA-256 `e6443e4ab211a44a432050ba3fee59f2436c1f9aff0a63c039e18c51c912ee32`. [PDF](paper.pdf) · [Source](paper.tex)

## Standalone finite checker

From this directory on Hail, run

```sh
python3 -I -B independent_check.py
python3 -I -B -O independent_check.py
```

Both runs exited 0 on Hail with CPython 3.14.4. Wall times were 0.117 s and 0.179 s respectively. Both emitted the same 541-byte stdout and empty stderr. The code uses integers and fractions. A separate syntax-tree walk confirmed zero assertions, true-division operators, and floating or complex literals. The checker also exercises its source guard with invalid expressions. [Standalone checker](independent_check.py)

- Checker SHA-256 `2ecfb995aea3ea16d5d97610f4135f633403316f50c7e25c47fc1cb96856985a`
- Stdout SHA-256 `0c29aebc0185253755d1afaf5bbd49eba993ab68d0e1f17abeb0057f3da4254c`
- Stderr SHA-256 `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855`

Exact quadratic floors yield the true binary and ternary prefixes. For each positive quadratic orientation the checker tests both interval charges on all 8,256 nonempty integer intervals through 128. It checks the constant > 1/480 and the conditional 9/100 comparison by integer powers and a rational lower bound for π. In four orientations it also tests 90 binary two-cut identities each. It checks 512-trit balanced-digit windows, 256 steps of the doubling carry for each pair, and every translation cell of each four-root suffix dictionary (minima 38, 63, 80, 15). The finite discrepancy checks cover 2,797 rational-orbit arcs, including 98 with an adjacent inside pair and separated hits. These are finite checks of specified inputs. The limiting claims use the manuscript's proofs.

## Formal and external dependencies

The module `NormalityChecker.Phase56Quadratic2320` has source SHA-256 `d30eb628d39b0c167b31728ce33dca26f1ebf4fa6845ee1222dbfd8da55c9f1f`. The original Hail receipt and its recheck record Lean 4.36.0, successful standalone replay of the same object (SHA-256 `a9a57847e280c444745dc096779096185eabfd1095f370f3569f6b1509276bb1`), and only `propext`, `Classical.choice`, `Quot.sound` for each of the 19 public theorems. The actual-digit declarations have the sole hypothesis `RidoutDyadic(x)`. The inequality √(23/10) > 1.516575 is formal. The unconditional arithmetic application uses published Ridout. [Source](../../NormalityChecker/Phase56Quadratic2320.lean) · [Kernel receipt](../../notes/phase56/w2-lean-2320-closure-sol.md) · [Hypothesis and axiom audit](../../notes/phase56/r2-lean-2320-review-grok.md)

The one-count overshoot has a paper proof with zero external inputs. Only the proposed sufficient density for a strict liminf is conditional. Both discrepancy applications cite external approximation theorems. The suffix exclusions have paper proofs with finite certificates. OB-02 is open. [Overshoot review](../../notes/phase56/r2-ex-quad-review-grok.md) · [Discrepancy review](../../notes/phase56/r1-disc-review-grok.md) · [Ternary proofs and exact replay](../../notes/phase56/w2-ex-ternary-norm-carry-sol.md)

## Extended repository replays

Run from the repository root on Hail. The linked receipts give the scopes and digests of the recorded runs.

```sh
python3 -I -B scripts/phase55_hail_q_w2.py replay notes/phase55/manifests/w2-q-best.json
python3 -I -B scripts/phase56_w2_ex_quad_astra.py
python3 -I -B scripts/phase56_w1_disc_astra.py
python3 -I -B scripts/phase56_w2_ex_ternary_q_sol.py
```

[435-leaf receipt](../../notes/phase55/manifests/w2-q-audit.json) · [Quadratic verifier receipt](../../notes/phase56/w2-ex-quad-rescaling-astra.md) · [All-base verifier receipt](../../notes/phase56/w1-allbase-discrepancy-astra.md) · [Ternary verifier receipt](../../notes/phase56/w2-ex-ternary-norm-carry-sol.md) · [Earlier certificate replays](../candidate-p-quadratic-binary-digits-v3/VERIFICATION.md)

The unchanged release checker verified all 15 registered manuscripts and their PDF hashes on Hail. This draft is unregistered and has had zero external submissions. Cross-model review is not independent human peer review.
