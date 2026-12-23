# Phase 83 G3a · Independent Lean recheck 1

**PASS** — Both findings from [G3a-lean-review.md](G3a-lean-review.md) are cleanly resolved in [Phase83ShellAssembly.lean](../../NormalityChecker/Phase83ShellAssembly.lean), with no regressions in the remaining 25 declarations.

Reviewed [Phase83ShellAssembly.lean](../../NormalityChecker/Phase83ShellAssembly.lean) at `82b2212be617e2dbf893808b8f85fd91a0a5a201`, tree `b24357d54c3b6bcf94cbab3ab2dc2e01f35f76de` (diff against `d21a67b30c41471789cab9c5cee438e984c77f27`). Independent sub-agent recheck. Cross-model review is not independent human peer review.

## Resolution of prior findings

1. **Finding 1 (`shell_total_eventually_small`, lines 842–865) — Resolved.**
   All six previously universal hypotheses (`hw`, `hKw`, `hDK`, `hab`, `hM`, `hM1`) are now quantified `∀ᶠ r : ℕ in atTop`, matching `hKr`. The proof intersects all eight `atTop` filters (`ht`, `hK.eventually_ge_atTop 1`, `hw`, `hKw`, `hDK`, `hab`, `hM`, `hM1`) via `filter_upwards` and invokes `shell_total_le` on the common tail. This removes the `r = 0` / `r = 1` contradiction with `Schedule.K_pos` (`∀ r, 0 < K r`) and makes the theorem genuinely instantiable for arbitrary nonzero `D : ℤ` whenever `4 * K r` stays strictly below `r` with growing slack (e.g., `K r = max 1 (r / 5)`, `w r = K r`), as well as for `|D| = 1` at `4 * K r = r`.
2. **Finding 2 (`ae_tendsto_prefix_avg_of_azuma`, lines 743–789) — Resolved.**
   Both `hW` and `hmean` are now restricted to the actual shell indices `n < shellCut (α i) (r + 1) - shellCut (α i) r`:
   - `hW : ∀ i r n ω, n < shellCut (α i) (r + 1) - shellCut (α i) r → Z i r (j0 i r) n ω = W i (shellCut (α i) r + n) ω`
   - `hmean : ∀ᵐ ω ∂μ, ∀ i, ∀ ε : ℝ, 0 < ε → ∀ᶠ r : ℕ in atTop, ∑ n ∈ range (shellCut (α i) (r + 1) - shellCut (α i) r), ‖(μ[Z i r (j0 i r) n | 𝒢 (l i r n)]) ω‖ ≤ ε * (3 : ℝ) ^ r`
   In the proof, `ht' : t ≤ 4 * 3 ^ r + 1` is used only for the Azuma bound `hr1 (j0 i r) t ht'`, while `hsplit` applies `hW` strictly on `n < t ≤ shellCut (α i) (r + 1) - shellCut (α i) r` and `hmean_t` uses `range_mono ht` against the actual shell length. Zero-padding `Z` past the shell endpoint is now fully compatible with `hW` and `hmean`, with no requirement past `shellCut (α i) (r + 1) - shellCut (α i) r`.
3. **Scope and hygiene notes (unchanged).**
   - Diff against `d21a67b30c41471789cab9c5cee438e984c77f27` touches only `ae_tendsto_prefix_avg_of_azuma` (lines 735–789) and `shell_total_eventually_small` (lines 837–865).
   - Zero occurrences of `sorry`, `admit`, `axiom`, or `native_decide` in the source.
   - Paper obligations noted in the file header (infinite product law, filtration, net/restriction index, `‖E[Z_n | 𝒢_{l n}]‖ ≤ |M_n(-1)|`, retained blocks, upper trim, net-to-all extension, finite frequency maximum) remain external to this module; unit registration in `docs/data/lean-units.toml` remains a separate Wave/phase-close step.

## Hail receipt

Verified `git rev-parse HEAD` = `82b2212be617e2dbf893808b8f85fd91a0a5a201` before editing. Streamed raw bytes of `git show HEAD:NormalityChecker/Phase83ShellAssembly.lean` (47,214 bytes) over `ssh -o BatchMode=yes hail` into a private `mktemp -d /tmp/p83_g3a_rec.XXXXXX` directory (`/tmp/p83_g3a_rec.TiIxMg`, cleaned via `trap 'rm -rf "$TMPDIR"' EXIT`). Local and remote SHA-256 both matched `7eba13b1b659e76863201c9547a7d596b3ca45159519da6a5d3ddfd8c37d80f1`. From `~/phase83-hail` with `PATH="$HOME/.elan/bin:$PATH"` (without modifying `~/phase83-hail` or touching `~/wave3b-timing`), both commands exited `0` with zero warnings:

```sh
lake env lean -DwarningAsError=true /tmp/p83_g3a_rec.TiIxMg/Phase83ShellAssembly.lean
lake env lean -DwarningAsError=true /tmp/p83_g3a_rec.TiIxMg/Audit.lean
```

`Audit.lean` copied the streamed source and appended `#print axioms` for all **27/27** public declarations in `NormalityChecker.Phase83ShellAssembly`; every declaration reported `[propext, Classical.choice, Quot.sound]`.
