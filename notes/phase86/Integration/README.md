# Comparing the research branch and the public site

The [baseline](baseline.json) is a reproducible comparison of three Git trees. Run from a full-history checkout of the repository with Python 3.11 or newer. No remote or live site is needed for these commands. Use a fresh destination for each map.

```sh
python3 -I -B notes/phase86/Integration/inventory.py | cmp - notes/phase86/Integration/baseline.json
python3 -I -B notes/phase86/Integration/inventory.py --candidate HEAD
python3 -I -B notes/phase86/Integration/reviewer_map.py HEAD ../reviewer-map
```

The inventory rejects missing permanent IDs and roster differences. It reports changed benchmark fields for human review. A changed link need not change an evidence label. The map reads the selected commit directly, lists the newly registered results by phase, and includes a source link for each newly indexed Lean theorem or lemma. The default comparison is against the main commit sampled at dispatch. Pass `--base` for a later main. For distribution, use the verified pushed receipt as the positional revision. A hash from an unpublished checkout is useful only for local comparison.

## Public access at dispatch

On 22 December 2026, the [site home](https://eldernos.github.io/MathematicsResearch/), [results catalogue](https://eldernos.github.io/MathematicsResearch/results/) and [LS-15](https://eldernos.github.io/MathematicsResearch/results/ls-15/) returned HTTP 200. The LS-15 title identified the partition theorem. The catalogue contained neither LS-45 nor LS-47. Each directory URL from `results/ls-39/` through `results/ls-50/` returned HTTP 404, as did `digest/`. These were public HTTP GETs. A separate web reader could not access the site, which by itself establishes no HTTP status.

At the sampled main commit `78231391`, the LS registry ends at LS-20. The Phase 85 proof notes and the file containing `Phase85Patterns.ae_patterns` are absent there. For the already public research branch use the pinned [Lean theorem](https://github.com/eldernos/MathematicsResearch/blob/5dc8861ffd65d96256ae3cc0ebbdc63cdee04a5f/NormalityChecker/Phase85Patterns.lean#L653) and [mixed proof](https://github.com/eldernos/MathematicsResearch/blob/5dc8861ffd65d96256ae3cc0ebbdc63cdee04a5f/notes/phase85/Mixed/README.md). The [Pages workflow](../../../.github/workflows/pages.yml) deploys on pushes to main or explicit workflow dispatch. Opening a pull request alone will leave the live site unchanged.
