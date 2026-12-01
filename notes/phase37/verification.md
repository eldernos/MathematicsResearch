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

The new Lean 4 kernel proofs cover exact signed-prefix carry/borrow conservation, Vacca harmonic-dyadic identities, and finite-window carry/overflow conservation (`NormalityChecker/SignedBorrowClosure.lean`). Asymptotic prime/sieve bounds, the `k ≥ 20` / `k ≥ 19` signed thresholds, the `E*(2)` Gaussian-fluctuation resolution, the fourth `ln 2` clock, arbitrary-order cyclotomic transfer, and Euler–Mascheroni / Cahen obstructions are written proofs (some Lean-supported) with exact arithmetic certificates. Exact finite checks do not establish asymptotic laws. Cross-provider AI review (`R1`–`R5`, `S0-Audit-Sol`, `S0-Audit-Sonnet`) is **not** independent human peer review. [Kernel scope](formal-phase37.md) · [Assignment ledger](research-ledger.md)

## Exact Hail receipt

Pending final unbroken Hail gate run on the integrated Phase 37 commit.
