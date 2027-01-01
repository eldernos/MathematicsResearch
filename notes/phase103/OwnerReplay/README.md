# Phase 103 owner replay

For **n ≥ 100** retained coordinates put **N = n + 2**. Let I be the infimum
of the Bernoulli relative entropy D(u+1/2 ‖ u) over 0 < u < 1/2. The
[forcing and covering theorems](../../../NormalityChecker/Phase103FlagClosure.lean)
bound the integrated mass M of flagged leaves for a prescribed half-open arc.
Each leaf contributes its refinement scalar times the product of the actual
translated hat integrals.

* **Forcing, H-64.** One p in [5/16,1/3] attains I. For each n there is a
  common valid translation for which M N¹⁸ ≤ 10 Pr(Bin(n,p) ≥ h) and
  M N²⁴ ≤ 10 exp(28/3 − NI), with h = ⌊N(p+1/2)⌋ + 1. Start at level 5
  with flag constant 25.
* **Covering, H-65.** For each n and each 0 < v < 1 some common valid
  translation gives M N⁹⁹ ≤ 10 exp(28/3 − NI). Use ⌈N(v+1/2) − 4⌉,
  level 7 and flag constant 100. The comparison uses the common rate I.

These are **product-length** statements. Neither estimate assumes Fourier
decay. The orbit comparison, in which the retained coordinates share one x,
is a separate step.

## Reproduce the comparisons

Use Bash, Git, Python 3.11 or later and the pinned Lean toolchain with Lake
and `leanchecker`. Obtain the full proof commit C from the verification
receipt separately. In a fresh directory run

```bash
export PATH="$HOME/.elan/bin:$PATH"
C='paste the 40-character proof commit from the verification receipt here'
git clone --no-checkout https://github.com/eldernos/MathematicsResearch.git owner-replay-103
cd owner-replay-103
git checkout --detach "$C"
bash scripts/owner_replay.sh --expected-rev "$C" --run-negative-fixtures
```

Omitting `--run-negative-fixtures` still builds and replays the whole imported
project closure. The same command at
`0ece1e227de5822ee619d1220a7cc0321c441ed0` selects the
[Phase 102 replay](../../phase102/OwnerReplay/README.md).
Use `--out-dir DIR` for a new directory outside the checkout. For a repeat
run, replace `--expected-rev "$C"` with `--receipt-mode /path/to/report.json`
using a trusted successful report. Request fixtures explicitly on each run.
After preflight the runner prints the directory containing `report.txt`,
`report.json`, build and comparison logs and individual module logs.

The [runner](check_replay.py) checks the clean revision, tree, package revisions,
Lean v4.36.0, Mathlib `fc4f59e577feb1a4956671bc04ac18aaaf8cd842` and SHA-256
digests of the [manifest](manifest.json) and [consumer](OwnerReplay.lean).
It builds the imports with `lake build --wfail` in a detached copy without
project build products. It copies an available dependency cache or runs
`lake exe cache get`. Dependencies and toolchains can require downloads.
The operating system, Git, Python, toolchain and dependency binaries are
trusted. The consumer runs with warnings as errors. The inherited unused
variable warning at Phase70Cosine line 234 in the wider library is outside
this import closure. No warning exemption is needed here.

The consumer checks each complete theorem type by reflexivity and collects
its transitive axioms. The allowed set is `propext`, `Classical.choice` and
`Quot.sound`. The driver requires equality of built and imported project
module sets, then runs `leanchecker -v` separately for every project module.
The comparison at the extension revision imports **150 modules**, including
15 new ones. The roster contains **81 headlines and four controls**, giving
**85 declarations and 84 distinct propositions** because H-36 and H-37 share
a type. There are **85 shared comparisons** (46 inherited and 39 added).
These include proved equations and specializations as well as definitions.
Kernel replay and cross-model review do not constitute independent human
peer review.

## Proof map and scope

| Claims | Evidence | What the reader can check |
| --- | --- | --- |
| H-64, H-65, H-77 | Kernel-verified | [Optimal tilt](../../../NormalityChecker/Phase103FlagTilt.lean), [binomial estimate](../../../NormalityChecker/Phase103FlagBinomial.lean) and [assembly](../../../NormalityChecker/Phase103FlagClosure.lean). The optimizer precedes n. The translation may depend on n and the prescribed arc. |
| H-66, H-71–73, H-79 | Kernel-verified | [Refinement](../../../NormalityChecker/Phase103FlagHat.lean) and [integrated leaves](../../../NormalityChecker/Phase103FlagIntegral.lean). Partition, one-period mass, integral ratios and the actual sum. |
| H-67, H-68, H-74, H-75 | Kernel-verified | [Cut consistency](../../../NormalityChecker/Phase103FlagCost.lean) and [virtual refinement](../../../NormalityChecker/Phase103FlagPaths.lean). Completing frozen paths preserves the stopped mass. |
| H-76, H-78 | Kernel-verified | [One level](../../../NormalityChecker/Phase103FlagCost.lean) and [sum of levels](../../../NormalityChecker/Phase103FlagMass.lean) under the explicit tilt inequality. |
| H-69 | Kernel-verified | [Terminal comparison](../../../NormalityChecker/Phase103FlagTerminal.lean) for two independent binomial tails with one integer threshold. |
| H-70 | Kernel-verified | [Finite Fourier layer](../../../NormalityChecker/Phase103ThresholdLayer.lean) under the stated decay, support, separation, row and prefix inequalities. |
| H-80 | Kernel-verified | [Shared-point integral](../../../NormalityChecker/Phase103FlagOrbit.lean). The actual exponent is one above the budget time. The onset, separation and inclusive prefix and coordinate bounds are premises. |
| H-81 | Kernel-verified | [No-success probability](../../../NormalityChecker/Phase103FlagVariance.lean). The exceptional pairs come from H-57. Measurability and the single and good-pair estimates remain premises. |
| Fourier decay at 13 implies LowerInput | Paper proof | [Lower argument](../../phase102/Lower/README.md). No such Lean implication is replayed. The smoothed brackets and the small-base sum still need formal proofs. |
| Fourier decay at 13 implies UpperInput | Paper proof | [Upper argument](../../phase102/Upper/README.md). No such Lean implication is replayed. The event estimates needed for the finite variance theorem and their summability still need formal proofs. |
| H-54–56 | Conditional | [Transfers](../../../NormalityChecker/Phase102Transfer.lean) at tolerance 1/2. The lower statement needs lower summability. The four limits use both inputs for the same fixed admissible list, with a separate natural-order specialization. |
| Full formal composition at 13 | Open | The written argument keeps coefficient 13, tolerance 1/2 and the predetermined list through the four limits. The conditional Lean transfer has no decay coefficient in its hypotheses. |

The [earlier evidence boundaries](../../phase102/OwnerReplay/README.md)
continue to apply, including steering in H-24, H-25 and H-29 and Schanuel's
conjecture in X-01. The replay establishes no fixed-base result for a
classical constant.

## Translation of the frozen expectations

The [independent specifications](Expected.md) were frozen at
`c9275c8ff51db27bccd4beb26e5f90996fafb022` before reading the new sources.
The target names and constants were supplied in advance. [The supplement](Supplement.md) records the separate initial readings for H-80 and H-81 and the subsequent shift of the power index. The consumer was
written after examining the implementation.

**Geometry.** Rotate the left endpoint to zero and use the fractional part
of a real lift to test [0,v). The last level L is the least l with N¹⁰ ≤ 2ˡ,
equivalent to ⌈10 log₂ N⌉ here. With ε = N⁻¹² the
[translation](../../../NormalityChecker/Phase103FlagGrid.lean) lies strictly
between ε and 2⁻ᴸ − ε. Every translated finest-grid point misses v by more
than ε, including integer translates. All coarser grids are subsets.
Thus no change of origin is needed. The natural ceiling of (v−θ)2ˡ clips
negative values to zero. The validity predicate also compares each integer
label with the enlarged closed interval on the real line. Activity means
both a hit and a miss. Avoidance excludes tangencies that could otherwise
distinguish this from endpoint contact.

**Recursions.** The [core](../../../NormalityChecker/Phase103FlagCore.lean)
uses finite rows, indexed by n sites. No sample-time map is required for
this mass. The consumer checks both equations of each recursion. Zero
remaining steps gives zero flags, even on an overloaded row. Otherwise
impossible and certain counts stop first. Strict overload then contributes
the product of stored integrals, or one in the probability recursion.
The deterministic level bound drops the certainty test and any requirement
that overload first occurs here. It sums through L−1 only.

For example, at level 5 one factor integrates to 1/32. Its three child
integrals are 1/64 each. Applying scalars 1, 1/2, 1/2 gives contributions
1/64, 1/128, 1/128, hence probabilities 1/2, 1/4, 1/4. An inactive
factor retains 1/32 at its sole central placeholder. The stored integral
can therefore be coarser than the label. Interval integration from 0 to 1
gives the same length integral as [0,1) since endpoints have zero length.

**Relative precision.** The binomial sum includes h and n, with zero for
h > n. H-69 compares summed tails directly for p ∈ [5/16,1/3] and
|q−p| ≤ 8/N¹⁰ with factors exp(±32/N⁹). The consumer also specializes
both inequalities to h = ⌊N(p+1/2)⌋ + 1, keeping p when q changes.
H-70 uses a finite type in universe zero and a measure on ℝ. The retained
index T corresponds to d−1 for last occupied time d. The prefix includes T,
and later frequencies vanish. C, γ and c are nonnegative. The onset H,
B and δ have no separate sign constraints. The margin is B log 2 + δ ≤ c√γ.
Only positive δ gives decay. The conclusion retains the product of all
zero-mode norms. For H-80 a separate first reading used the unshifted version. Here both the integral and signed frequency use the extra power. The budget time is unchanged. H-81 has an explicit universe argument so that the type comparison checks the entire abstract probability-space statement. The test dropping the diagonal allowance is false already for one fair coin at N=0. Proving a prefix budget for the actual stopped leaves
and identifying a finite sum with the smoothed orbit error remain separate.

## Negative controls

The fixture run requires **67 rejected mutations in 63 groups**, including
the [43 earlier mutations in 39 groups](../../phase102/OwnerReplay/README.md#negative-controls).
The 24 new checks share imports. Each changed command must produce its own
type mismatch or failed reflexivity proof in its recorded line interval.
Syntax errors, timeouts and unrelated failures cannot substitute.

| Interface | Mutations |
| --- | --- |
| Refinement and freezing | Double a neighbor scalar, drop its probability, admit every frozen child, replace a stored integral. |
| Stopping and normalization | Flag at the terminal level, permit equality at overload, add a level, normalize by one extra coordinate, omit the parent integral. |
| Geometry and counts | Reverse the shift, close the right endpoint, change forcing rounding or the covering loss, exclude k = n, omit the covering translation condition. |
| Shared orbit and variance | Lose the sign, omit the power shift, use separate integrals, omit the diagonal or charge exceptional pairs at product cost. |
| Relative estimates | Drop the forcing tail, recenter the perturbed threshold, drop the zero-mode product, remove the δ charge. |

Rejection establishes a difference from the expected statement. Some
mutated statements could separately be true.
