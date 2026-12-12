#!/usr/bin/env bash
set -euo pipefail

if (( $# < 3 || $# > 4 )); then
  echo "Usage: bash $0 WORK_DIR BUILT_YU BUILT_KRISMAN [BUILT_NORMALITY]" >&2
  exit 2
fi

driver_dir=$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd -P)
work_dir=$(realpath -m -- "$1")
yu=$(cd -- "$2" && pwd -P)
krisman=$(cd -- "$3" && pwd -P)
normality=$(cd -- "${4:-$driver_dir/../..}" && pwd -P)
for checkout in "$yu" "$krisman" "$normality"; do
  if [[ "$work_dir/" == "$checkout/"* ]]; then
    echo "Use a work directory outside the built checkouts" >&2
    exit 1
  fi
done
export PATH="$HOME/.elan/bin:$PATH"
export GIT_OPTIONAL_LOCKS=0
unset LEAN_PATH LEAN_SRC_PATH

yu_pin=96ae451c6e9d88c68289832334c981ebd6b1bf74
krisman_pin=7c531763a45e8d40ad13b902afd3579614e035c6
mathlib_pi=fc4f59e577feb1a4956671bc04ac18aaaf8cd842
mathlib_log=d13f23b723b8a846827a245b89c10fc7d3f11612
pi_toolchain=leanprover/lean4:v4.36.0
log_toolchain=leanprover/lean4:v4.34.1

require_checkout() {
  local checkout=$1 toolchain=$2 pin=${3:-}
  if [[ $(<"$checkout/lean-toolchain") != "$toolchain" ]] ||
     [[ -n $pin && $(git -C "$checkout" rev-parse HEAD) != "$pin" ]] ||
     ! git -C "$checkout" diff --quiet HEAD --; then
    echo "Unexpected toolchain, revision, or tracked changes in $checkout" >&2
    exit 1
  fi
}

require_checkout "$yu" "$pi_toolchain" "$yu_pin"
require_checkout "$krisman" "$log_toolchain" "$krisman_pin"
require_checkout "$normality" "$pi_toolchain"

pi_source="$driver_dir/pi_composition/Phase61PiComposition.lean"
log_source="$driver_dir/log_composition/Phase61LogComposition.lean"
pi_path=$(python3 "$driver_dir/check_replay.py" paths "$yu" "$mathlib_pi" "$normality")
log_path=$(python3 "$driver_dir/check_replay.py" paths "$krisman" "$mathlib_log")
python3 "$driver_dir/check_replay.py" definitions "$normality" "$log_source"

timed() {
  printf '$'
  printf ' %q' "$@"
  printf '\n'
  /usr/bin/time -f 'elapsed=%es user=%Us system=%Ss exit=%x' "$@"
}

replay() (
  local label=$1 toolchain=$2 paths=$3 source=$4
  shift 4
  local module directory target
  module=$(basename -- "$source" .lean)
  mkdir -p -- "$work_dir/$label"
  directory=$(mktemp -d -- "$work_dir/$label/replay.XXXXXX")
  cp -- "$source" "$directory/$module.lean"
  cd -- "$directory"
  printf 'name = "phase61Replay"\n' > lakefile.toml
  printf '%s\n' "$toolchain" > lean-toolchain
  export LEAN_PATH="$directory:$paths"

  {
    printf 'Directory: %s\nLEAN_PATH=%s\n' "$directory" "$LEAN_PATH"
    lake "+$toolchain" env lean --version
    sha256sum "$module.lean"
    timed lake "+$toolchain" env lean -DwarningAsError=true -o "$module.olean" "$module.lean" |
      tee lean.log
    python3 "$driver_dir/check_replay.py" axioms "$module.lean" lean.log
    # LeanChecker runs targets concurrently in a single invocation.
    for target in "$@" "$module"; do
      timed lake "+$toolchain" env leanchecker -v "$target"
    done | tee leanchecker.log
    sha256sum "$module.olean" lean.log leanchecker.log
  } 2>&1 | tee replay.log
)

printf 'Yu: %s\nKrisman: %s\nNormalityChecker: %s\n' \
  "$yu_pin" "$krisman_pin" "$(git -C "$normality" rev-parse HEAD)"
printf 'Mathlib (π): %s\nMathlib (log): %s\n' "$mathlib_pi" "$mathlib_log"
replay pi "$pi_toolchain" "$pi_path" "$pi_source" Main NormalityChecker.Phase60AllRadixDiscrepancy
replay krisman "$log_toolchain" "$log_path" "$log_source" MuBLog.Statements MuBLog.Final
