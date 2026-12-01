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

## Exact Hail receipt

The full gate passed at research commit `0acb7484555c40ce0429fb73cda10b2de04f071f`, tree `eb2934a3e9a9f0711683219e779bd9f2f536957b`. The following documentation commit records the independent review dispositions and corrects the cited source scope for the affine deductions and the denominator wording for the BBP prefix. Its Lean sources, test code and dependency pins are identical to those at the full-gate commit.

- Hail passed 257 Python regressions, the 8,852-job Lean build, the audit of 3,246 declarations, all 292 source-module kernel replays and the separate root replay. The 2,640 public declaration entries regenerated without changes.
- All 37 arithmetic and atlas replay scripts passed, including five Phase 35 scripts. The exact inventory checked 17 selected constraints, eight compatibility edges and all 50 entries in the fixed classical scan.
- Strict portal verification covered 355 registered results through GF-175, 300 Markdown files and 18 reproducible figure variants. The atlas has 45 expansions, 69 barriers, 28 convergence frontiers and 17 observables. The fixed 50 classical and 27 arithmetic-family roster entries and their status fields passed comparison against Phase 34.
- The strict site build produced 35 files. Citation and bibliography checks passed. The archival check verified the source companions, SHA-256 digests, history and pins for all 15 manuscripts. The recovered Sonnet layout was also checked at 360 pixels for overview, results, tools, progress and a manuscript page. The rendered result and overview equations had no horizontal clipping. [Preview record](design-review.md)

Hail retains the full transcript in `~/phase35-integration.u41lEWrw/run-full-0acb7484555c40ce0429fb73cda10b2de04f071f.log`, alongside the detailed verification and certificate logs in the `full-0acb7484555c40ce0429fb73cda10b2de04f071f` directory.

## Read the preview

Build from the pushed research revision with `--source-ref` set to that revision so the unpublished proof paths resolve. Open `site/index.html` to navigate the generated pages. Verify the README on GitHub on the pushed branch separately from the site’s native MathML output. [Site build](../../docs/site.md#build-it-locally) · [Sonnet design and rendered evidence](design-review.md)
