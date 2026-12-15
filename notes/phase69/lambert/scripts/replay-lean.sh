#!/usr/bin/env bash
# Replay the local Lean bridge against Ringer's pinned release.
#
# Usage: bash scripts/replay-lean.sh RELEASE_LEAN_DIR OUT_DIR [--build]
#   RELEASE_LEAN_DIR  the lean/ directory of a clone of the release at the
#                     commit in LOCK.toml, with its .lake dependencies present
#   OUT_DIR           new empty directory for oleans and logs (outside this tree)
#   --build           run `lake build` on the targets; default requires them up to date
#
# Exits nonzero on any pin mismatch, compile error, sorry, unexpected axiom,
# kernel-checker failure, or if a deliberate negative is accepted.
set -euo pipefail
here=$(cd "$(dirname "$0")/.." && pwd)
base=$(cd "$1" && pwd)
mkdir -p "$2"; out=$(cd "$2" && pwd)
test -z "$(ls -A "$out")" || { echo "OUT_DIR must be empty"; exit 2; }
mode=${3:-}
export PATH="$HOME/.elan/bin:$PATH"
lock() { python3 -I -B -c 'import sys,tomllib;d=tomllib.load(open(sys.argv[1],"rb"))
for k in sys.argv[2].split("."): d=d[k]
print(" ".join(d) if isinstance(d,list) else d)' "$here/LOCK.toml" "$1"; }

echo "== pins"
test "$(git -C "$base" rev-parse HEAD)" = "$(lock external.commit)"
test -z "$(git -C "$base" status --porcelain --untracked-files=no)"
test "$(cat "$base/lean-toolchain")" = "$(lock external.toolchain)"
export ELAN_TOOLCHAIN=$(lock external.toolchain)
lean --version | grep -F "commit $(lock external.compiler_commit)"
for pkg in mathlib plausible LeanSearchClient importGraph proofwidgets aesop Qq batteries Cli; do
  want=$(lock "packages.$pkg")
  got=$(git -C "$base/.lake/packages/$pkg" rev-parse HEAD)
  man=$(python3 -I -B -c 'import json,sys;print({p["name"]:p["rev"] for p in json.load(open(sys.argv[1]))["packages"]}[sys.argv[2]])' "$base/lake-manifest.json" "$pkg")
  test "$want" = "$got" && test "$want" = "$man"
  echo "$pkg $got"
done
(cd "$here" && sha256sum lean/*.lean negatives/*.lean scripts/ExactReplay.lean)

echo "== external targets"
read -r -a targets <<< "$(lock external.build_targets)"
if [[ $mode == --build ]]; then (cd "$base" && LEAN_NUM_THREADS=${LEAN_NUM_THREADS:-8} lake build "${targets[@]}"); fi
(cd "$base" && lake --log-level=error build --no-build "${targets[@]}")
echo "PASS targets up to date"

export LEAN_PATH="$out:$(cd "$base" && lake env printenv LEAN_PATH)"
allowed=$(lock local.allowed_axioms)
gate() {  # gate UNIT: compile UNIT.lean in $out and apply every trust check
  local unit=$1 src=$2
  cp "$src" "$out/$unit.lean"
  (cd "$out"
   lean --deps "$unit.lean" > "$unit.deps"
   while read -r p; do
     test -f "$p"
     if [[ $p == */LambertDigits/* ]]; then
       test "$(realpath "$p")" = "$(realpath "$base/.lake/build/lib/lean/LambertDigits/${p#*/LambertDigits/}")"
     fi
   done < "$unit.deps"
   set +e; lean -j1 -o "$unit.olean" "$unit.lean" > "$unit.log" 2>&1; rc=$?; set -e
   cat "$unit.log"
   [[ $rc == 0 ]] || { echo "GATE compile failed $unit rc=$rc"; return 1; }
   if grep -qE "sorryAx|declaration uses .sorry.|error:" "$unit.log"; then echo "GATE sorry/error $unit"; return 1; fi
   { grep -o "depends on axioms: \[[^]]*\]" "$unit.log" || true; } | sed 's/.*\[//; s/\]//; s/, /\n/g' | sort -u > "$unit.axioms"
   while read -r ax; do
     [[ -z $ax ]] && continue
     [[ " $allowed " == *" $ax "* ]] || { echo "GATE axiom $ax in $unit"; return 1; }
   done < "$unit.axioms"
   leanchecker --verbose "$unit" > "$unit.checker" 2>&1 || { cat "$unit.checker"; echo "GATE leanchecker $unit"; return 1; }
   echo "PASS $unit ($(grep -c 'depends on axioms' "$unit.log") axiom reports)")
}

echo "== local modules"
read -r -a modules <<< "$(lock local.modules)"
for m in "${modules[@]}"; do gate "$m" "$here/lean/$m.lean"; done
gate Positive "$here/negatives/Positive.lean"

echo "== exact replay of five release modules from imports"
(cd "$base" && lake env lean -j1 "$here/scripts/ExactReplay.lean") | tee "$out/ExactReplay.log"
test "$(grep -c '^PASS LambertDigits\.' "$out/ExactReplay.log")" = 5

echo "== deliberate negatives (each must be rejected)"
for n in WrongSign OffByOne AxiomCanary SorryCanary; do
  if gate "$n" "$here/negatives/$n.lean" > "$out/negative-$n.txt" 2>&1; then
    cat "$out/negative-$n.txt"; echo "FAIL negative $n was accepted"; exit 1
  fi
  echo "REJECTED as required: $n: $(grep -m1 '^GATE' "$out/negative-$n.txt")"
done
echo "PASS Lean bridge replay"
