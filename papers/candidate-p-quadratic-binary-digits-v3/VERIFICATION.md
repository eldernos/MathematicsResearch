# Candidate P v3 · Verification

## PDF and build

Hail built the 23-page US Letter PDF with TinyTeX and pdfTeX 1.40.29. The fixed environment used `TZ=UTC`, `SOURCE_DATE_EPOCH=1796601600` (7 December 2026 at midnight UTC) and `FORCE_SOURCE_DATE=1`. The build order was pdfLaTeX, BibTeX, pdfLaTeX, pdfLaTeX. Each pdfLaTeX invocation used `-halt-on-error -file-line-error -interaction=nonstopmode`. The final logs had zero LaTeX errors, undefined citations or references, or overfull horizontal or vertical boxes. The 23 pages were rendered for layout inspection. PDF SHA-256: `89dd905890bf873969c1592a4631b638bfbe0cd44056206047fa3fa18149acfc`. [PDF](paper.pdf) · [Source](paper.tex)

## Standalone finite checker

From this directory on Hail:

```sh
python3 -I -B independent_check.py
python3 -I -B -O independent_check.py
```

Both runs exited zero with empty stderr and byte-identical 248-byte stdout. The measured wall times were 0.08 and 0.15 seconds respectively. Source SHA-256: `ec88b8356d3b4737cf4201cabec45815b433cbded493b5330f486d49c9a83b67`. Stdout SHA-256: `f2dcf49a60dde4638fc7eff660eb06db9d6e663828d476a272589ea925a691f2`. [Standalone checker](independent_check.py)

The program computes the two dyadic blocks directly from exact quadratic floors. It builds all ordered columns for the carry, independently counts the mixed fibers, and checks both coefficients of the signed identity after reduction by the minimal polynomial. It checks 90 cuts in each of four orientations. The positive-orientation hypotheses for a finite hole are met twice for √2 − 1 and zero times for φ − 1. These counts concern that finite range. In 512 ternary places direct ordinary floors verify every completed equal-sign successor test. For √2, 338 four-position windows give 160 high and 61 low flags charging 160 distinct ones. For φ the corresponding counts are 353, 189, 55 and 189. The checker compares squared integers for both norm bands. It reads only its own source, rejects inexact literals and true division, and runs the same explicit checks with assertions disabled.

## Full certificate replays

From the repository root on Hail:

```sh
python3 -I -B scripts/phase55_hail_q_w2.py replay notes/phase55/manifests/w2-q-best.json
python3 -I -B scripts/phase55_w2_ex_q_astra.py
python3 -I -B scripts/phase55_w1_q_allbase_astra.py
```

All three commands were rerun for this draft on a scratch copy of the phase base `9407400e45ae9e3b33778b608d69cd4a0f5775ef` with the Wave I and II inputs. Each exited zero with empty stderr.

- The 435-leaf partition at excess 85561/500000 covered 64⁸ angular cells. The least favorable exact bound occurs at row 374 and is strictly negative. Its upward-rounded value in millionths is zero. The packet SHA-256 is `993430be3a374541ee26db740d4f3c7465ea4dba8a34f8cf1c82c3c78523b577`. Replay stdout SHA-256: `b9f5f67b45ccd90b4e2b30f79bc749b4d9d8f78e92ed38b4aacd7730580c0ae4`. [Packet](../../notes/phase55/manifests/w2-q-best.json) · [Replay provenance](../../notes/phase55/manifests/w2-q-audit.json)
- The 411-leaf partition verified 117107/100000. The same verifier checked the cubic and higher-order thresholds, the compact atomic rows, true-support witnesses and ternary norm flags. Replay stdout SHA-256: `c0d188166f3670778ab7404874fe8a0999c292b01d8024853bb359c6c3740fe4`. [Proof and replay](../../notes/phase55/w2-ex-q-conv-exchange-astra.md) · [Compact data](../../notes/phase55/manifests/w2-q-lean-target.json)
- The Wave I verifier excluded the split-bit and BA-237 scheduled supports using true weighted reflected pairs and upper enclosures for both tails. Replay stdout SHA-256: `ad0493575fa3331ed11c5b1fde935895a927f31f0e4ba673f6c15b72ae7572af`. [Proof and control definitions](../../notes/phase55/w1-q-allbase-priority-astra.md) · [Verifier](../../scripts/phase55_w1_q_allbase_astra.py)

## Evidence boundaries

The Phase 54 module proves the A16 atomic and conditional interval-to-count implications with mass parameter 1118609/1000000. Its recorded standalone kernel check and axiom audit are the formal evidence. The actual-digit limit-inferior bounds additionally use compactness and Ridout as **External input**. Phase 55's strict 435-leaf lower bound uses **Paper proof** and **Finite certificate**. The 24-row mesh checks are finite evidence for the separate Wave III atomic formalization target. The earlier Phase 51 numerical certificates remain reproducible with the v2 checker. [Lean source](../../NormalityChecker/Phase54ArithmeticCertificates.lean) · [A16 receipt](../../notes/phase54/w3-lean-formalization-sol.md) · [v2 verification record](../candidate-p-quadratic-binary-digits-v2/VERIFICATION.md)

The release checker verified source companions and SHA-256 values for all 15 registered manuscripts. This standalone internal draft is unregistered and has never been submitted externally. Cross-provider AI review is not independent human peer review. [Priority and readiness](PRIORITY_AND_READINESS.md)
