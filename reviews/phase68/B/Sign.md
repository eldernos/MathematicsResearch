# B · S1 — Exact coding of ternary 1 by the sign of sin(π 3ʲ y)

> The coordinator replayed this source and the aggregate declaration audit on Hail. The [final log](../Verification/lean-final.log) supersedes worker status text. See [the decision ledger](../Claims.md).

> Final status: compiled and independently replayed by leanchecker on Hail. The [final log](../Verification/lean-final.log) controls over all earlier checkpoint wording. See [the decision ledger](../Claims.md).

Lean file: [Sign.lean](Sign.lean) (namespace `Phase68.Sign`).
SHA-256 `adcaf544a0f4d91c11e330a01d80198ef75d351fc737cd98ed526a6111d7645c`.

**Evidence label:** `Kernel-verified` (elaborated on Hail; final `leanchecker` replay is left to the parent).
**Origin:** S1 is a *supplied starting idea* from Brief §5. This file is a formal check of it, not a new Phase 68 discovery. It is a general criterion for every irrational *y*. It says nothing about any particular constant: no recurrence of ternary 1 in *e*, 2*e* or any other benchmark follows from it.

## Definitions (as in the Lean file)

For real *y* and *j* ≥ 0:

- *u*ⱼ = sin(π·3ʲ·*y*) and *p*ⱼ = ⌊3ʲ·*y*⌋.
- *S*ₐ,ₘ = Σ *u*ⱼ, *V*ₐ,ₘ = Σ |*u*ⱼ|, *B*ₐ,ₘ = Σ *u*ⱼ², *P*ₐ,ₘ = Σ max(*u*ⱼ, 0) and *Q*ₐ,ₘ = Σ max(−*u*ⱼ, 0). Each sum runs over *a* ≤ *j* < *m*.
- The digit is the project's own reader, `wordAt 3 1 y j` = ⌊3·{3ʲ*y*}⌋ = *d*ⱼ₊₁(*y*). This is the one-based fractional trit.
- Recurrence uses the frozen Phase 56 predicate `TernaryRecurs y 1`, which says ∀*K* ∃*n* ≥ *K*, *d*ₙ₊₁(*y*) = 1. The file imports it rather than redefining it. `wordAt_eq` proves it is the floor-coded trit.

## Kernel-checked statements (all assume `Irrational y` where noted)

| Declaration | Statement |
|---|---|
| `p_succ` | *p*ⱼ₊₁ = 3*p*ⱼ + *d*ⱼ₊₁ exactly (no irrationality needed). |
| `digit_eq_one_iff_parity` | *d*ⱼ₊₁ = 1 ⇔ *p*ⱼ and *p*ⱼ₊₁ have different parity. |
| `u_pos_iff`, `u_neg_iff` | *u*ⱼ > 0 ⇔ *p*ⱼ is even, and *u*ⱼ < 0 ⇔ *p*ⱼ is odd. |
| `flip_iff` | **Flip equivalence:** *u*ⱼ·*u*ⱼ₊₁ < 0 ⇔ *d*ⱼ₊₁(*y*) = 1. |
| `abs_u_ge_of_digit_one` | **Mass at a flip start:** *d*ⱼ₊₁ = 1 ⇒ \|*u*ⱼ\| ≥ √3/2. |
| `V_sub_abs_S_eq` | *V*ₐ,ₘ − \|*S*ₐ,ₘ\| = 2·min(*P*ₐ,ₘ, *Q*ₐ,ₘ) for any real *y*. |
| `bounded_of_not_recurs` | If *d*ⱼ₊₁ ≠ 1 for all *j* ≥ *A*, then *V*₀,N − \|*S*₀,N\| ≤ 2*A* for **every** *N*. |
| `mass_ge_of_flip_starts` | If `TernaryRecurs y 1`, then ∀*K* ∃*N* with *K*√3 ≤ *V*₀,N − \|*S*₀,N\|. |
| `unbounded_iff_recurs` | **Main:** (∀*C* ∃*N*, *C* < *V*₀,N − \|*S*₀,N\|) ⇔ `TernaryRecurs y 1`. |
| `band_flip` | \|*S*ₐ,ₘ\| < *V*ₐ,ₘ ⇒ ∃*j* with *a* ≤ *j*, *j*+1 < *m* and *d*ⱼ₊₁ = 1. The one-based position is between *a*+1 and *m*−1. |
| `recurs_of_late_bands` | Two-signed bands starting arbitrarily late ⇒ `TernaryRecurs y 1`. |
| `two_harmonic_band` | No trit 1 at positions *a*+1 through *m* (*d*ⱼ₊₁ ≠ 1 for *a* ≤ *j* < *m*) ⇒ √2·*B*ₐ,ₘ − \|*S*ₐ,ₘ\| ≤ 1/4. |
| `two_harmonic_bounded_of_not_recurs` | No trit 1 from index *A* on ⇒ √2·*B*₀,N − \|*S*₀,N\| ≤ (√2+1)*A* + 1/4 for every *N*. |
| `recurs_of_two_harmonic_unbounded` | An unbounded √2·*B*₀,N − \|*S*₀,N\| ⇒ `TernaryRecurs y 1`. |

Every `#print axioms` reports exactly `[propext, Classical.choice, Quot.sound]`. The file contains no `sorry`, `admit`, `axiom`, `native_decide` or `opaque`.

## Proof route (paper summary of the Lean proof)

1. **Sign = parity.** Write *x* = ⌊*x*⌋ + {*x*}. Then sin(π*x*) = ±sin(π{*x*}), with sign + exactly when ⌊*x*⌋ is even (`sin_pi_mul_eq`). For irrational *y*, {3ʲ*y*} ∈ (0,1), so sin(π{3ʲ*y*}) > 0.
2. **Carry.** ⌊3ʲ⁺¹*y*⌋ = 3⌊3ʲ*y*⌋ + ⌊3{3ʲ*y*}⌋. Because 3 is odd, the parity changes exactly when the new trit is odd, which means it is 1.
3. **Mass.** *d*ⱼ₊₁ = 1 means {3ʲ*y*} ∈ [1/3, 2/3). On that interval sin(π{·}) ≥ sin(π/3) = √3/2.
4. **Bounded side.** With no late 1, the parity is frozen after *A*, so the tail band has one sign and \|*S*_tail\| = *V*_tail. Then *V* − \|*S*\| ≤ *V*_head + \|*S*_head\| ≤ 2*A*.
5. **Unbounded side.** Recurrence gives flip starts of **each** parity arbitrarily late (`flip_start_of_parity`). Take one flip; if its parity is wrong, take a later flip. If that parity is also wrong, a discrete intermediate-value step (`exists_flip_between`) finds a flip start of the required parity in between. Each positive or negative flip start adds at least √3/2 to *P* or *Q*. Both are monotone, so min(*P*, *Q*) ≥ *K*√3/2 at a common cut, and the result follows from `V_sub_abs_S_eq`. This replaces the brief's "successive flip starts alternate" count argument. It gives the same √3 per pair, but it is stated as "∃*N*" and is not the exact count bound √3⌊*C*₁/2⌋ at every *N*. That count form is **not** formalized here.
6. **Two-harmonic.** sin 3*x* = 3 sin *x* − 4 sin³ *x* gives *v*ⱼ₊₁ = 3*v*ⱼ − 4*v*ⱼ³. Then √2*v*² − *v* = −*v*(√2*v* − 1)²/2 + (*v* − *v*ⱼ₊₁)/4, which is the brief's identity −*v*(*v* − 1/√2)² written with a factor ½ moved out. On a one-sign band, choose *v* = ±*u* > 0 on indices *a* through *m*. The sum then telescopes to at most (*v*ₐ − *v*ₘ)/4 < 1/4.

## Scope and caveats

- The equivalence is deterministic and holds for **each** irrational *y*. It holds for *y* = *e* and *y* = 2*e* as stated, but it only re-encodes the target: proving unbounded *V* − \|*S*\| for *e* is exactly as hard as the original recurrence question. No benchmark status changes.
- Endpoints: `band_flip` places the trit at a one-based position from *a*+1 to *m*−1, matching Brief S1 item 2. `two_harmonic_band` needs no 1 at positions *a*+1 through *m*. Position *m* is included because the telescoping uses *v*ₘ > 0.
- Rational *y* is excluded throughout. If 3ʲ*y* is an integer, then *u*ⱼ = 0 and the sign coding fails. `fract_ne_zero_of_irrational` is the only place where irrationality is used.
- Not done here: rational error-budget versions for approximating sequences (S1 item 2 "rational error budget"), the exact count bound, the cos(2π3ʲ*y*) rewrite of *B*, and the sharpness check at the alternating outer-trit orbit. S2 (balanced-ternary support bounds) is the other worker's scope and is not touched.

## Replay

See [the final kernel log](../Verification/lean-final.log) and [instructions](../Verification.md).
