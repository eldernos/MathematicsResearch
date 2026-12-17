#!/bin/sh
# Replay the four exact certificates in both interpreter modes and compare each
# output byte for byte with the reference output in expected/.
#
#   sh replay.sh /absolute/path/to/new/output/directory
#
# Needs only a POSIX shell, sha256sum, cmp and Python 3 with the standard library.
set -eu
case "${1:-}" in
  /*) ;;
  *) echo "usage: sh replay.sh /absolute/new/output/directory" >&2; exit 2 ;;
esac
out=$1
here=$(cd "$(dirname "$0")" && pwd)
cd "$here"
sha256sum -c SHA256SUMS --quiet
mkdir "$out"
python3 -I -B -S -c 'import sys; print("python", sys.version.split()[0])'
for mode in plain optimized; do
  flag=""
  if [ "$mode" = optimized ]; then flag="-O"; fi
  for program in verify Constants AllDigits Tighter; do
    # $flag is deliberately unquoted so that it vanishes when empty.
    python3 -I -B -S $flag "Primes/$program.py" > "$out/$program.$mode.out"
    cmp "$out/$program.$mode.out" "expected/$program.out"
    echo "ok $mode $program"
  done
done
echo "PASS: all outputs equal the reference outputs in both modes"
