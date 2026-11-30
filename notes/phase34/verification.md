# Phase 34 verification and review record

The verified starting commit is `8a24992de91233bd61a7badc9ec9b1374fbc6367`, tagged `research-phase33`. The source tree of the release archive matches that commit. Phase 34 runs on its own research branch. [Baseline packet](https://github.com/eldernos/MathematicsResearch/releases/download/research-phase33/PHASE34_BASELINE.md) · [Research ledger](research-ledger.md)

## Formal scope and intermediate checks

Hail built both new Lean modules with Lean 4.36.0. The module authors independently replayed their modules. `PositivePowerRadix` proves finite complete-window alignment and a positive lower-prefix-frequency transfer. `MarkedListCapacity` proves a bound on selected-row mass and its exceptional term. The Lambert sieve, infinite weighted digit-sum consequences, sorted-list sharpness and cap-two field claims remain written arguments. [Spacer proof correspondence](formal-spacer.md) · [List-capacity correspondence](formal-list-capacity.md)

The generated declaration directory lists 2,631 theorems and lemmas. The axioms of the seven new audited statements were checked in the module work. The full integrated log also checks the existing archive and the fixed roster memberships. Independent AI reviews are distinct from human peer review.

## Integration gate corrections

The full gate on `4d51f5096ea9aded607ccffad6b1e6f0f0a15524` exposed metadata regressions. The signed benchmark entry now retains the exact GF-28 coefficient formula in its new distribution summary. The native BBP frontier uses a file reference, and the crossing observable points to the recorded prime-band translation barrier. The barrier-atlas schema now names Phase 34. The separate Lean, declaration-index, Phase 34 certificate and archive checks on that first commit passed. The gate is rerun on the corrected commit to verify the combined result.

## Full-suite reproduction

On Hail at the exact research commit, use the pinned Lean dependencies. Run:

```sh
bash scripts/verify.sh
NORMALITY_UPDATE_THEOREM_INDEX=1 lake env lean scripts/readme_theorems.lean
git diff --exit-code
for program in scripts/phase34_*.py; do python3 -B "$program"; done
python3 -B scripts/phase27_expansion_atlas.py
python3 -B scripts/phase29_constraint_synthesis.py
python3 -B scripts/phase30_convergence_certificates.py
python3 -B scripts/figures/build.py --check
python3 -B papers/check_release.py --require-all --verify-history --verify-pins
```

The standard driver runs the full Lean build, axiom audit, localized joint-normality tests, theorem index, per-module kernel replays and the independent root replay, regression tests, and the portal, citation, bibliography and site checks. Finite certificate counts support the listed identities and finite ranges. Each asymptotic theorem retains its written or external hypotheses. The complete exact-head result and branch receipt are appended after verification.
