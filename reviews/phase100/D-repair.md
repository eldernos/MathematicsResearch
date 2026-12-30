# Phase 100 owner replay repair

Tested the [standalone consumer and runner](../../notes/phase100/OwnerReplay/README.md) over `a1b40c4f`. All 52 ID, declaration and expected-formula triples match that base. H-36 and H-37 have definitionally equal types, giving 51 distinct propositions. Both SHA-256 pins passed.

- On Hail, an isolated checkout used a private copy of the build products from `0bcb5595` after comparison of the project module sources, Lake configuration, manifest and toolchain. Lean 4.36.0 ran `lake env lean -DwarningAsError=true notes/phase100/OwnerReplay/OwnerReplay.lean`. It emitted 52 audited declarations, 124 imported project modules and 25 shared checks, including five record equivalences and the bit-length formula.
- Disposable copies of each record gained an extra required proof of `False`. All five constructor applications failed with an argument type mismatch. Mutating the KL formula, infimum domain, golden ratio, bit length, order membership and conjugation produced six type mismatches.
- The runner rejected 20 mutations in 16 fixture groups with the required diagnostics, including the missing H-38 horizon and both H-44 cap substitutions. Both Phase 100 integration tests passed. A formatting test used the consumer log, its imported module subset and simulated pass flags to check the text, JSON and console counts, scope and skipped-fixture message.
- Dependency staging reached the fresh build command with all nine package pins checked in both branches. The warm branch copied cached dependencies. The offline cold-path test substituted local packages for the download and verified that a root build directory left by cache preparation was set aside.

This was a consumer test using cached project artifacts. It did not repeat a network fetch, fresh project build, per-module kernel replay or public reproduction. Cross-model review is not independent human peer review.
