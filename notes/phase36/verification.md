# Phase 36 verification

Run the full Linux verification gate on Hail through SSH alias `hail`. The Phase 36 research branch `research/phase-36-constraint-closure` descends directly from the Phase 35 head `4f395ec6d521132d9c0a890c9ed2c083138691c0` (full-gate verified commit `0acb7484555c40ce0429fb73cda10b2de04f071f`). Verify a detached checkout of the exact integrated commit. [Inherited verification](../phase35/verification.md) · [Lean workflow](../../.github/workflows/lean.yml)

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

python3 -B -m unittest discover -s scripts -p test_research_tools.py -v
python3 -B scripts/check_citation.py
python3 -B scripts/site.py bib --check
python3 -B scripts/site.py build --strict --out "$(mktemp -d)"
python3 -B papers/check_release.py --require-all --verify-history --verify-pins
```

## Exact Hail receipt

Pending final Hail verification run on integrated commit.
