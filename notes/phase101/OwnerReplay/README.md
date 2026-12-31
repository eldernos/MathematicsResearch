# Phase 101 owner replay

For each *x* equal to √2 or φ = (1 + √5)/2, there is a natural *K* such that for every integer *N* ≥ 5 a **single** integer base *b* ≥ 2 satisfies both bounds

- bit length of *b* ≤ *K N*² (1 + ⌈log₂(*N* + 1)⌉)
- extreme discrepancy > 3/4 + 1/(8*N*).

The sample consists of the fractional parts of *bⁱx* for 0 ≤ *i* < *N*, including the initial value. Extreme discrepancy is the supremum over half-open intervals in [0, 1) of the absolute difference between sample fraction and interval length. The base may change with *N*. Neither a bound on search time nor a fixed-base digit law follows.

For each of the same two inputs there are natural *C*, *d* such that for every integer *N* ≥ 1 some integer 1 ≤ *q* ≤ *C Nᵈ* has fractional part of −12*xq*⁴ strictly between 0 and 1/(32*N*). This is a one-sided interval. The assertions leave the numerical constants unspecified.

| ID | Input | Declaration in NormalityChecker.Phase101 |
| --- | --- | --- |
| H-49 | √2 | `sqrt_two_bounded` |
| H-50 | φ | `phi_bounded` |
| H-51 | √2 | `sqrt_two_return` |
| H-52 | φ | `phi_return` |
| H-53 | Irrational x with norm −1 unit data | `data_bounded` |

[Lean declarations](../../../NormalityChecker/Phase101QuarticClosure.lean) · [General theorem](../../../NormalityChecker/Phase101QuarticData.lean) · [Expected types](OwnerReplay.lean) · [Manifest](manifest.json)

The replay covers **57 unique declarations** and **56 distinct propositions** across 53 headlines and four explicit controls. H-36 and H-37 have the same type. The six topics in the manifest retain every [Phase 100](../../phase100/OwnerReplay/README.md) ID, target and formula. H-24, H-25 and H-29 retain their steering premises and X-01 retains Schanuel’s conjecture. At Phase 100 commit `7a86357654d42df17701f2dac8c03a41de1c6b05` the same shell command selects the original bundle.

Only selected formal claims are checked. A draft that relies on an implication still owes a proof of any premise it promises to establish. BaseRange and OrderCost have only selected formal cores in this replay. A pass gives no manuscript clearance.

## Clean-room replay

On Linux, use a new directory and obtain the full 40-character proof commit *C* from the separately supplied public verification receipt. Put that value in `C` before running the following commands. Prerequisites are Bash, Git, Python 3.11 or later, and the pinned Lean toolchain with Lake and `leanchecker` on the executable path. An Elan installation typically exposes these through `$HOME/.elan/bin`.

```bash
export PATH="$HOME/.elan/bin:$PATH"
C='paste the full commit from the public verification receipt here'
git clone --no-checkout https://github.com/eldernos/MathematicsResearch.git owner-replay-101
cd owner-replay-101
git checkout --detach "$C"
bash scripts/owner_replay.sh --expected-rev "$C" --run-negative-fixtures
```

For a shorter command that still rebuilds and checks the full closure, omit `--run-negative-fixtures`.

```bash
bash scripts/owner_replay.sh --expected-rev "$C"
```

The first line gives the report directory. Use `--out-dir DIR` to choose a new directory outside the repository. Read both the result and its scope in `report.txt`. The directory also contains `report.json`, build and consumer logs, one log per kernel replay, and diagnostic logs when fixtures run. A failed preflight exits before producing a new report. A later failure writes a report marked FAIL.

To repeat a run using a separately obtained successful report, pass its path to `--receipt-mode REPORT.json` in place of `--expected-rev`. Receipt mode checks the revision, tree, and replay input digests and runs the full verification again. Select `--run-negative-fixtures` explicitly to repeat the fixtures. Use a trusted copy of the receipt for checkout identity.

## What the verifier checks

- It checks the supplied revision, the clean checkout, Lean `v4.36.0`, the Mathlib pin `fc4f59e577feb1a4956671bc04ac18aaaf8cd842`, and the SHA-256 digests of the manifest and consumer. It checks the declared Git revisions of the dependency checkouts.
- It uses a detached copy of the selected source tree and builds the imports with `lake build --wfail`. The scratch tree starts without project build products. With an existing dependency cache under `.lake/packages`, the runner copies the dependency sources and their build products. Otherwise it uses `lake exe cache get`, which can fetch dependency sources and compiled artifacts. Elan can also fetch the pinned toolchain if it is absent. A warm run may still need network access if its dependency cache or toolchain is incomplete.
- In the [independent consumer](OwnerReplay.lean), Lean checks by `rfl` that each separately written expected proposition is definitionally equal to the type of the whole declaration. The run uses `-DwarningAsError=true`. The 25 inherited comparisons cover half-open sample counts, star and extreme discrepancy, ordinary and persistent first failure, both Fourier decay conditions, Bernoulli divergence and its infimum, log ranges, bit costs, the golden ratio, conjugation and order membership. Bit length is zero at zero and one plus the floor of the binary logarithm at positive integers. Two more comparisons identify the fractional part as the real number minus its floor and characterize ⌈log₂ n⌉ ≤ e by n ≤ 2ᵉ.
- For each of the five quadratic data records, Lean proves that an inhabitant exists exactly when the stated coordinates and constraints exist. One direction reads every field. The other supplies the constructor from those constraints alone, so an added premise breaks the check. These equivalences describe the hypotheses, without asserting that every target satisfies them.
- Every selected theorem’s transitive axiom set must lie within `{propext, Classical.choice, Quot.sound}`. The runner cross-checks the built and imported project module sets and calls `leanchecker -v` separately for each imported `NormalityChecker.*` module. The report gives the formula, source location, assumptions, scope, axiom set and replay state for each declaration.

The trusted inputs include the operating system, Git, Python, Lean, Lake, `leanchecker`, and the toolchain and dependency binaries. The project-module replay relies on that dependency environment. The digest and pin checks detect input drift. Readers still need to check that the shared definitions describe the intended mathematics and that the complete prose claims follow from the formal statements and any written deductions. The comparator checks identity, so it can reject a differently formulated claim even when that claim is mathematically true.

Track E adjudicated all 97 remaining historical pre-Phase-93 mixed rows. Its classes were 7 retained, 2 retained with wording repairs (CC-35 and GF-199), 55 downgraded to paper and 33 downgraded to paper with wording repair. The cumulative queue of 225 closes with 33 retained, 192 downgraded with Lean links preserved, and zero unassessed historical mixed rows. Paper-only records, held claims and the paper portions of mixed records remain outside the kernel replay. The changing-base and machine-model results supply no fixed-base irrationality or normality proof for classical constants and no universal-machine or bit-time proof. Cross-model review and kernel verification have distinct roles from independent human peer review. [Track E ledger](../../phase100/Coverage/README.md)

## Negative controls

The fixture run requires **29 rejections in 25 groups**. The [16 inherited groups](../../phase100/OwnerReplay/README.md#negative-controls) account for 20 mutations. Each new group changes one expected type and requires Lean’s type mismatch diagnostic. Rejection establishes a difference in the statements. It does not establish a mathematical counterexample.

| Group | Changed statement |
| --- | --- |
| `split-witness` | H-49 allows independent bases for size and discrepancy. |
| `late-constant` | H-50 chooses *K* after *N*. |
| `weak-discrepancy` | H-49 allows equality at the threshold. |
| `missing-horizon` | H-50 drops *N* ≥ 5. |
| `uncapped-return` | H-51 omits the polynomial cap and its constants. |
| `exponential-bits` | H-50 allows 2ᴱ bits where the stated budget is *E*. |
| `steering-sign` | H-52 uses +12 in both endpoints of the return test. |
| `missing-irrationality` | H-53 loses its irrationality premise. |
| `bounded-star` | H-49 uses star discrepancy. |

No new headline here concerns a logarithm digit bound, a Taylor state, nearest-integer distance or odd moments. Promotion of a conditional logarithm bound and substitution of odd support for odd moments therefore have no targets in this bundle. The inherited conditional and promotion controls remain in force.
