# Phase 35 verification

Run the full Linux suite on Hail through SSH alias `hail`. The research branch descends directly from `29eb2f6c21a249be0c35cd488836c3590c12cff6`. The Phase 33 release tag points to `8a24992de91233bd61a7badc9ec9b1374fbc6367`. Verify a detached checkout of the exact commit being assessed. [Inherited verification](../phase34/verification.md) · [Lean workflow](../../.github/workflows/lean.yml)

## Hail gate

```sh
bash scripts/verify.sh
NORMALITY_UPDATE_THEOREM_INDEX=1 lake env lean scripts/readme_theorems.lean
python3 -B scripts/figures/build.py --check
python3 -B scripts/site.py tools-doc --check
python3 -B scripts/portal.py build
python3 -B scripts/portal.py check --strict
git diff --exit-code

for proof in scripts/phase35_*.py scripts/phase34_*.py scripts/phase33_*.py \
  scripts/phase32_certificates.py scripts/phase31_*.py scripts/phase27_expansion_atlas.py \
  scripts/phase29_constraint_synthesis.py scripts/phase30_convergence_certificates.py; do
  python3 -B "$proof" || exit 1
done

python3 -B scripts/check_citation.py
python3 -B scripts/site.py bib --check
python3 -B scripts/site.py build --strict --out "$(mktemp -d)"
python3 -B papers/check_release.py --require-all --verify-history --verify-pins
```

The standard driver checks Python regressions, the Lean build and selected theorem axiom audits, localized-joint and manuscript checks, the generated theorem index, separate kernel replay of every source module and a second replay for the root. The supplementary runs replay the exact arithmetic and atlas scripts, compare the fixed benchmark identities and status fields to the baseline, and check archive contents and history. [Verification driver](../../scripts/verify.sh) · [Tool commands and finite evidence](toolbox-cli.md)

The new kernel checks cover the finite resonance prefix geometry and the implication certified by supplied affine endpoints. The general affine certificate construction, infinite digit laws and other asymptotic deductions use the written proofs and their named inputs. Exact finite checks do not establish an infinite word-frequency law. Cross-model review is not independent human peer review. [Formal resonance](formal-resonance.md) · [Formal affine implication](formal-affine.md) · [Assignment dispositions](research-ledger.md)

## Read the preview

Build from the pushed research revision with `--source-ref` set to that revision so the unpublished proof paths resolve. Open `site/index.html` to navigate the generated pages. Verify the README on GitHub on the pushed branch separately from the site’s native MathML output. [Site build](../../docs/site.md#build-it-locally) · [Sonnet design and rendered evidence](design-review.md)
