# Phase 98 Integration & Comparison Workflow

Reproducible baseline snapshots (`baseline-blurbs.tsv` for all `1,015` pre-Phase-98 blurb fingerprints, `baseline-benchmarks.json` for all four permanent benchmark rosters) and deterministic comparison utilities (`inventory.py`, `reviewer_map.py`) comparing the final Phase 98 proof lock against both live `origin/main` (`c4cac31130434e490ffc1970884824e136cd8652`) and the Phase 97 receipt (`35f0a26e83e52f8ecee339281fd2070e106a7316`).

All scripts run cleanly under both `python3 -I -B` and `python3 -I -B -O`.
