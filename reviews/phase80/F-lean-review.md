# Phase 80 · Wave 3 · Package F Lean type-to-claim review

**REVISE for build integration.** The two definitions and five theorem types pass. The five deductions are proved as written. At reviewed HEAD `60f72c73f495b73110886151dbc9da94310463f3`, the module has no build unit. Standalone compilation succeeds, but the repository check fails.

## Integration finding

`python -B scripts/lean_units.py check` reported “module Phase80LambertObservables belongs to no unit”. The sole public import is [Phase79LambertTransfer](../../NormalityChecker/Phase79LambertTransfer.lean), already in `NormalityGeneral`. Assign [Phase80LambertObservables](../../NormalityChecker/Phase80LambertObservables.lean) to that same unit in [lean-units.toml](../../docs/data/lean-units.toml), include its declarations in the central audit, then regenerate with `lean_units.py sync` and rerun `check` and the Hail build. No new unit dependency is needed. The module correctly uses a noncomputable section and derives its local offset lemma from public primitives because Phase 79's helper is private.

## Claim checks

I compared the source with [Package F §§3.1, 3.6 and 5.2–5.3](../../notes/phase80/Lambert/README.md) and [Wave 2 F2 and F4](F-review.md). All five proposition types match the proposed mathematical statements. The arithmetic and model premises remain explicit. No external Lambert theorem or finite experiment enters these proofs.

- **PASS · `progWordFreq`.** For real x, the numerator counts exactly the T candidate starts d·t+a for 0 ≤ t < T, with one test per t. The denominator is real. T = 0 returns zero by Lean convention. At d = 1 and a = 0 this is ordinary Phase 79 binary word frequency.
- **PASS · `progScore`.** Write g = gcd(k,d), s = k/g and m = d/g. For positive k,d both divisions are exact and positive since g divides both. The denominator explicitly casts the natural quotient s to a real. The standalone definition accepts arbitrary m and has no read-ahead guard. Both theorems supply the intended m and bound. Outside that domain natural subtraction can clip the shift to zero. Document this proviso as Phase 79 does for `score`.
- **PASS · `strided_complete_blocks`.** For U complete groups, t = su+q bijects the starts with u < U and q < s. Since km = ds and a < d, d·t+a = km·u+dq+a with dq+a < km. The last offset d(s−1)+a plus n fits within kmL′ by hypothesis, so every shift is exact, including equality. For k = 6, d = 4, a = 3, n = 2 the offsets are 3, 7, 11 in width 12. L′ = 1 fails and L′ = 2 permits the crossing. U = 0 gives zero on both sides. At d = 1 the identity recovers `complete_blocks` for positive k.
- **PASS · `strided_overlapping_of_offsetMass`.** Only nonzero-score cells need limits. Interchanging finite sums and averaging the s equal marginals gives a₀. The complete count s⌊T/s⌋ eventually is positive and the scalar error is at most (T mod s)/T. At d = 1 the premises specialize to Phase 79's `AlignedLaw` and `OffsetMass`. For x = 0, v = 0 and p concentrated on the zero cell, both premises hold with a₀ = 1. For v ≥ 2ⁿ the cell premise is vacuous but the marginal forces a₀ = 0, correctly. Replace “exact minimal” in §5.3 with “sufficient”. The proof only needs convergence of the weighted sum once its target is known.
- **PASS · `not_simplyNormal_two_pow_of_prog_pair`.** Exactly the §5.3 implication for each ℓ ≥ 2. At start ℓt the pair 00 is equivalent to the base-2^ℓ digit at t lying below 2^(ℓ−2). Uniform digit limits give 2^(ℓ−2)/2^ℓ = 1/4, contradicting the supplied limit. For ℓ = 2 only digit zero qualifies. The witness x = 0 has p₀ = 1. The overlapping law alone cannot replace the stride premise, as §5.2's period 00011110 illustrates. The conclusion is equivalent to `¬ SimplyNormalIn (2 ^ ℓ) x`. A separate Hail scratch proof of the biconditional for all x and ℓ succeeded using `simp only [SimplyNormalIn, digitFreq, Nat.cast_pow, Nat.cast_ofNat, one_div]`. The predicate uses one divided by a cast natural base, explaining the normalization step.
- **PASS · `empirical_wordTV_ge_one_sub`.** N > 0 gives unit mass. The image of N starts has at most N codes, so the missing uniform mass gives the stated half-ℓ¹ floor 1 − N/2ⁿ. N = 1 gives equality. The additional n = 0 case has one code and zero TV. For N ≥ 2ⁿ the lower bound is nonpositive.
- **PASS · `finite_cc71_tv_transfer`.** With N ≥ k > 0, M = ⌊N/k⌋ ≥ 1 and R = N mod k, the identity kM+R = N is exact. The guard k−1+n ≤ kL protects every offset. Phase 79's `complete_blocks` identifies the first kM starts. Nonnegative score columns sum to one, giving ℓ¹ contraction. The whole-law tail estimate costs 2R/N before halving and R/N after, including zero at N = k. The type retains `hp_sum` and allows signed unit-mass tables. The proof only acknowledges that binder and works for every real table, as documented. Probability TV applies when p is also nonnegative. Remove the onset claim from the note's sample docstring. The finite estimate supplies no rate or onset without additional input.

## Hail receipt

Verified HEAD and clean status before edits. Copied the working source by SCP to `/tmp/p80_f_lrev.TXeE0b` on Hail. Its SHA-256 matched the local working copy (`1bac0ca08da262ad42f475628be9eb83112c711e2b668523ad4a730d1cab46f6`). Hail's Phase 79 source matched the reviewed Git blob by SHA-256 (`752644220ed760872f7565790ae751b5a28c3c000d57dede6dda955cba1c127a`).

Lean 4.36.0, Linux x86_64, revision `611c117bfaf7b7ae1cfcf246ce6fba31e8f509e9`. Used read-only imports from `~/phase79-hail` over `ssh -o BatchMode=yes hail`. Both commands exited 0 with zero warnings, errors or sorry declarations.

```sh
export PATH="$HOME/.elan/bin:$PATH"
cd ~/phase79-hail
d=/tmp/p80_f_lrev.TXeE0b
lake env lean -DwarningAsError=true "$d/Phase80LambertObservables.lean"
lake env lean -DwarningAsError=true "$d/AuditF.lean"
```

The second file copied the full source and appended one fully qualified `#print axioms` per declaration. Each of the seven names above returned exactly `[propext, Classical.choice, Quot.sound]`. No additional axioms or `sorryAx` appeared. EXIT traps cleaned the private scratch files and directories. This receipt covers standalone elaboration and the predicate bridge. Full unit verification remains pending integration.

Cross-model review is not independent human peer review.
