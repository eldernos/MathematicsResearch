# Phase 104 owner replay

**Four limits at tolerance 1/2.** Let μ be a probability measure on ℝ.
For some real C ≥ 0 and H, require
|μ̂(k)| ≤ C exp(−13√log |k|) for every integer k with |k| ≥ H.
Let I be the infimum of the Bernoulli relative entropy D(p+1/2 ‖ p) for
0 < p < 1/2.

Fix a countable family of lists L before sampling x. Each L takes distinct
integer values ≥ 2 on positive indices. At trial j ≥ 1 use b = L(j) and
the fractional parts of bⁱx for 0 ≤ i < N. Extreme discrepancy takes the
supremum of the absolute difference between frequency and length over
half-open intervals in [0,1). Star discrepancy restricts the left endpoint
to zero. A trial fails if discrepancy exceeds 1/2. In the persistent test
a failure at any length M ≥ N suffices. Write J(N) for the first failing
trial, or infinity if all pass.

For μ-almost every x, **log J(N)/N tends to I** for both discrepancies,
ordinary and persistent, simultaneously for every list in the family.
In natural order L(j) = j+1 the same four limits hold for the last
consecutive passing base, starting with endpoint 1 if base 2 fails.
See [H-115 through H-117](../../../NormalityChecker/Phase104Law.lean).

## The two summability inputs

* [H-103](../../../NormalityChecker/Phase104Forcing.lean) supplies one
  minimizing p in [5/16,1/3] for every such μ. Write N = n+2,
  h = ⌊N(p+1/2)⌋ + 1 and a = Pr(Bin(n,p) ≥ h). Let E_b be the event
  that at least h of the fractional parts of bⁱx, for 2 ≤ i < N, lie in
  [0,p). For all sufficiently large n, every integer b ≥ ⌈exp(N/2)⌉
  satisfies a(1−N⁻⁸) ≤ μ(E_b) ≤ a(1+N⁻⁸). For each separated pair,
  μ(E_b ∩ E_c) ≤ a²(1+N⁻⁸). Both rows use the same x.
  Separation means that every nonzero joint pattern in bandwidth
  N(N¹⁴−1) has absolute combined frequency at least exp(Nd/2),
  where d is its largest occupied exponent minus one.
* For any list injective on positive indices and rational q > I,
  [H-105](../../../NormalityChecker/Phase104Upper.lean) sums over N the
  probability that **all** trials from 1 through ⌈exp(qN)⌉ have star
  discrepancy ≤ 1/2. That sum is finite.
* [H-114](../../../NormalityChecker/Phase104Law.lean) also requires
  L(j) ≥ 2 for j ≥ 1. For every rational 0 < q < I, a summable majorant
  bounds the probability of **some** strict extreme failure through
  ⌊exp(qN)⌋ for every N. The [large-base bound](../../../NormalityChecker/Phase104Large.lean)
  includes all positive integer multipliers of x, which lets the
  [progression argument](../../../NormalityChecker/Phase104AllBases.lean)
  cover smaller bases.

The [expectation and proof map](Expected.md) distinguishes the mathematical
targets from the precise Lean statements. The [consumer](OwnerReplay.lean)
checks entire theorem types and the [manifest](manifest.json) states each
claim's assumptions and scope. The [conditional transfers H-54 through
H-56](../../../NormalityChecker/Phase102Transfer.lean) retain their original
premises. H-104, H-108, H-112 and H-113 also retain their input bounds.
The fixed-tolerance law gives no uniform onset for shrinking tolerances
and makes no claim that 13 is optimal.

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

The roster covers **117 headlines and four controls**, or 121 declarations
and 120 distinct propositions. It includes 130 shared definition and
equation checks. H-82 through H-105 added 24 headlines and 35 shared
checks. H-106 through H-117 add 12 headlines and ten shared checks,
including the explicit complex character in turns.
The earlier 67 mutations in 63 groups, 18 bracket mutations and 16 law
mutations give 101 mutations in 97 groups when requested.

| Interface | Changes tested in the bracket and law fixtures |
| --- | --- |
| Stopped paths | Replace a frozen hat, exclude the last prefix time, shift the original count, change the terminal binomial threshold. |
| Noise and Fourier coefficients | Omit normalization, alter the bandwidth, add the paired frequency instead of subtracting it, drop the hat zero-mode norm. |
| Error accounting | Compare leakage to a single tail, charge leakage inside each leaf, charge only one row in a pair, use an absolute pair error. |
| Shared experiment | Drop the power shift, remove the decay prefactor, take two independent integrals. |
| Counts and transfer | Round at the retained horizon, admit equality as failure, substitute the lower input for the upper one. |
| Covering | Drop leakage, rotate x before multiplication, start at power one, change the large-base cutoff, allow a zero multiplier. |
| Progressions and lower prefix | Omit the initial multiplier, reverse the minimum block length, use a ceiling. |
| Lists and limits | Drop injectivity or countability, allow base one, assume lower summability, move the family member outside the almost-everywhere quantifier, change 13 to 12, interchange persistence or endpoint conventions. |

Each bracket or law mutation must produce exactly one type mismatch at
reflexivity in its own command interval. See `negative-brackets.lean`,
`negative-law.lean` and their corresponding logs in the output directory.
Syntax errors, timeouts and unrelated failures do not count.
A changed statement can be mathematically
true and still differ from the required proposition. Automated checks and
cross-model review do not constitute independent human peer review.
