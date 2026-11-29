# Phase 29 verification

## Lean and kernel replay

Hail used the repository’s pinned Lean toolchain in an isolated source directory. Both new modules are public imports of `NormalityChecker`. The root build completed 8,824 jobs. The audit examined 3,015 public theorem declarations, including imported theorems beyond the 2,470 named declarations in the README index. Its permitted axioms are `propext`, `Classical.choice` and `Quot.sound`. The audit rejects a declaration that depends on another axiom. [Audit code](../../Audit.lean) · [Declaration index](../../docs/theorems.md)

The localized joint-normality test, all 280 source-module replays, the separate root replay, all eight manuscript companion check directories, and all three examples in the library guide passed. The index was regenerated after the build and checked again after the portal generated the README. The Linux verification entry point is [scripts/verify.sh](../../scripts/verify.sh).

```sh
lake build
lake env lean Audit.lean
lake env lean scripts/test_localized_joint.lean
lake env leanchecker NormalityChecker.ConstraintSynthesis
lake env leanchecker NormalityChecker.ModularHyperbolaBijection
NORMALITY_UPDATE_THEOREM_INDEX=0 lake env lean scripts/readme_theorems.lean
```

## Exact computations and publication checks

- The constraint script passed 7,992 integer or rational assertions, including 49 barrier records, three combined theorems, sharpness witnesses and a redundant-constraint control. The classical frontiers script passed 5,632 exact checks, 493 enclosure checks and one consistency check. The finite distribution script matched all 14 recorded output lines and 3,565 exact checks. [Constraint synthesis](../../scripts/phase29_constraint_synthesis.py) · [Classical frontiers](../../scripts/phase29_classical_frontiers.py) · [Finite distributions](../../scripts/phase29_toy_crypto_distinguishers.py)
- All seven Phase 28 research scripts also passed on the checkpoint worktree, including the finite applications script with `--check-note`. The expansion atlas validates 45 entries. The classical and family benchmark rosters are the same files as at the Phase 28 baseline. [Expansion validator](../../scripts/phase27_expansion_atlas.py) · [Benchmark definitions](../../docs/benchmarks/SCHEMA.md)
- All 221 regression tests passed. The portal verified 263 registered results. The bibliography and citation checks, strict site build and all 18 figure variants passed. Release verification checked source companions and SHA-256 hashes for all 15 archived manuscripts with history verification enabled. [Repository checks](../../scripts/verify.sh) · [Release verifier](../../papers/check_release.py)

```sh
python3 -B scripts/phase29_constraint_synthesis.py
python3 -B scripts/phase29_classical_frontiers.py
python3 -B scripts/phase29_toy_crypto_distinguishers.py --check-note
python3 -B scripts/phase27_expansion_atlas.py
python3 -B -m unittest discover -s scripts -p 'test_*.py'
python3 -B scripts/figures/build.py --check
python3 -B scripts/portal.py check --strict
python3 -B scripts/check_citation.py
python3 -B scripts/site.py bib --check
python3 -B scripts/site.py build --strict --out "$(mktemp -d)"
python3 -B papers/check_release.py --require-all --verify-history
```

## Disposition of the mathematical reviews

The reports retain the findings against the drafts they reviewed. In Track A, the A5.3 equality distribution now has three components. The certificate evaluates each required marginal of the explicit witness. It also constructs the square-insertion prefixes on their stated half-open index range. The note distinguishes the convenient rational floor and upper bounds from the sharper input constants. [Original Track A review](reviews/track-a-review.md) · [Revised proof](distributional-constraint-synthesis.md)

Track B now gives the six primes and 23 prime/rank windows behind the 69 Hankel tests, the two correct CC-08 residue classes, and the tested range for the quiet-band congruences. The finite two-block example is distinguished from the infinite reset theorem. The Pell check uses the theorem’s value 7 for the maximum return-gap bound at height 5. The folding proof gives the rational-approximation constants for both affine images. Section 4.4 was checked against §§3–4 and Appendix A of Stephan’s preprint, including the dyadic shift, the smooth map and the two external Lean hypotheses. [Original Track B review](reviews/track-b-review.md) · [Revised proof](classical-targeted-frontiers.md) · [Stephan’s primary text](https://arxiv.org/html/2610.21899v1)

The E*(4) paper audit depends on an unrefereed external input. Only the carry implication with its explicit hypotheses is kernel-verified. The finite distribution identities have a separate formal proof. Cross-model review is not independent human peer review. [E*(4) reconstruction](reviews/audit-e-star-4.md) · [Finite distribution review](reviews/track-e3-review.md) · [Formal statements](../../NormalityChecker/ConstraintSynthesis.lean)
