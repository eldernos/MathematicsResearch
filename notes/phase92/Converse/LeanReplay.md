# Finite core and replay

**Kernel-verified.** [Phase92Converse.lean](../../../NormalityChecker/Phase92Converse.lean) was compiled on Hail with fatal warnings and independently replayed by Lean's checker. The base was `6f91ee813486a2f5225b896e62853064495a87d4`, tree `f0c916a3815b859ac6b7c57d05d02abb5f2447fa`. Lean 4.36.0, Linux x86-64, commit `611c117bfaf7b7ae1cfcf246ce6fba31e8f509e9`. Mathlib revision `fc4f59e577feb1a4956671bc04ac18aaaf8cd842`.

* `select_descendant` counts a pairwise disjoint family over a finite product of parent words and possible suffixes. A missing pair implies a whole unit lost for some child. With the flag off it proves the weak bound.
* `normalized_step` divides the chosen inequality by the destination power of two.
* `finite_budget` telescopes any finite run of the recurrence, retaining the final normalized count and allowing zero charges.

The [paper proof](README.md) supplies the stream interpretation, separation, missing suffixes, iteration of choices, compactness, Baire, summability and consequences. Neither these steps nor the [counterexample](Nonmonotone.md) were formalized here. This standalone replay leaves unit registration, generated audits and repository-wide verification to phase integration.

## Hail procedure

Use a fresh directory on Hail. The replay used a private copy of the existing dependency cache and the three configuration files from the base via `git archive`. No shared build output is needed for the new module. Below, `src` denotes a checkout with this package and the base configuration. Supply the audit block below as `A1Audit.lean` in the temporary directory. Use LF files.

~~~sh
set -eu
export PATH="$HOME/.elan/bin:$PATH"
src=$PWD
temp=$(mktemp -d "$HOME/p92a1.XXXXXXXX")
cp -a --reflink=auto "$HOME/p91-coord-build/.lake" "$temp/"
git archive 6f91ee813486a2f5225b896e62853064495a87d4 \
  lake-manifest.json lean-toolchain lakefile.toml | tar -x -C "$temp"
cd "$temp"
mkdir -p NormalityChecker
p=NormalityChecker/Phase92Converse
cp "$src/$p.lean" NormalityChecker/
cp "$src"/notes/phase92/Converse/{verify.py,expected.txt} .
sed -n '/^~~~lean$/,/^~~~$/p' "$src/notes/phase92/Converse/LeanReplay.md" \
  | sed '1d;$d' > A1Audit.lean
lean --version
git -C .lake/packages/mathlib rev-parse HEAD
sha256sum "$p.lean" A1Audit.lean
lake env lean -DwarningAsError=true -o ".lake/build/lib/lean/$p.olean" "$p.lean"
lake env leanchecker -v NormalityChecker.Phase92Converse > replay.log 2>&1
cat replay.log
lake env lean -DwarningAsError=true A1Audit.lean
python3 -I -B verify.py > regular
python3 -I -B -O verify.py > optimized
cmp expected.txt regular
cmp expected.txt optimized
sha256sum replay.log verify.py expected.txt regular optimized
~~~

~~~lean
import NormalityChecker.Phase92Converse
import Lean.Util.CollectAxioms

open Lean in
run_cmd do
  let env ← getEnv
  let m := `NormalityChecker.Phase92Converse
  let some i := env.getModuleIdx? m | throwError "Missing module {m}"
  let names := env.header.moduleData[i.toNat]!.constNames
  if names.isEmpty then throwError "Empty module {m}"
  for n in names do
    unless env.contains n do throwError "Missing declaration {n}"
    let axs ← collectAxioms n
    if axs.any (fun a => ![``propext, ``Classical.choice, ``Quot.sound].contains a) then
      throwError "Unexpected dependency for {n}: {axs}"
  logInfo m!"Checked {names.size} declarations in {m}."

open NormalityChecker.Phase92Converse
#print axioms select_descendant
#print axioms normalized_step
#print axioms finite_budget
~~~

All three Lean commands exited zero. The checker printed `replaying NormalityChecker.Phase92Converse`. The audit checked all five declarations, including generated ones. Each named theorem reported exactly `[propext, Classical.choice, Quot.sound]`. No extra axioms or warnings.

## Finite certificate

[verify.py](verify.py) enumerates small disjoint assignments, tests exact normalized budgets and grid masses, and checks examples involving a discontinuous tag and variable delay. It rejects charging at the wrong endpoint and subtracting a whole unit on a decreasing allowance. No floats, external packages or optimization-sensitive assertions are used. This is a finite diagnostic only.

Both Python modes reproduced [expected.txt](expected.txt) byte for byte on Windows (Python 3.13.13, using `python` and capturing stdout as bytes) and Hail (Python 3.14.4). The following SHA-256 digests use LF.

| Input or output | SHA-256 |
| --- | --- |
| Lean source | `581d6bd115c8c84228f0fc3e5abd5d6033e733bc8895f35c23e31696973f0df0` |
| Audit block | `0210a78beed1237488bbc6830c7eaab35fc53fced04e3897c6c8437fa6fc8104` |
| Checker log | `f0a17cc149c3cf24088aff3fa45830d12aa78c23988625ad86ec39e5475981db` |
| Python source | `9a2b373c304aa556a2ade8ada8a083a5caee8ce0c38f1417c9ac0aed824df39e` |
| Expected and both transcripts | `1691509d0508c158202dbcc8cfe0046b5042af66432131f52996cacb86f48616` |
