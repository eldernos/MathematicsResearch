# Phase 65 · §6.3 Isolated `OAI.NumberTheory.ABC.Polar` Kernel Replay Receipt

**Result:** **PASS (`exit=0`)** — closes the sole remaining Phase 64 per-module `leanchecker` gap (`507/507` closure modules of `OAI.NumberTheory.ABC.Main` now replayed under standalone `leanchecker` on Hail).

> **Evidence label: `External input`.** This check replays OpenAI's unrefereed Lean 4.34.1 module (`openai/math` commit `0a7d702ba75db81ba09de7600adeefcd637588c1`, `formalization.yaml` `review.status: unchecked`). Passing `leanchecker` verifies kernel validity of the formal statement under standard axioms only; it is **not** independent human peer review of the underlying mathematics, does not cover `CurvePeriods`/`MixedTate`/`Vojta`/`GRH`, and changes no permanent benchmark status.

## 1. Exact Pinned Environment

- **Host:** Remote Linux build server `Hail` (Lean `v4.34.1`, isolated NVMe scratch directory `~/p65-abc-polar-check`, cleaned up on exit; `~/phase38-full-gate` untouched).
- **Why Phase 64 OOMed vs. why Phase 65 succeeded:** In Phase 64, the sparse checkout and build directory lived in `/tmp/p64-abc-comp`, which on Hail is RAM-backed `tmpfs` (`29 GiB`), reducing available RAM so `leanchecker` was killed (`SIGKILL`) at ~31.8 GB RSS. Moving the isolated scratch directory onto NVMe (`/dev/nvme0n1p2`, `1.1 TiB` free) and running `OAI.NumberTheory.ABC.Polar` solo with `34 GiB` available RAM allowed `leanchecker` to peak at **`34,053,884 KB` (~32.48 GiB RSS)** and finish cleanly with exit code `0`.
- **Pinned commits (strictly verified, zero unpinned substitutions):**
  - `openai/math`: `0a7d702ba75db81ba09de7600adeefcd637588c1` (sparse checkout of `lean/` only)
  - `lean-toolchain`: `leanprover/lean4:v4.34.1`
  - Prebuilt Mathlib stack (`~/p60-ext-replay/krisman/.lake/packages`): `d13f23b723b8a846827a245b89c10fc7d3f11612` (with exact matching `batteries`, `aesop`, `Qq`, `plausible`, `proofwidgets`, `importGraph`, `LeanSearchClient`, `Cli`)

## 2. Fingerprints, Dependency Coverage, Axiom Audit & Replay Telemetry

| Artifact / Check | Result | Details |
|---|---|---|
| `OAI/NumberTheory/ABC/Polar.lean` | `56` lines, `1,911` bytes | SHA-256 `5d3713227cca861795d4044f4513b6249bc4c6fdbb9c6e8aa4cc621ee30ea7a5` |
| Import closure of `OAI.NumberTheory.ABC.Polar` | `49` local modules, `54` external imports | Compiled from source (`make -s -j6`): `35.14 s` wall (`181.28 s` user, `30.84 s` sys), peak RSS `1,824,204 KB` (`1.74 GiB`), `exit=0` |
| Built `OAI/NumberTheory/ABC/Polar.olean` | Built cleanly | SHA-256 `89a26a497a7b6df059c281a505f29ca9a5bea0d6958fa4d03afafbc8c71d7173` |
| Exhaustive axiom audit (`OAI.NumberTheory.ABC.Polar`) | `CONST_COUNT=1`, `BAD_COUNT=0` | `DISTINCT_AXIOMS=[Quot.sound, Classical.choice, propext]` |
| Standalone `leanchecker -v OAI.NumberTheory.ABC.Polar` | **`exit=0`** | `35.20 s` wall (`67.23 s` user, `124.96 s` sys), peak RSS **`34,053,884 KB`** (`32.48 GiB`); replayed all `12` Polar submodule layers (`LinearFold`, `DualPush`, `Signs`, `Retraction`, `RetractionSlot`, `DualPairing`, `Moments`, `RetractionAPI`, `LinearRecurrence`, `LinearCube`, `DualPull`, `Polar`) |

Combined with Phase 64's `506/507` per-module sweep and top-level replays (`OAI.NumberTheory.ABC.Main`, `NormalityChecker.Phase59AbcRadicals`, `Phase64AbcComposition`), every one of the **`507/507`** closure modules of `OAI.NumberTheory.ABC.Main` at `0a7d702b` has now been replayed under standalone `leanchecker` on Hail.
