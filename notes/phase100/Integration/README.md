# Phase 100 · Integration Baseline & Immutable Inventory Harness

- **Dispatch commit:** `1b3ce0676e97a6639fcb9f7eadc6a3e9ca47cb26` (tree `4cd3c26c934b4926ae5ba7e3e959479f46d925b0`)
- **Parent Phase 99 receipt:** `65a3bf843b7c07d71e77f7608e8ef91a53c0d4b8` (tree `79bd24a6d86858a838d3fc0d256e399199309350`)
- **Opening baseline:** `1,026` registered statements (`183` `lean`, `121` `lean+paper`, `699` `paper`, `23` `computation`), `384` barriers, `486` Lean modules in `7` acyclic units, `7,586` indexed public declarations, `50` BC / `27` BF / `15` EOP / `28` OB permanent benchmarks, `97` remaining pre-Phase-93 `lean+paper` rows (`24` retained from Phase 99's `128`-row audit).

## Usage

```sh
python3 -I -B notes/phase100/Integration/inventory.py --candidate HEAD
python3 -I -B notes/phase100/Integration/reviewer_map.py HEAD /tmp/p100-map-inc --base 65a3bf843b7c07d71e77f7608e8ef91a53c0d4b8
python3 -I -B notes/phase100/Integration/reviewer_map.py HEAD /tmp/p100-map-cum --base c4cac31130434e490ffc1970884824e136cd8652
```

The inventory reconstructs the opening registry from the dispatch object, checks every record against its stored fingerprint, checks the text and digest of every blurb, and checks the complete benchmark snapshot and the representation graph. For a descendant, `result_exceptions` and `barrier_exceptions` report the exact fields and old and new digests. The [decision ledger](../Coverage/ChangeLedger.md) explains the statement, label, source and barrier changes. The [integrated audit](../Coverage/README.md) tests the historical records separately from the three new results. Mathematical benchmark statuses stay fixed.

The incremental base is the Phase 99 receipt. The cumulative base is the recorded main commit. Export both maps separately at the proof lock and at its receipt. The receipt adds a verification document and no theorem. Page numbers in the phase index sort numerically across 98, 99 and 100. To reproduce a proof run, use the proof lock named by the receipt.
