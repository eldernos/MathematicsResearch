# Candidate P v2 · Verification

## PDF

Hail built the 22-page US Letter manuscript with TinyTeX (TeX Live 2026) in a fresh temporary directory. With `TZ=UTC`, `SOURCE_DATE_EPOCH=1796515200` and `FORCE_SOURCE_DATE=1`, the build used `pdflatex -halt-on-error -file-line-error -interaction=nonstopmode paper.tex`, `bibtex paper`, and two more pdfLaTeX passes. The final LaTeX and BibTeX logs had zero errors, undefined citations or references, or overfull horizontal or vertical boxes. The SHA-256 matched between Hail and the local PDF. [PDF](paper.pdf) · [Source](paper.tex)

PDF SHA-256 `1554f7085fdbf5d7fa13817c42694c9972e9dd609f3bffcfc845c365c3665dca`.

## Exact certificates

Run these commands from the repository root.

```sh
python -I -B scripts/phase54_w2_ex_q_astra.py
python -I -B -O scripts/phase54_w2_ex_q_astra.py
python -I -B scripts/phase54_w1_q_sol.py
python -I -B papers/candidate-p-quadratic-binary-digits-v2/independent_check.py
```

- The Wave II verifier exited 0 in both modes with empty stderr and identical 1,305-byte stdout (SHA-256 `a90243cc119769752fe704a0f29427fa2e333307bdc45e1a57b39b010660a3ea`). The 406 rows cover 64⁷ cells, with worst ceiling −631 millionths. The script hash is `d7648ac5598dfaef82cb72d28167a75b45aceb244c049b8e47f236560751ed35` and the manifest hash is `4d2321d8225e9caa1de2f16379d9c0dd1365c557328c522a3d174e737ae90ff6`. [Derivation](../../notes/phase54/w2-ex-q-conv-astra.md) · [Verifier](../../scripts/phase54_w2_ex_q_astra.py) · [Manifest](../../notes/phase54/manifests/q-jensen-shell-hail-spec.json)
- The Wave I verifier exited 0 with empty stderr and 777-byte stdout (SHA-256 `d5ffa695da884127c3e970ef35c24ffa91d488bcd7b89a5a65498c36ddb1de65`). It exercises finite controls, including the split-prefix identity. The endpoint and norm localization are **Conditional, Paper proof**. [Argument and scope of controls](../../notes/phase54/w1-q-quadratic-sol.md)
- The v1 independent checker, retained byte-for-byte, passed all 21,510 original checks. Its LF-normalized stdout hash is `a89956e901eef8e95a45ed4b9d894bd741c726c5a635a46538acd73107ea01dc`. It covers the earlier rational bounds, Abel enclosures, cycle counts, complement identities and finite digit samples. [Checker](independent_check.py) · [Detailed v1 verification map](../candidate-p-quadratic-binary-digits-v1/VERIFICATION.md)

## Lean and analytic dependencies

The Phase 54 Hail receipt records a successful Lean 4.36.0 build, standalone kernel check and axiom audit using only `propext`, `Classical.choice` and `Quot.sound`. The SHA-256 of `NormalityChecker/Phase54ArithmeticCertificates.lean` is `7707e99747292995e99de6cdcf639498b1ac55276f2d2dfe9e32061641fd369b`. This manuscript uses that recorded check. [Formal source](../../NormalityChecker/Phase54ArithmeticCertificates.lean) · [Hail receipt and theorem statements](../../notes/phase54/w3-lean-formalization-sol.md)

- **Kernel-verified.** `atomic_approx_dominating_1118609` gives the strict atomic mass threshold. `binaryOnes_eventually_strict_1118609_of_interval` gives eventual strictness from the interval estimate. Applying the estimate to the two actual digit orientations uses Ridout as **External input**. The strict liminf at √(1118609/500000) additionally uses mass-preserving discretization of a minimizer and the weak-limit transfer (**Lean-supported paper proof**).
- **Paper proof + Finite certificate**, with Ridout as **External input**. The 406-row continuous certificate and weak-limit transfer give the actual strict liminf at √(117/50).
- **Kernel-verified.** `base4_three_recurrent_or_nine_mul` holds for every irrational real. The named instances are `base4_three_recurrent_sqrt_two_or_nine_mul` and `base4_three_recurrent_golden_ratio_or_nine_mul` in the same module.
- The preceding Phase 51 carry, interval and degree-11 declarations are catalogued in the [v1 verification record](../candidate-p-quadratic-binary-digits-v1/VERIFICATION.md). Ridout is external for the binary counts. The base-four disjunction uses irrationality alone.

The release checker reads only registered manuscripts. Candidate P v2 is an internal, unregistered draft. Primary-source checks, citation-forward searches and independent human specialist review remain outstanding. Cross-provider AI review is not independent human peer review. [Readiness and priority](PRIORITY_AND_READINESS.md)
