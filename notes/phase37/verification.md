# Phase 37 verification

Run the full Linux verification gate on Hail through SSH alias `hail`. The Phase 37 research branch `research/phase-37-arithmetic-classification` descends directly from the Phase 36 research head `f6359514be5f1463a670c40d8b5e9aef6cb6b4b1`. The published release tag (`manuscripts-v2.0.0`) and `main` are untouched. Verify a detached checkout of the exact integrated commit. [Inherited verification](../phase36/verification.md) · [Lean workflow](../../.github/workflows/lean.yml)

## Hail gate

```sh
bash scripts/verify.sh
NORMALITY_UPDATE_THEOREM_INDEX=1 lake env lean scripts/readme_theorems.lean
python3 -B scripts/figures/build.py --check
python3 -B scripts/site.py tools-doc --check
python3 -B scripts/portal.py build
python3 -B scripts/portal.py check --strict
git diff --exit-code

for proof in scripts/phase37_*.py scripts/phase36_*.py scripts/phase35_*.py scripts/phase34_*.py scripts/phase33_*.py \
  scripts/phase32_certificates.py scripts/phase31_*.py scripts/phase27_expansion_atlas.py \
  scripts/phase29_constraint_synthesis.py scripts/phase30_convergence_certificates.py; do
  python3 -B "$proof" || exit 1
done

python3 -B scripts/check_citation.py
python3 -B scripts/site.py bib --check
python3 -B scripts/site.py build --strict --out "$(mktemp -d)"
python3 -B papers/check_release.py --require-all --verify-history --verify-pins
```

The standard driver checks Python unit/regression tests, the Lean 4 build, transitive axiom audits, localized-joint and manuscript Lean checks, the generated declaration directory and manifest, strict portal validation, citation and bibliography checks, strict static-site compilation, separate kernel replay of every source module, and a second root replay. Supplementary checks replay all 10 Phase 37 scripts and 49 inherited Phase 27–36 scripts, validate all 79 barrier records and 45 expansion records, check zero benchmark status inflation against Phase 36, and verify manuscript archives, SHA-256 digests, history, and PDF pins. [Verification driver](../../scripts/verify.sh) · [Tool commands](../phase35/toolbox-cli.md)

The new Lean 4 kernel proofs cover exact signed-prefix carry/borrow conservation, canonical-NAF prefix/tail bounds and block-weight floors, finite-window carry/overflow conservation, and Vacca's harmonic-dyadic identity (`NormalityChecker/SignedBorrowClosure.lean`). Asymptotic prime/sieve bounds, the `k ≥ 20` / `k ≥ 19` signed thresholds, canonical-NAF small-radix simple nonnormality, the `E*(2)` Gaussian-fluctuation resolution, the fourth `ln 2` clock, arbitrary-order cyclotomic transfer, and Euler–Mascheroni / Cahen obstructions are written proofs (some Lean-supported) with exact arithmetic certificates. Exact finite checks do not establish asymptotic laws. Cross-provider AI review (`R1`–`R5`, `S0-Audit-Sol`, `S0-Audit-Sonnet`) is **not** independent human peer review. [Kernel scope](formal-phase37.md) · [Assignment ledger](research-ledger.md)

## Exact Hail receipt

The complete unbroken Hail gate passed at integrated research commit `fdcbe61d76461cf8026a66cf3d550b117559b23c`, tree `0f9b0a2cc8d98cfd46a187525bdd06d92a432806`. The subsequent documentation-only commit updates this receipt file (`notes/phase37/verification.md`); all Lean sources, Python scripts, tests, registry entries, barriers, benchmarks, manuscripts, and dependency pins are identical to commit `fdcbe61d76461cf8026a66cf3d550b117559b23c`.

- **Python & Lean build:** Hail passed all **260** Python unit/regression tests (including 9 `closure` CLI tests in `scripts/test_research_tools.py` covering `--mode naf-floor`), the **8,860-job** Lean 4.36.0 `lake build`, the transitive axiom audit of **3,286** public theorem declarations (+16 from Phase 36's 3,270; standard axioms `propext`, `Classical.choice`, `Quot.sound` only; zero `sorry`/`admit`), all manuscript Lean checks, all **296** isolated source-module `leanchecker` replays (including `NormalityChecker.SignedBorrowClosure`), and the separate `NormalityChecker` root replay.
- **Declaration index & portal:** `readme_theorems.lean` verified all **2,673** named public theorems and lemmas (+15 from Phase 36's 2,658) with zero diff (`git diff --exit-code`). Strict portal verification passed across **376** registered results (`GF-01`–`GF-196`), **300** Markdown files, links, anchors, identifiers, topics, and current figures (`scripts/figures/build.py --check`). `site.py tools-doc --check` confirmed `docs/tools.md` (6 CLI utilities, 13 mechanisms).
- **Exact arithmetic & atlas replays:** All **59** replay scripts passed (`10` Phase 37 scripts + `49` inherited Phase 27–36 scripts), including `phase29_constraint_synthesis.py` validating all **79** barrier records (`BA-01`–`BA-79`, 9,168 exact assertions, 0 floats) and `phase27_expansion_atlas.py` validating all **45** expansion records (`EA-01`–`EA-45`, 714,332 exact + 66,077 enclosure assertions).
- **Benchmarks & site & archives:** Automated comparison against Phase 36 (`f6359514be5f1463a670c40d8b5e9aef6cb6b4b1`) confirmed **zero** roster or status/evidence changes across all **50** classical constants (`BC-01`–`BC-50`) and all **27** arithmetic families (`BF-01`–`BF-27`). Strict site build wrote **35** files; `CITATION.cff` and `papers/BIBLIOGRAPHY.bib` checks passed; `papers/check_release.py --require-all --verify-history --verify-pins` verified source companions, SHA-256 digests, history, and PDF pins for all **15** manuscripts.

Hail retains the full verification transcript at `~/phase37-full-gate-fdcbe61d76461cf8026a66cf3d550b117559b23c.log`.

## GitHub Actions workflow-to-commit correspondence

| Commit SHA | Workflow | Run ID | Outcome | Notes |
|---|---|---:|---|---|
| `2b9b4102d4618cf15454a537391199d70294a184` | `Manuscript verification` | `46763364342` | `success` | Preceded generated declaration-manifest update (`docs/data/declarations.json`, `docs/theorems.md`, `README.md`) |
| `fdcbe61d76461cf8026a66cf3d550b117559b23c` | `Lean verification` | `46763582766` | `success` | Exact Hail full-gate commit (`41m1s`) |
| `153bdcd4ee22db301f94c971fbd0ec2c82960aed` | `Lean verification` | `46770039789` | `success` | Documentation-only receipt commit (`notes/phase37/verification.md` only; `30m5s`) |
