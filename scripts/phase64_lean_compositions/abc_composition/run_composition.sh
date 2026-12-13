#!/usr/bin/env bash
# Replay the Phase 64 rational-abc composition in Lean 4.34.1.
#
# Usage: bash run_composition.sh WORK_DIR OAI_CHECKOUT BUILT_MATHLIB_PACKAGES [NORMALITY_REPO]
#
#   WORK_DIR                fresh directory outside every checkout
#   OAI_CHECKOUT            openai/math checkout at 0a7d702ba75db81ba09de7600adeefcd637588c1
#                           (only lean/ is read)
#   BUILT_MATHLIB_PACKAGES  a .lake/packages directory holding a built Mathlib
#                           d13f23b723b8a846827a245b89c10fc7d3f11612 stack for Lean 4.34.1
#                           (for example a built Krisman checkout at 7c531763...)
#   NORMALITY_REPO          MathematicsResearch checkout (default: the one holding this script)
#
# Only the 507 modules in the import closure of OAI.NumberTheory.ABC.Main are compiled.
# All checkouts are read in place and never written.
set -euo pipefail

if (( $# < 3 || $# > 4 )); then
  sed -n '2,16p' "$0" >&2
  exit 2
fi

driver_dir=$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd -P)
work_dir=$(realpath -m -- "$1")
oai=$(cd -- "$2" && pwd -P)
packages=$(cd -- "$3" && pwd -P)
normality=$(cd -- "${4:-$driver_dir/../../..}" && pwd -P)

oai_pin=0a7d702ba75db81ba09de7600adeefcd637588c1
mathlib_pin=d13f23b723b8a846827a245b89c10fc7d3f11612
toolchain=leanprover/lean4:v4.34.1
export PATH="$HOME/.elan/bin:$PATH"
export GIT_OPTIONAL_LOCKS=0
unset LEAN_PATH LEAN_SRC_PATH

[[ $(git -C "$oai" rev-parse HEAD) == "$oai_pin" ]] || { echo "OpenAI checkout is not at $oai_pin" >&2; exit 1; }
git -C "$oai" diff --quiet HEAD -- lean/OAI lean/lean-toolchain || { echo "OpenAI checkout has tracked changes" >&2; exit 1; }
[[ $(<"$oai/lean/lean-toolchain") == "$toolchain" ]] || { echo "Unexpected OpenAI toolchain" >&2; exit 1; }
[[ $(git -C "$packages/mathlib" rev-parse HEAD) == "$mathlib_pin" ]] || { echo "Mathlib is not at $mathlib_pin" >&2; exit 1; }

lean_bin=$(elan which --toolchain "$toolchain" lean 2>/dev/null || echo "$HOME/.elan/toolchains/leanprover--lean4---v4.34.1/bin/lean")
leanchecker_bin=$(dirname -- "$lean_bin")/leanchecker
# leanchecker invokes `lean`; resolve it to the pinned toolchain, not an elan default.
export PATH="$(dirname -- "$lean_bin"):$PATH"

mkdir -p -- "$work_dir"
run=$(mktemp -d -- "$work_dir/replay.XXXXXX")
out="$run/build"
mkdir -p "$out/NormalityChecker"

lean_path=$out
for p in mathlib plausible LeanSearchClient importGraph proofwidgets aesop Qq batteries Cli; do
  lean_path="$lean_path:$packages/$p/.lake/build/lib/lean"
done
export LEAN_PATH=$lean_path

{
  printf 'OpenAI: %s\nMathlib: %s\nNormalityChecker: %s\nLEAN_PATH=%s\n' \
    "$oai_pin" "$mathlib_pin" "$(git -C "$normality" rev-parse HEAD 2>/dev/null || echo 'not a git checkout')" "$LEAN_PATH"
  "$lean_bin" --version

  # 1. Compile the import closure of OAI.NumberTheory.ABC.Main from source.
  python3 "$driver_dir/closure_makefile.py" "$oai/lean" OAI.NumberTheory.ABC.Main "$out"
  /usr/bin/time -f 'closure elapsed=%es exit=%x' make -s -j"$(nproc)" -C "$out" LEAN="$lean_bin"

  # 2. Compile the unmodified Phase 59 module (no port diff).
  cp -- "$normality/NormalityChecker/Phase59AbcRadicals.lean" "$out/NormalityChecker/"
  sha256sum "$normality/NormalityChecker/Phase59AbcRadicals.lean" "$out/NormalityChecker/Phase59AbcRadicals.lean"
  (cd "$out" && /usr/bin/time -f 'phase59 elapsed=%es exit=%x' "$lean_bin" -DwarningAsError=true -R . \
    -o NormalityChecker/Phase59AbcRadicals.olean -i NormalityChecker/Phase59AbcRadicals.ilean \
    NormalityChecker/Phase59AbcRadicals.lean)

  # 3. Compile the composition driver and audit its axioms.
  cp -- "$driver_dir/Phase64AbcComposition.lean" "$out/"
  sha256sum "$out/Phase64AbcComposition.lean"
  (cd "$out" && /usr/bin/time -f 'composition elapsed=%es exit=%x' "$lean_bin" -DwarningAsError=true -R . \
    -o Phase64AbcComposition.olean -i Phase64AbcComposition.ilean Phase64AbcComposition.lean) | tee "$run/lean.log"
  python3 "$driver_dir/check_axioms.py" "$run/lean.log"

  # 4. Replay every compiled declaration in the kernel.
  for target in OAI.NumberTheory.ABC.Main NormalityChecker.Phase59AbcRadicals Phase64AbcComposition; do
    /usr/bin/time -f "leanchecker $target elapsed=%es exit=%x" "$leanchecker_bin" -v "$target"
  done | tee "$run/leanchecker.log"
  sha256sum "$out/Phase64AbcComposition.olean" "$run/lean.log" "$run/leanchecker.log"
} 2>&1 | tee "$run/replay.log"
