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
        esac
    fi
done
if [ "$next_is_disk_mib" -eq 1 ]; then
    printf '%s\n' '--disk-mib requires a value' >&2
    exit 2
fi
python3 -B "$engine" submit "$database" "$config" --disk-mib "$disk_mib"
exec python3 -B "$engine" run "$database" "$@"
