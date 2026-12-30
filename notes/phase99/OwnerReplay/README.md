# Owner replay for selected formal claims

Run this from the root of a clean Linux checkout. Obtain the **full 40-character commit** from the verification receipt or the person supplying the checkout and set `REV` to that value. Taking the value from the checkout itself would skip the independent identity check.

```bash
bash scripts/owner_replay.sh --expected-rev "$REV"
```

The first line gives a new output directory under `/tmp`. Open `report.txt` there. Read **Unverified scope and holds** even when the command exits 0. Each row gives a plain-language statement, hypotheses, proof boundary, exact Lean name and source line, comparison, axioms and test command. The same directory holds `report.json`, the build and consumer logs and one log per kernel invocation. A failure before the output directory is created is reported on standard error. A later failure leaves a failed report. Never rely on a partial log or on a row from a failed run.

## What a pass means

The [manifest](manifest.json) selects 37 propositions. The [independent consumer](OwnerReplay.lean) states each expected formula in Lean. For example, it fixes the order in which a list and a set of measure one are chosen, the direction of a clock inequality and the exact discrepancy margin. Its `replay` command uses the entire theorem with explicit arguments enabled. Lean must prove by reflexivity that the inferred proposition equals the separately written one. The shared predicates in this file spell out the repeated formulas.

| IDs | Scope to read alongside the result |
| --- | --- |
| H-01–05 | [Upper test and GF-712](../../phase98/UpperTest/README.md), including four consecutive ranges, fixed order, plain cost and the clock premise. |
| H-06–11 and H-33 | [Printed claims](../PrintClosure/README.md) for consecutive bases, countably many predetermined lists, the literal machine, bit caps, repeated trials and one-constant decay. |
| H-12–14 | [GF-713](../../phase98/QuadraticLean/README.md) for quadratic irrationals and two capped examples. The capped result beats 7/16. |
| H-15–17 | [Strict half](../StrictHalf/README.md) for every quadratic irrational, √2 and φ from N = 3. The base can change with N. |
| H-18–22 and H-32 | [Qualitative steering and mixed traces](../ThreeQuartersLean/README.md). With norm −1 unit data and irrationality, extreme discrepancy exceeds 3/4 + 1/(8N) from N = 5. √2 and φ need only the horizon condition. |
| H-23–31 | [Opposite norms](../OppositeNorms/README.md). The strict √34 and √3 implications retain their signed quartic steering premises. The unsteered margins lie below 3/4. The quartic cancellation and autocorrelation are algebraic identities. |
| C-01 | The complete [LS-85 main theorem](../../phase92/FieldLean/README.md) over the rationals, including the two effective onsets. |
| X-01–03 | A Schanuel implication, a surrogate that accepts below half, and a failed upper test outside the tolerance domain. |

The difference between a domain restriction and an outstanding proof matters. A theorem about fixed tolerances between zero and one can simply assume that restriction. A draft claiming to construct a suitable integer *q* must discharge the steering condition. A proved implication from SchanuelStatement leaves that premise open here. Even with standard axioms throughout, conditional rows verify only the displayed implication.

This replay leaves paper arguments, outside sources and editorial holds in place. In particular it gives no bit-complexity proof, GF-697 compiler, shrinking-tolerance law, universal-machine optimality or fixed-base normality result for the quadratic examples. It does not assess the entire 1,020-entry opening roster, its additions or the [97 unassessed historical rows](../Coverage/README.md). The three paper-heavy drafts stay on hold. Neither a kernel check nor cross-model review is independent human peer review.

## Preconditions and options

- Use Bash, Git, Python 3.10 or newer, and the Lean toolchain on PATH. On Hail a noninteractive shell may need `export PATH="$HOME/.elan/bin:$PATH"`. Allow room for a separate checkout, a copy of the dependencies and a fresh project build. Use a local filesystem with space for several GiB and enough memory for four concurrent checker processes.
- Require `leanprover/lean4:v4.36.0` and the Mathlib commit `fc4f59e577feb1a4956671bc04ac18aaaf8cd842` from the Lake manifest. Supply a trusted, self-contained package cache under `.lake/packages`, or allow network access for `lake exe cache get` in the disposable checkout. The latter may download packages. Use a normal Git checkout without external cache links or custom Lean search paths.
- Commit or move unrelated changes yourself before running. The runner rejects tracked changes, nonignored untracked files and ignored inputs in the selected source directories. It never resets, switches, cleans or builds in the owner's working tree.
- `--out-dir DIR` selects a **new** directory outside the repository. Existing directories are refused. Preserve the report with its commit and tree.
- `--receipt-mode FILE` replaces `--expected-rev`. Pass the JSON report of a successful run obtained through a trusted channel. The runner compares both commit and tree and repeats the checks. This mode does not authenticate the receipt.
- `--run-negative-fixtures` adds the ten rejection tests below. Use it for the verification receipt.

```bash
bash scripts/owner_replay.sh --expected-rev "$REV" --run-negative-fixtures --out-dir "$OUT"
```

## How the runner checks the result

The [runner](check_replay.py) checks the revision and pins before building. It locks the reviewed manifest and consumer with SHA-256, including translations, targets and exclusions. A deliberate revision needs a new review of both files and updated hashes. The Git pin identifies the complete source. No future integration commit is embedded in the code.

In a temporary clone of this commit it uses a private copy of cached dependencies when available and starts without project objects. It calls `lake build --wfail` on the consumer's ten project imports and then runs

```bash
lake env lean -DwarningAsError=true notes/phase99/OwnerReplay/OwnerReplay.lean
```

The consumer reports the imported project modules from Lean's environment. The runner compares that set with all fresh project objects and runs `lake env leanchecker -v MODULE` separately on each. Each process must report replay of the requested module and exit successfully. The JSON field `kernel_seconds` lists these modules and individual times. The wall time includes overlapping processes.

For every target, the consumer reads the actual declaration range, checks theorem kind and follows proof dependencies with `Lean.collectAxioms`. Both Lean and Python reject any axiom outside `propext`, `Classical.choice` and `Quot.sound`. This is an exhaustive axiom check for the selected theorems. It is not a separate axiom audit of every helper or a fresh kernel replay of Mathlib. Trusted inputs include the checkout, the translations, the meaning of the definitions, dependency binaries and the installed `lean`, `lake`, `leanchecker`, `python3`, `git` and `bash`. The kernel replay uses the same Lean distribution. Readers still need to compare the paper's words and definitions with the formulas.

## Failure controls

The runner changes only disposable copies. Five edits weaken strict half, remove N ≥ 3, reverse clock adequacy, put the full-measure set before the list, or substitute surrogate acceptance for a discrepancy bound. The sixth introduces a theorem depending on a fresh axiom. The next three try promoting a paper assertion, dropping a headline or swapping declaration targets. The last invokes the public command with a stale revision. Each must exit nonzero **and** produce the expected diagnostic. Unexpected acceptance or an unrelated error fails the run. Temporary sources and the scratch build are removed automatically on ordinary completion or error.

## Hail rehearsal on 2026-12-30

The rehearsal used a clean scratch commit made from base `fdf96b25120f5ee7a9ee3fafb9087118293a693b`, with the five Phase 99 modules added to the scratch Lake configuration. The public runner, consumer and manifest were byte-identical to the files here. The report below identifies a disposable test revision. Use the integration receipt for the eventual public pin. A new operator should repeat the run at that pin and compare the displayed assumptions with the intended statements.

```bash
bash scripts/owner_replay.sh --expected-rev "$TEST_REV" --run-negative-fixtures --out-dir "$OUT"
```

The command exited 0. The first six lines of the human report were

```text
Selected formal claims only — PASS
Commit 22c51346596f27b1cae66be346787521b46bb91c  tree 1461e932823f96cb3efd5c30243dca97b5995fcc
Trusted binaries and inputs — lean, lake, leanchecker, python3, git, bash, toolchain and dependency binaries
private copy of cached packages
Seconds {"checkout": 0.974, "dependencies": 6.962, "project_build": 655.513, "consumer": 3.647, "kernel": 437.172, "fixtures": 22.492, "total": 1131.162}
Project modules replayed individually — 122
```

All 37 comparisons passed. Every target used exactly the three allowed axioms. Inequality, hypothesis, clock, quantifiers, surrogate, axiom, promotion, omission, swap and stale pin each exited 1 with the intended diagnostic. The JSON SHA-256 was `2d406d9ef03335168dd7bb5c005e16a641e8f01b0ff64807a880a76bb914cc0b`.

Allow about 19 minutes on this machine for a cold project with cached dependencies, including the fixtures. A separate unchanged `lake build --wfail` of the same ten roots with warm project objects took 7.259 seconds. That measures a cache hit only. The public command always rebuilds the project. A cold network download of Mathlib was not timed.
