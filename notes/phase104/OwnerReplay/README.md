# Phase 104 owner replay

At tolerance **1/2**, the [forcing theorem H-103](../../../NormalityChecker/Phase104Forcing.lean)
and [upper summability theorem H-105](../../../NormalityChecker/Phase104Upper.lean)
start with a probability measure μ on ℝ. For some real C ≥ 0 and H, require
|μ̂(k)| ≤ C exp(−13√log |k|) for every integer k with |k| ≥ H.
Let I be the infimum of the Bernoulli relative entropy D(p+1/2 ‖ p) for
0 < p < 1/2.

* One minimizing p in [5/16,1/3] works for every such μ. Write N = n+2,
  h = ⌊N(p+1/2)⌋ + 1 and a = Pr(Bin(n,p) ≥ h). Let E_b be the event
  that at least h of the fractional parts of bⁱx, for 2 ≤ i < N, lie in
  [0,p). For all sufficiently large n, every integer b ≥ ⌈exp(N/2)⌉
  satisfies a(1−N⁻⁸) ≤ μ(E_b) ≤ a(1+N⁻⁸). For each separated pair,
  μ(E_b ∩ E_c) ≤ a²(1+N⁻⁸). Both rows use the same x.
* For any list of natural numbers injective on positive indices and any
  rational q > I, sum over N the probability that **all** trials from
  1 through ⌈exp(qN)⌉ have star discrepancy ≤ 1/2. That sum is finite.
  This is the upper input of the [conditional transfers](../../../NormalityChecker/Phase102Transfer.lean).
  The lower input concerns extreme discrepancy and a floor prefix.

The [expectation and proof map](Expected.md) distinguishes the mathematical
targets from the precise Lean statements. The [consumer](OwnerReplay.lean)
checks entire theorem types and the [manifest](manifest.json) states each
claim's assumptions and scope. H-54 through H-56 retain their original
premises. An upper summability estimate alone gives no four-limit law.
The fixed-tolerance comparison gives no uniform onset for shrinking tolerances.

## Run from a clean proof commit

Use Linux, Bash, Git, Python 3.11 or later and Elan with the pinned Lean
4.36.0 toolchain, Lake and leanchecker. Obtain the **40-character proof
commit C** from the Phase 104 verification receipt. The receipt itself
belongs to a later commit. From a fresh directory run

```bash
export PATH="$HOME/.elan/bin:$PATH"
C='replace with the full proof commit from the receipt'
git clone --no-checkout https://github.com/eldernos/MathematicsResearch.git owner-replay-104
cd owner-replay-104
git checkout --detach "$C"
OUT="$(mktemp -d)/replay"
bash scripts/owner_replay.sh --expected-rev "$C" --run-negative-fixtures --out-dir "$OUT"
cat "$OUT/report.txt"
```

Omit `--run-negative-fixtures` to skip only the adverse tests. Omit
`--out-dir` to let the runner choose a new directory under /tmp. For
another run on the same checkout, replace `--expected-rev "$C"` with
`--receipt-mode "$OUT/report.json"` using a trusted successful report
and choose a fresh output directory. The command at
`7b2f078d3e5331209c5a41e62f909a1ef9128666` still runs the
[Phase 103 replay](../../phase103/OwnerReplay/README.md) with its own pins.

The [runner](check_replay.py) checks the clean revision, tree, toolchain,
Mathlib commit `fc4f59e577feb1a4956671bc04ac18aaaf8cd842`, dependency
revisions and SHA-256 digests of the consumer and manifest. It builds the
project imports afresh with `lake build --wfail` in a detached copy. It
copies available dependency products or runs `lake exe cache get`.
Allow disk space for the copy and network access for missing dependencies.
The operating system, Git, Python, toolchain and dependency binaries are trusted.

The consumer runs with warnings as errors, compares each full proposition
by definitional equality and collects transitive axioms. Only subsets of
`propext`, `Classical.choice` and `Quot.sound` are accepted. The runner
compares the sets of built and imported project modules and invokes
`leanchecker -v` separately for each. There is no exemption for the
historical unused variable warning in Phase70Cosine in the wider project.

## Read the evidence

Read the status and totals in `report.txt` or `report.json`, including the
actual number of replayed modules. For each declaration check its source
location, complete formula, hypotheses, axioms and individual module log.
H-36 and H-37 share one proposition. The four explicit controls remain
C-01 and X-01 through X-03. A conditional label preserves an input that
the displayed implication assumes. See the [earlier scope map](../../phase103/OwnerReplay/README.md)
for H-01 through H-81, including steering and Schanuel premises.

H-82 through H-105 add 24 theorem comparisons and 35 comparisons of
definitions and recursion equations to the preceding 81 headlines, four
controls and 85 shared checks. Through H-105 the roster therefore covers
109 declarations and 108 distinct propositions. The earlier 67 mutations
in 63 groups and the 18 bracket mutations below give 85 mutations in 81
groups. These counts specify the scope through the upper input. Check
the report for all additions and whether the fixture run was requested.

| Interface | Changes tested in the bracket fixtures |
| --- | --- |
| Stopped paths | Replace a frozen hat, exclude the last prefix time, shift the original count, change the terminal binomial threshold. |
| Noise and Fourier coefficients | Omit normalization, alter the bandwidth, add the paired frequency instead of subtracting it, drop the hat zero-mode norm. |
| Error accounting | Compare leakage to a single tail, charge leakage inside each leaf, charge only one row in a pair, use an absolute pair error. |
| Shared experiment | Drop the power shift, remove the decay prefactor, take two independent integrals. |
| Counts and transfer | Round at the retained horizon, admit equality as failure, substitute the lower input for the upper one. |

Each bracket mutation must produce exactly one type mismatch at reflexivity
in its own command interval. See `negative-brackets.lean` and
`negative-brackets.log` in the output directory. Syntax errors, timeouts and
unrelated failures do not count. A changed statement can be mathematically
true and still differ from the required proposition. Automated checks and
cross-model review do not constitute independent human peer review.
