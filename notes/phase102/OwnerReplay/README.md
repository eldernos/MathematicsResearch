# Phase 102 owner replay

At tolerance one half, summable extreme failure probabilities imply four almost-everywhere lower rates. Add summable probabilities of no star failure and take a fixed admissible list to obtain four limits. **These transfers are conditional.** The analytic law at coefficient 13 remains a paper proof. No replay here derives the prefix estimates from Fourier decay.

The [consumer](OwnerReplay.lean) compares **65 declarations** representing **64 distinct propositions** across 61 headlines and four controls. H-36 and H-37 share a type. All 53 earlier headlines, four controls and 27 earlier comparisons remain, including steering in H-24, H-25 and H-29 and Schanuel’s conjecture in X-01. At proof commit `e9d7052c8602c65eb7c6b25443ed9f14a89e77d2` the same command selects the [Phase 101 bundle](../../phase101/OwnerReplay/README.md). The [manifest](manifest.json) records the assumptions and scope of each claim.

## Translation from the frozen expectations

[Eight mathematical types](Expected.md) were committed at `489d33d0` before reading the candidate Lean files at `5a8dc3e6`. The Lean consumer was written after that comparison. The following changes explain the differences from the first reading.

* **H-54 to H-56 · [Transfers](../../../NormalityChecker/Phase102Transfer.lean).** Write I for the Bernoulli rate at one half. For every rational 0 < q < I the extreme event uses positive trials through ⌊exp(qN)⌋. Its probability has a summable nonnegative extended-real majorant, equivalent to summability by comparison and by choosing the probabilities themselves. For rational q > I the no-star-failure event uses **⌈exp(qN)⌉**, correcting the frozen floor. This larger prefix makes the no-failure event smaller. The premise sums the event measures directly. Failure means strict excess. Each list is chosen before the almost-everywhere point. H-54 allows any list. H-55 requires injectivity on positive indices and bases at least two. H-56 uses j + 1 and concludes limits for consecutive endpoints. The four scans combine ordinary and persistent tests with extreme and star discrepancy. Persistent failure allows any later sample size including the present one.
* **H-57 · [Partners](../../../NormalityChecker/Phase102Partners.lean).** Require K ≥ 1 explicitly. Both nonzero rows start at time 2 and end at d < N, with at least one final coefficient nonzero. Coefficients lie in [−K,K]. The strict residual cutoff is H^(d−1). Ordered pairs include the diagonal when eligible. Witnesses do not multiply the count.
* **H-58 and H-59 · [Trace](../../../NormalityChecker/Phase102Trace.lean).** The five coefficients are evaluated at steps 1 and −1. The Laurent algebra has integer exponents and coefficients modulo seven. The Cartier map takes coefficient 7i+r. Applying r then s selects 49i+7s+r. Odd exponents give zero constant term for this autocorrelation only. This does not lift the identity to characteristic zero.
* **H-60 · [Budget](../../../NormalityChecker/Phase102Budget.lean).** B is nonnegative real, the increments are real and j starts at zero. The dyadic term is N times (1/2)^j. There is no nonnegativity assumption on the increments.
* **H-61 · [Layer](../../../NormalityChecker/Phase102Budget.lean).** The formal object is a finite sum over selected coefficient vectors with a specified integer frequency map. Identifying it with an integral difference is a separate obligation. The measure need not be a probability. Decay has prefactor C ≥ 0 and coefficient 100 above H, with H ≤ exp(Nd/16). Every selected frequency meets that separation. Entries are bounded by K and vanish after d. Each row norm sum on [−K,K] is bounded by 2 raised to its level times its zero norm. Levels through d sum to at most 30√(Nd). The error bound multiplies C exp(−4√(Nd)) by the product of the zero norms.

The 19 additional comparisons cover the five order and endpoint definitions, four prefix events and inputs, four row and pair definitions, four Laurent checks and two Fourier conventions. The consumer imports 134 project modules at the comparison revision, up from 130. The runner checks actual closure equality and replays each module separately. The inherited unused variable warning at Phase70Cosine line 234 belongs to the earlier build. No warning exemption is added.

## Clean-room replay

On Linux, use a new directory and obtain the full 40-character proof commit *C* from the separately supplied public verification receipt. Put that value in `C` before running the following commands. Prerequisites are Bash, Git, Python 3.11 or later, and the pinned Lean toolchain with Lake and `leanchecker` on the executable path. An Elan installation typically exposes these through `$HOME/.elan/bin`.

```bash
export PATH="$HOME/.elan/bin:$PATH"
C='paste the full commit from the public verification receipt here'
git clone --no-checkout https://github.com/eldernos/MathematicsResearch.git owner-replay-102
cd owner-replay-102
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
- In the [independent consumer](OwnerReplay.lean), Lean checks by `rfl` that each separately written expected proposition is definitionally equal to the type of the whole declaration. The run uses `-DwarningAsError=true`. The first 25 comparisons cover half-open sample counts, star and extreme discrepancy, ordinary and persistent first failure, both Fourier decay conditions, Bernoulli divergence and its infimum, log ranges, bit costs, the golden ratio, conjugation and order membership. Bit length is zero at zero and one plus the floor of the binary logarithm at positive integers. Two more comparisons identify the fractional part as the real number minus its floor and characterize ⌈log₂ n⌉ ≤ e by n ≤ 2ᵉ.
- For each of the five quadratic data records, Lean proves that an inhabitant exists exactly when the stated coordinates and constraints exist. One direction reads every field. The other supplies the constructor from those constraints alone, so an added premise breaks the check. These equivalences describe the hypotheses, without asserting that every target satisfies them.
- Every selected theorem’s transitive axiom set must lie within `{propext, Classical.choice, Quot.sound}`. The runner cross-checks the built and imported project module sets and calls `leanchecker -v` separately for each imported `NormalityChecker.*` module. The report gives the formula, source location, assumptions, scope, axiom set and replay state for each declaration.

The trusted inputs include the operating system, Git, Python, Lean, Lake, `leanchecker`, and the toolchain and dependency binaries. The project-module replay relies on that dependency environment. The digest and pin checks detect input drift. Readers still need to check that the shared definitions describe the intended mathematics and that the complete prose claims follow from the formal statements and any written deductions. The comparator checks identity, so it can reject a differently formulated claim even when that claim is mathematically true.

Track E adjudicated all 97 remaining historical pre-Phase-93 mixed rows. Its classes were 7 retained, 2 retained with wording repairs (CC-35 and GF-199), 55 downgraded to paper and 33 downgraded to paper with wording repair. The cumulative queue of 225 closes with 33 retained, 192 downgraded with Lean links preserved, and zero unassessed historical mixed rows. Paper-only records, held claims and the paper portions of mixed records remain outside the kernel replay. The changing-base and machine-model results supply no fixed-base irrationality or normality proof for classical constants and no universal-machine or bit-time proof. Cross-model review and kernel verification have distinct roles from independent human peer review. [Track E ledger](../../phase100/Coverage/README.md)

## Negative controls

The fixture run requires **41 rejections in 37 groups**. The [inherited 25 groups](../../phase101/OwnerReplay/README.md#negative-controls) account for 29. Each new mutation must give a Lean type mismatch except for reversed digits, which must leave an unsolved coefficient equality. Rejection establishes a difference in statements, even when a changed statement could separately be true.

| Claim | Mutations |
| --- | --- |
| H-54 | Replace liminf by convergence or allow equality in extreme failure. |
| H-55 | Drop the upper input. |
| H-56 | Drop the lower input. |
| H-57 | Start one row at time one or omit the factor two for ordered pairs. |
| H-58 | Omit odd parity. |
| H-59 | Restrict the residue to nonnegative integers or reverse the two Cartier digits. |
| H-60 | Charge eleven initial levels. |
| H-61 | Remove the relative factor or impose unit prefactor in the decay premise. |

The replay makes no fixed-coefficient analytic transfer, overlapping-box estimate, product-rate estimate for exceptional pairs or characteristic-zero lifting claim. These paper questions have no corresponding formal assertion in the bundle.

## Development check · 31 December 2026

On Hail the strict consumer exited zero with 65 claims, 46 definition checks and 134 distinct imported project modules. All target names, source lines, definition IDs and allowed axiom sets matched. The consumer output SHA-256 was `57c3a1b30ce56a601872e3d73439e666931d972e1f508ebb3a95d83597b6bc0f`. Separate `lake env leanchecker -v` runs passed for Phase102Transfer, Phase102Partners, Phase102Trace and Phase102Budget. The twelve new fixtures each exited one with the diagnostic specified above. An exploratory sixth-power substitution exhausted the heartbeat budget and was discarded. The residue-domain control gave a direct mismatch instead.

This check reused a shared build with 485 project modules. Its full build set consequently fails the isolated closure equality test. The clean-room command above is required to verify exact closure equality, replay all 134 modules and repeat inherited fixtures at the final proof commit.
