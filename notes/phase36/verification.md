# Phase 36 verification

Run the full Linux verification gate on Hail through SSH alias `hail`. The Phase 36 research branch `research/phase-36-constraint-closure` descends directly from the Phase 35 research head `4f395ec6d521132d9c0a890c9ed2c083138691c0` (full-gate verified commit `0acb7484555c40ce0429fb73cda10b2de04f071f`). The published release tag (`manuscripts-v2.0.0`) and `main` are untouched. Verify a detached checkout of the exact integrated commit. [Inherited verification](../phase35/verification.md) · [Lean workflow](../../.github/workflows/lean.yml)

## Hail gate

```sh
bash scripts/verify.sh
NORMALITY_UPDATE_THEOREM_INDEX=1 lake env lean scripts/readme_theorems.lean
python3 -B scripts/figures/build.py --check
python3 -B scripts/site.py tools-doc --check
python3 -B scripts/portal.py build
python3 -B scripts/portal.py check --strict
git diff --exit-code

for proof in scripts/phase36_*.py scripts/phase35_*.py scripts/phase34_*.py scripts/phase33_*.py \
  scripts/phase32_certificates.py scripts/phase31_*.py scripts/phase27_expansion_atlas.py \
  scripts/phase29_constraint_synthesis.py scripts/phase30_convergence_certificates.py; do
  python3 -B "$proof" || exit 1
done

python3 -B scripts/check_citation.py
python3 -B scripts/site.py bib --check
python3 -B scripts/site.py build --strict --out "$(mktemp -d)"
python3 -B papers/check_release.py --require-all --verify-history --verify-pins
```

The standard driver checks Python unit/regression tests, the Lean 4 build, transitive axiom audits, localized-joint and manuscript Lean checks, the generated declaration directory and manifest, strict portal validation, citation and bibliography checks, strict static-site compilation, separate kernel replay of every source module, and a second root replay. Supplementary checks replay all 12 Phase 36 scripts and 37 inherited Phase 27–35 scripts, validate all 74 barrier records and 45 expansion records, check zero benchmark status inflation against Phase 35, and verify manuscript archives, SHA-256 digests, history, and PDF pins. [Verification driver](../../scripts/verify.sh) · [Tool commands](../phase35/toolbox-cli.md)

The new Lean 4 kernel proofs cover cap-with-overflow carry closure (`NormalityChecker/CarryClosure.lean`), signed Lambert coefficient identities and the exact cubic integral inequality (`NormalityChecker/SignedLambertAsymmetry.lean`), and the sharp cyclotomic odds inequality plus the length-13 binary affine witness (`NormalityChecker/CyclotomicSpectra.lean`). Asymptotic prime/sieve bounds, the `k ≥ 78` / `k ≥ 76` thresholds, the Wave II stretch discrepancy bounds, cap-two moving windows, and classical/reciprocal theorems are written proofs (some Lean-supported) with exact arithmetic certificates. Exact finite checks do not establish asymptotic laws. Cross-model review (`R1`–`R7`) is **not** independent human peer review. [Kernel scope](formal-phase36.md) · [Assignment ledger](research-ledger.md)

## Exact Hail receipt

The complete unbroken Hail gate passed at integrated research commit `00eedfde3810496630955ca793c5ac678513ae34`, tree `1b0ca852f28c362c759900e5453001acd352d058`. The subsequent documentation-only commit updates this receipt file (`notes/phase36/verification.md`); all Lean sources, Python scripts, tests, registry entries, barriers, benchmarks, manuscripts, and dependency pins are identical to commit `00eedfde3810496630955ca793c5ac678513ae34`.

- **Python & Lean build:** Hail passed all **259** Python unit/regression tests (including 8 new `closure` CLI tests in `scripts/test_research_tools.py`), the **8,858-job** Lean 4.36.0 `lake build`, the transitive axiom audit of **3,270** public theorem declarations (standard axioms `propext`, `Classical.choice`, `Quot.sound` only; zero `sorry`/`admit`), all manuscript Lean checks, all **295** isolated source-module `leanchecker` replays, and the separate `NormalityChecker` root replay.
- **Declaration index & portal:** `readme_theorems.lean` verified all **2,658** named public theorems and lemmas (+18 from Phase 35's 2,640) with zero diff (`git diff --exit-code`). Strict portal verification passed across **367** registered results (`GF-01`–`GF-187`), **300** Markdown files, links, anchors, identifiers, topics, and **18** current figure variants. `site.py tools-doc --check` confirmed `docs/tools.md` (6 CLI utilities, 13 mechanisms).
- **Exact arithmetic & atlas replays:** All **49** replay scripts passed (`12` Phase 36 scripts + `37` inherited Phase 27–35 scripts), including `phase29_constraint_synthesis.py` validating all **74** barrier records (`BA-01`–`BA-74`, 8,965 exact assertions) and `phase27_expansion_atlas.py` validating all **45** expansion records (`EA-01`–`EA-45`).
- **Benchmarks & site & archives:** Automated comparison against Phase 35 (`4f395ec`) confirmed **zero** status or roster changes across all **50** classical constants (`BC-01`–`BC-50`) and all **27** arithmetic families (`BF-01`–`BF-27`). Strict site build wrote **35** files; citation and bibliography checks passed; `papers/check_release.py --require-all --verify-history --verify-pins` verified source companions, SHA-256 digests, history, and PDF pins for all **15** manuscripts.

Hail retains the full unbroken verification transcript at `~/phase36-full-gate-00eedfde3810496630955ca793c5ac678513ae34.log`.
