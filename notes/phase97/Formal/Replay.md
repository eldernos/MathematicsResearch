# Phase 97 Package I · Hail replay

**Kernel-verified** on Linux x86-64 with Lean 4.36.0, commit `611c117bfaf7b7ae1cfcf246ce6fba31e8f509e9`, and Mathlib `fc4f59e577feb1a4956671bc04ac18aaaf8cd842`. Repository base `e6a3fe1a828b197e4335cd75298e80ff6d5e1794`. These are module checks on the two source files below. Phase-wide integration and the repository index update belong to J2.

## Results

| Module | Source public | Indexed theorems | Visible public | Private source | Generated | Total audited | Individual replay |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | --- |
| [Phase97Complexity](../../../NormalityChecker/Phase97Complexity.lean) | 33 | 18 | 40 | 10 | 62 | 105 | exit 0 |
| [Phase97DepthBounds](../../../NormalityChecker/Phase97DepthBounds.lean) | 43 | 28 | 63 | 0 | 36 | 79 | exit 0 |
| Total | 76 | 46 | 103 | 10 | 98 | 184 | both passed |

Source public counts top-level public statements, definitions, structures and inductives once each. Indexed counts apply the declaration-range and keyword test of the repository indexer to the two modules, without writing the manifest. Visible counts follow Phase 96's name filter, so include some generated names. Generated equals total minus explicit public and private declarations. These columns overlap.

The targeted Lake build completed successfully (7,579 jobs including dependencies). Both direct elaborations had **zero warnings** with warnings promoted to errors. Each individual `leanchecker -v` reported `replaying` for its module and returned 0. The exhaustive audit found exactly the union `[propext, Classical.choice, Quot.sound]` in each module, with zero additional axioms. Source scans found 0 occurrences each of `sorry`, `axiom`, `native_decide` and `ofReduceBool`. The whitelist also excludes `sorryAx` and `Lean.ofReduceBool` transitively.

| Source | SHA-256, identical on Hail and in the worktree |
| --- | --- |
| Phase97Complexity.lean | `cbc4e43405563272b7dfde57d2d87a5ecbe435e349542009579292886c78b598` |
| Phase97DepthBounds.lean | `f400a8815af01e7ff1abb51f17422ab5a2d43f091dad977b578aadc3ebe816a5` |

## Disposable build

The commands below use the repository root as working directory inside an isolated Hail stage. The host-specific paths are represented by environment variables. The stage held a copy of the matching cache made with `cp -a --reflink=auto`, an archive of the pinned source tree and the two new Lean files transferred over SSH. The cache itself was left untouched. The toolchain file was normalized from CRLF before comparison. The unit root list and entry imports below are staging-only changes.

```sh
set -e
export PATH="$NODE_BIN:$HOME/.elan/bin:$TEX_BIN:$PATH"
sed -i 's/\r$//' lean-toolchain
cmp lean-toolchain "$CACHE/lean-toolchain"
lean --version
sed -i '/NormalityChecker.Phase96DescriptionCost/a\  "NormalityChecker.Phase97Complexity",\n  "NormalityChecker.Phase97DepthBounds",' lakefile.toml
lake build --wfail NormalityChecker.Phase96DescriptionCost
sed -i '/^import NormalityChecker.Phase96SlotScheduler/aimport NormalityChecker.Phase97Complexity\nimport NormalityChecker.Phase97DepthBounds' NormalityLogSeries.lean
```

Create the two temporary scripts below in that stage, then run the final verification sequence.

```sh
set -e
lean --version
lake build --wfail NormalityChecker.Phase97Complexity NormalityChecker.Phase97DepthBounds
for name in Phase97Complexity Phase97DepthBounds; do
  f="NormalityChecker/$name.lean"
  lake env lean -DwarningAsError=true "$f"
  lake env leanchecker -v "NormalityChecker.$name"
  echo "$name replay exit $?"
  grep -Ec '^(noncomputable )?(def|theorem|lemma|inductive|structure) ' "$f"
  if grep -En '\b(sorry|axiom|native_decide|ofReduceBool)\b' "$f"; then exit 1; fi
  sha256sum "$f"
done
lake env lean -DwarningAsError=true PackageAudit.lean
lake env lean -DwarningAsError=true Examples.lean
```

## Exhaustive audit

The temporary `PackageAudit.lean` visits every constant name recorded in each module, including private and generated declarations. Only the counting filters run after the axiom check.

```lean
import NormalityChecker.Phase97Complexity
import NormalityChecker.Phase97DepthBounds
import Lean.Util.CollectAxioms

open Lean in
run_cmd do
  let env ← getEnv
  let allowed := [``propext, ``Classical.choice, ``Quot.sound]
  for m in [`NormalityChecker.Phase97Complexity, `NormalityChecker.Phase97DepthBounds] do
    let some i := env.getModuleIdx? m | throwError "Missing module {m}"
    let names := env.header.moduleData[i.toNat]!.constNames
    if names.isEmpty then throwError "Empty module {m}"
    let path := m.toString.replace "." "/" ++ ".lean"
    let lines := ((← IO.FS.readFile path).splitOn "\n").toArray
    let mut visible : Nat := 0
    let mut indexed : Nat := 0
    let mut used : List Name := []
    for n in names do
      let some info := env.find? n | throwError "Missing {n}"
      let axs ← collectAxioms n
      for a in axs do
        unless allowed.contains a do throwError "Unexpected dependency {n}: {a}"
        unless used.contains a do used := a :: used
      if !n.isInternalDetail && !isPrivateName n then visible := visible + 1
      let .thmInfo _ := info | continue
      if isPrivateName n || n.isInternal then continue
      let some loc ← findDeclarationRanges? n | continue
      let line := loc.selectionRange.pos.line
      let before := (lines[line-1]!.take loc.selectionRange.pos.column).toString
      let cmd := ((if line > 1 then lines[line-2]! ++ "\n" else "") ++ before).trimAsciiEnd
      if cmd.endsWith "theorem" || cmd.endsWith "lemma" then indexed := indexed + 1
    logInfo m!"{m} total={names.size} visible={visible} indexed={indexed} dependencies={used}"
```

The final output was

```text
NormalityChecker.Phase97Complexity total=105 visible=40 indexed=18 dependencies=[Classical.choice, Quot.sound, propext]
NormalityChecker.Phase97DepthBounds total=79 visible=63 indexed=28 dependencies=[Quot.sound, Classical.choice, propext]
```

## Executable examples

The temporary `Examples.lean` supplied additional finite checks.

```lean
import NormalityChecker.Phase97Complexity
import NormalityChecker.Phase97DepthBounds
open NormalityChecker.Phase97Complexity NormalityChecker.Phase97Depth

#eval prefixSearchFromOracle 0 (prefixCompletionDecider 0 (fun _ => true))
#eval prefixSearchFromOracle 3 (prefixCompletionDecider 3 (fun b => decide (b = 3 ∨ b = 8)))
#eval prefixSearchFromOracle 3 (prefixCompletionDecider 3 (fun b => decide (b = 8)))
#eval prefixSearchFromOracle 3 (prefixCompletionDecider 3 (fun b => decide (b = 9)))
#eval (List.range 4).map (fun u => paddedRequests [(16, 10)] (u + 1))
#eval (meshHits 4 5 3 3 {0,1,2,3}).card
```

The exact returned values were

```text
(none, [[]])
(some 3, [[], [false], [false, false], [false, false, false], [false, false, true, false]])
(some 8, [[], [false], [true, false], [true, false, false], [true, false, false, false]])
(none, [[]])
[(16, 9), (20, 1), (24, 1), (28, 1)]
4
```

## Cleanup

The isolated Hail stage was deleted after replay. Both absence checks passed and printed `staging directory absent`. For reproducibility `EXPECTED_STAGE` below denotes the exact absolute path recorded when the disposable directory was created.

```sh
set -e
stage="$PWD"
test "$stage" = "$EXPECTED_STAGE"
test ! -L "$stage"
test "$(realpath "$stage")" = "$stage"
cd "$HOME"
rm -r -- "$stage"
test ! -e "$stage" && test ! -L "$stage" && echo "staging directory absent"
```

See the [correspondence table and proof boundaries](README.md) for the mathematical scope. Automated replay and cross-model review are not independent human peer review.
