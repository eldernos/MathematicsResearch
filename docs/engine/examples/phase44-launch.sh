#!/bin/sh
set -eu

if [ "$#" -lt 2 ]; then
    printf '%s\n' 'Usage: sh phase44-launch.sh DATABASE CONFIG [run options...]' >&2
    exit 2
fi

database=$1
config=$2
shift 2
source_root=$(CDPATH='' cd -- "$(dirname -- "$0")/../../.." && pwd)
engine=$source_root/scripts/arithmetic_research_engine.py
disk_mib=256
next_is_disk_mib=0
for option do
    if [ "$next_is_disk_mib" -eq 1 ]; then
        disk_mib=$option
        next_is_disk_mib=0
    else
        case "$option" in
            --disk-mib) next_is_disk_mib=1 ;;
            --disk-mib=*) disk_mib=${option#*=} ;;
            --job|--job=*)
                printf '%s\n' 'The launch helper selects jobs from the submission receipt' >&2
                exit 2
                ;;
        esac
    fi
done
if [ "$next_is_disk_mib" -eq 1 ]; then
    printf '%s\n' '--disk-mib requires a value' >&2
    exit 2
fi
submission=$(python3 -B "$engine" submit "$database" "$config" --disk-mib "$disk_mib")
printf '%s\n' "$submission"
jobs=$(printf '%s\n' "$submission" | python3 -B -c '
import json
import sys

receipt = json.load(sys.stdin)
rows = receipt.get("jobs", [receipt])
print(*(row["job"] for row in sorted(rows, key=lambda row: -row["priority"])))
')

for job in $jobs; do
    if [ "$jobs" = "$job" ]; then
        exec python3 -B "$engine" run "$database" "$@" --job "$job"
    fi
    jobs=${jobs#* }
    python3 -B "$engine" run "$database" "$@" --job "$job" &
    child=$!
    trap 'kill -TERM "$child" 2>/dev/null || true; wait "$child"; exit $?' TERM INT
    wait "$child"
    trap - TERM INT
done
