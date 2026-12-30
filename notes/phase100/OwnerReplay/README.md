# Phase 100 owner replay

For each integer *N* ≥ 5 and each *x* in {√34, √3}, there is an integer base *b* ≥ 2 for which the extreme discrepancy of the first *N* fractional parts {bⁱx}, with 0 ≤ *i* < *N*, exceeds 3/4 + 1/(8*N*). Extreme discrepancy is the supremum, over half-open intervals in [0, 1), of the absolute difference between the sample fraction in the interval and its length. H-36 through H-38 compare the exact Lean statements for these two roots, including the second proof for √34. [Lean source](../../../NormalityChecker/Phase100SteeringClosure.lean) · [Proof note](../SteeringClosure/README.md)

The replay covers **52 unique declarations** and **51 distinct propositions**. Of the 48 headline declarations, H-36 and H-37 prove the same proposition about √34. Lean checks equality of their types. The other four declarations are explicit controls. The [manifest](manifest.json) groups the headlines under five public topics.

Only selected formal claims are checked. A draft that relies on an implication still owes a proof of any premise it promises to establish. BaseRange and OrderCost have only selected formal cores in this replay. A pass gives no manuscript clearance.

## Clean-room replay

On Hail, use a new directory and obtain the full 40-character proof commit *C* from the separately supplied public verification receipt. Put that value in `C` before running the following commands. Prerequisites are Bash, Git, Python 3.10 or later, and the pinned Lean toolchain with Lake and `leanchecker` on the executable path. An Elan installation typically exposes these through `$HOME/.elan/bin`.

```bash
ssh hail
export PATH="$HOME/.elan/bin:$PATH"
C='paste the full commit from the public verification receipt here'
git clone --no-checkout https://github.com/eldernos/MathematicsResearch.git owner-replay-100
cd owner-replay-100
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
- In the [independent consumer](OwnerReplay.lean), Lean checks by `rfl` that each separately written expected proposition is definitionally equal to the type of the whole declaration. The run uses `-DwarningAsError=true`. The 25 shared comparisons cover half-open sample counts, star and extreme discrepancy, ordinary and persistent first failure, both Fourier decay conditions, Bernoulli divergence and its infimum, log ranges, bit costs, the golden ratio, conjugation and order membership. Bit length is zero at zero and one plus the floor of the binary logarithm at positive integers.
- For each of the five quadratic data records, Lean proves that an inhabitant exists exactly when the stated coordinates and constraints exist. One direction reads every field. The other supplies the constructor from those constraints alone, so an added premise breaks the check. These equivalences describe the hypotheses, without asserting that every target satisfies them.
- Every selected theorem’s transitive axiom set must lie within `{propext, Classical.choice, Quot.sound}`. The runner cross-checks the built and imported project module sets and calls `leanchecker -v` separately for each imported `NormalityChecker.*` module. The report gives the formula, source location, assumptions, scope, axiom set and replay state for each declaration.

The trusted inputs include the operating system, Git, Python, Lean, Lake, `leanchecker`, and the toolchain and dependency binaries. The project-module replay relies on that dependency environment. The digest and pin checks detect input drift. Readers still need to check that the shared definitions describe the intended mathematics and that the complete prose claims follow from the formal statements and any written deductions. The comparator checks identity, so it can reject a differently formulated claim even when that claim is mathematically true.

Track E adjudicated all 97 remaining historical pre-Phase-93 mixed rows. Its classes were 7 retained, 2 retained with wording repairs (CC-35 and GF-199), 55 downgraded to paper and 33 downgraded to paper with wording repair. The cumulative queue of 225 closes with 33 retained, 192 downgraded with Lean links preserved, and zero unassessed historical mixed rows. Paper-only records, held claims and the paper portions of mixed records remain outside the kernel replay. The changing-base and machine-model results supply no fixed-base irrationality or normality proof for classical constants and no universal-machine or bit-time proof. Cross-model review and kernel verification have distinct roles from independent human peer review. [Track E ledger](../Coverage/README.md)

## Phase 99 to Phase 100 ID map

The [Phase 99 bundle](../../phase99/OwnerReplay/README.md) remains replayable at its Phase 99 pin, `09aa744a0222be9d4171aa56b0ba14e2a1174f65`. The current runner selects the Phase 100 bundle at a Phase 100 checkout. Every Phase 99 ID retains its target and expected proposition.

| Phase 99 | Phase 100 | Scope |
| --- | --- | --- |
| H-01 | H-01 | Upper taper test |
| H-02 | H-02 | Four natural-order ranges under Fourier decay |
| H-03 | H-03 | Four natural-order ranges for Lebesgue measure |
| H-04 | H-04 | Two-sided law for a prescribed admissible list |
| H-05 | H-05 | Plain and timed description costs |
| H-06 | H-06 | Printed consecutive-base limits under Fourier decay |
| H-07 | H-07 | Printed consecutive-base limits for Lebesgue measure |
| H-08 | H-08 | A countable family of admissible lists |
| H-09 | H-09 | Concrete literal machine and clock dichotomy |
| H-10 | H-10 | Description costs with bit caps |
| H-11 | H-11 | Repeated trials and asymptotic rate conversion |
| H-12 | H-12 | Quadratic-irrational trace discrepancies |
| H-13 | H-13 | Capped √2 trace |
| H-14 | H-14 | Capped golden-ratio trace |
| H-15 | H-15 | Strict half for quadratic irrationals |
| H-16 | H-16 | Strict half for √2 |
| H-17 | H-17 | Strict half for the golden ratio |
| H-18 | H-18 | Small fractional parts of polynomial powers |
| H-19 | H-19 | Small signed fourth-power fractional part |
| H-20 | H-20 | Strict three quarters from signed unit data |
| H-21 | H-21 | Strict three quarters for √2 |
| H-22 | H-22 | Strict three quarters for the golden ratio |
| H-23 | H-23 | Unsteered extreme bound for √34 |
| H-24 | H-24 | Conditional √34 steering with denominator five |
| H-25 | H-25 | Conditional √34 steering with denominator three |
| H-26 | H-26 | Quartic central-term cancellation |
| H-27 | H-27 | Two-term norm −2 autocorrelation identity |
| H-28 | H-28 | Unsteered extreme bound for √3 |
| H-29 | H-29 | Conditional √3 steering |
| H-30 | H-30 | Rational norm −1 obstruction for √3 |
| H-31 | H-31 | Integral norm −1 obstruction for √34 |
| H-32 | H-32 | Unsteered bound from signed unit data |
| H-33 | H-33 | Positive lower log rate at one decay constant |
| C-01 | C-01 | Constructed field end-to-end control |
| X-01 | X-01 | Conditional algebraic independence from Schanuel’s conjecture |
| X-02 | X-02 | Counterexample for surrogate acceptance |
| X-03 | X-03 | Counterexample for the upper test at tolerance ≥ 1 |

| New ID | Scope |
| --- | --- |
| H-34 | Strict extreme discrepancy from opposite-norm data |
| H-35 | Strict extreme discrepancy from norm −2 data |
| H-36 | Strict extreme discrepancy for √34 |
| H-37 | Second √34 proof using a different norm witness |
| H-38 | Strict extreme discrepancy for √3 |
| H-39 | Coordinate criterion from a rational norm −1 witness |
| H-40 | Coordinate criterion from a rational norm −2 witness |
| H-41 | Square-root criterion from a rational norm −1 witness |
| H-42 | Square-root criterion from a rational norm −2 witness |
| H-43 | Numerical base cap for strict half for a quadratic irrational |
| H-44 | Numerical base cap for strict half for √2, with constant 24 |
| H-45 | Numerical base cap for strict half for the golden ratio, with constant 60 |
| H-46 | Numerical base cap for the unsteered signed-unit bound |
| H-47 | Numerical base cap for the unsteered √2 bound, with constant 13 |
| H-48 | Numerical base cap for the unsteered golden-ratio bound, with constant 12 |

H-36 through H-38 establish the strict bounds for the two roots from the horizon bound alone. H-24, H-25 and H-29 remain implications with their original steering premises. [Steering proof note](../SteeringClosure/README.md) · [Numerical base size proof note](../QuadraticSize/README.md)

## Negative controls

The optional fixture run requires rejection of all 16 fixture groups with their expected diagnostics. It retains the Phase 99 controls `inequality`, `hypothesis`, `clock`, `quantifiers`, `surrogate`, `axiom`, `promotion`, `omission`, `swap` and `stale-pin`.

| New control | Rejected mutation |
| --- | --- |
| `steering-horizon` | H-38 drops the hypothesis *N* ≥ 5 for √3. |
| `norm-sign` | H-39 takes a positive instead of negative norm witness. |
| `one-sided-vs-circular` | H-36 tests star instead of extreme discrepancy. |
| `num-vs-bit-cap` | H-44 replaces *b* ≤ 2^*E* first by a bit-length bound of *E*, then by *b* ≤ *E*, where *E* = 24*N*(⌈log₂(*N*+1)⌉+1). The first checks identity even at the endpoint. The second drops the exponential. |
| `stale-conditional-summary` | Remove the Schanuel premise from X-01 or the steering premise from H-29, or mark X-01 as unconditional in the manifest. The two type mutations and the label mutation are checked separately. |
| `broken-article-map` | Point a topic at an unknown replay ID or truncate a referenced declaration name. Both are checked separately. |
