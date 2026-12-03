#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")/.."

if (($# == 0)); then
  # The Lean workflow uses a shallow checkout. The release pin and history
  # checks need the original commit objects and tags.
  if [[ ${GITHUB_ACTIONS:-} == true ]]; then
    if [[ $(git rev-parse --is-shallow-repository) == true ]]; then
      git fetch --unshallow --tags origin
    fi
    if [[ ${RUNNER_ENVIRONMENT:-} == github-hosted ]] && ! command -v pdfinfo >/dev/null; then
      sudo -n apt-get update -qq
      sudo -n apt-get install -y --no-install-recommends poppler-utils
    fi
  fi
  set -- --tier full --no-cache --jobs "${VERIFY_JOBS:-4}"
fi
if [[ -n ${VERIFY_TIMING_OUT:-} ]]; then
  set -- --timing-out "$VERIFY_TIMING_OUT" "$@"
fi
exec python3 -B scripts/verify_tiers.py run "$@"
