#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")/.."

if (($# == 0)); then
  # The Lean workflow uses a shallow checkout. The release pin and history
  # checks need the original commit objects and tags.
  if [[ ${GITHUB_ACTIONS:-} == true ]]; then
    shallow=$(git rev-parse --is-shallow-repository)
    if [[ $shallow == true ]] && ! git fetch --unshallow --tags origin; then
      echo "Verification requires complete Git history and release tags." >&2
      exit 1
    fi
    if [[ ${RUNNER_ENVIRONMENT:-} == github-hosted ]] && ! command -v pdfinfo >/dev/null; then
      if ! { sudo -n apt-get update -qq && sudo -n apt-get install -y --no-install-recommends poppler-utils; }; then
        echo "Verification requires pdfinfo from poppler-utils for manuscript pin checks." >&2
        exit 1
      fi
    fi
  fi
  set -- --tier full --no-cache
fi
if [[ -n ${VERIFY_TIMING_OUT:-} ]]; then
  set -- --timing-out "$VERIFY_TIMING_OUT" "$@"
fi
exec python3 -B scripts/verify_tiers.py run "$@"
