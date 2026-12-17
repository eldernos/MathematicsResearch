#!/bin/sh
set -eu

out_std="$(mktemp)"
out_opt="$(mktemp)"
cleanup() {
    rm -f "$out_std" "$out_opt"
}
trap cleanup EXIT

python3 -I -B verify_q.py > "$out_std"
python3 -I -B -O verify_q.py > "$out_opt"
cmp -s "$out_std" "$out_opt"

cat "$out_std"
printf "output_sha256="
sha256sum "$out_std" | awk '{print $1}'
sha256sum verify_q.py verify_q.sh
