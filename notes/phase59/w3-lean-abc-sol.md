# Phase 59 Wave III · Conditional radical bounds in Lean

**Evidence label — Conditional.** Lean checks C1 with `habc : RationalABC` as an explicit theorem argument. `RationalABC` defines ordinary rational abc as a proposition, and its truth remains an assumption of these results. Alpöge’s December 7, 2026 release contains statements with proof placeholders. [Release archive](https://alpo.ge/statements_only.tar.gz) · [Statement inventory](https://www.math.uwaterloo.ca/~mrubinst/alpoge_41_statements/alpoge-statements.pdf)

The formalization follows the [C1 paper proof and blueprint](w1-c-subspace-abc-sol.md). Cross-model review is not independent human peer review.

## Scope

- For \(q=b^m\), the module proves that the computable square-root prefix equals \(P=\lfloor q\sqrt d\rfloor\), and that \(D=dq^2-P^2\) is positive for positive nonsquare \(d\). Under `RationalABC`, both log-radical ratios tend to one. The uniform bounds give \(\gcd(P,q)\le Gq^{2\varepsilon/(1+3\varepsilon)}\) and \(\operatorname{rad}(P)\operatorname{rad}(D)\ge Rq^{2/(1+3\varepsilon)}\) for each fixed \(\varepsilon>0\).
- The normalization uses the full \(\gcd(a^2,d)\) after dividing the numerator and denominator by their gcd. It orders the coprime sum for either sign of the reduced norm. The shifted prefix is an integer at every cut, and the shifted norm is nonzero for every shift and cut. Both radical limits use absolute values.
- For \(p=\lfloor q\varphi\rfloor\), the golden-ratio result gives exponent one for \(Z=2p-q\) and \(F=q^2+pq-p^2\). Its proof uses \(5q^2-Z^2=4F\). A radical limit for \(p\) itself requires a separate argument.
- The corollaries cover \(d=2,5,8,12\) and radix ten, including the golden ratio in radix ten. For each \(\eta>0\), `abc_sqrt_no_large_square_divisors` uniformly excludes \(s^2\mid P\) and \(s^2\mid D\) for every \(s\ge q^\eta\) at all sufficiently large cuts. This excludes such square divisors along any cofinal sequence.

## Hail verification

Hail checkout `~/phase38-full-gate` at `530d2a864db055eeb0e6638b9ebf73c4c45c5ab2`. Lean `4.36.0` (`611c117bfaf7b7ae1cfcf246ce6fba31e8f509e9`), Mathlib `fc4f59e577feb1a4956671bc04ac18aaaf8cd842`. Verification ran over SSH with `$HOME/.elan/bin` on `PATH`.

- `lake build NormalityChecker.Phase59AbcRadicals` completed after clearing this module’s stale build artifacts. Exit `0`, **zero warnings and zero errors**, wall `5.48 s`, user `15.01 s`, system `1.81 s`.
- `lake env leanchecker NormalityChecker.Phase59AbcRadicals` exited `0`, wall `5.78 s`, user `1.99 s`, system `3.81 s`.
- Local and Hail SHA-256 of [the Lean source](../../NormalityChecker/Phase59AbcRadicals.lean) matched byte for byte. Both reported `e76b5a15cb99c23406294c72ceaaba02e4e8ae421cb53523bafd2b9d916053ce`.
- The local and Hail whole-token scans each found **zero** occurrences of `sorry`, `admit`, `axiom`, `native_decide`, `ofReduceBool`, `implemented_by`, and `unsafe` in the Lean source.
- The source declares **42 theorems** (19 public and 23 private) and **9 public definitions**. Lean also exported four generated equation theorems. `#print axioms` covered all 32 exported declarations. The only dependencies reported were `propext`, `Classical.choice`, and `Quot.sound`.
- The audit reported only `[propext]` for `signedNorm`, `sqrtPrefix`, `shiftedPrefix`, `phiPrefix`, `phiNumerator`, `phiNorm`, `shiftedPrefix.eq_1`, `signedNorm.eq_1`, `phiNorm.eq_1`. Each of the other 23 exports reported `[propext, Classical.choice, Quot.sound]`.

## Exported signatures

Lean `#check` output from the built module.

```text
Phase59C1.rad (n : ℕ) : ℕ
Phase59C1.RationalABC : Prop
Phase59C1.signedNorm (d q : ℕ) (n : ℤ) : ℤ
Phase59C1.sqrtPrefix (d q : ℕ) : ℕ
Phase59C1.shiftedPrefix (d q : ℕ) (j : ℤ) : ℤ
Phase59C1.RadicalExponentOne (b : ℕ) (f : ℕ → ℕ) : Prop
Phase59C1.abc_radical_power_bounds (habc : Phase59C1.RationalABC) {b d : ℕ} (hb : 2 ≤ b) (hd : 0 < d) {U V ε : ℝ}
  (hU : 0 < U) (hV : 0 < V) (hε : 0 < ε) :
  ∃ G R,
    0 < G ∧
      0 < R ∧
        ∀ (m n : ℕ),
          have q := b ^ m;
          have D := Phase59C1.signedNorm d q ↑n;
          0 < n →
            D ≠ 0 →
              ↑n ≤ U * ↑q →
                ↑D.natAbs ≤ V * ↑q →
                  ↑(n.gcd q) ≤ G * ↑q ^ (2 * ε / (1 + 3 * ε)) ∧
                    R * ↑q ^ (2 / (1 + 3 * ε)) ≤ ↑(Phase59C1.rad n) * ↑(Phase59C1.rad D.natAbs)
Phase59C1.abc_quadratic_radical_tendsto (habc : Phase59C1.RationalABC) {b d : ℕ} (hb : 2 ≤ b) (hd : 0 < d) {n : ℕ → ℕ}
  {U V : ℝ} (hU : 0 < U) (hV : 0 < V)
  (hsize :
    ∀ᶠ (m : ℕ) in Filter.atTop,
      0 < n m ∧
        Phase59C1.signedNorm d (b ^ m) ↑(n m) ≠ 0 ∧
          ↑(n m) ≤ U * ↑b ^ m ∧ ↑(Phase59C1.signedNorm d (b ^ m) ↑(n m)).natAbs ≤ V * ↑b ^ m) :
  Phase59C1.RadicalExponentOne b n ∧
    Phase59C1.RadicalExponentOne b fun m => (Phase59C1.signedNorm d (b ^ m) ↑(n m)).natAbs
Phase59C1.sqrtPrefix_floor (d q : ℕ) : ⌊↑q * √↑d⌋ = ↑(Phase59C1.sqrtPrefix d q)
Phase59C1.signedNorm_ne_zero {d q : ℕ} (hd : 0 < d) (hns : ¬IsSquare d) (hq : 0 < q) (n : ℤ) :
  Phase59C1.signedNorm d q n ≠ 0
Phase59C1.sqrt_floor_norm_pos {d q : ℕ} (hd : 0 < d) (hns : ¬IsSquare d) (hq : 0 < q) :
  0 < Phase59C1.signedNorm d q ↑(Phase59C1.sqrtPrefix d q)
Phase59C1.abc_sqrt_radical_power_bounds (habc : Phase59C1.RationalABC) {b d : ℕ} (hb : 2 ≤ b) (hd : 0 < d)
  (hns : ¬IsSquare d) {ε : ℝ} (hε : 0 < ε) :
  ∃ G R,
    0 < G ∧
      0 < R ∧
        ∀ (m : ℕ),
          have q := b ^ m;
          have P := Phase59C1.sqrtPrefix d q;
          have D := Phase59C1.signedNorm d q ↑P;
          ↑(P.gcd q) ≤ G * ↑q ^ (2 * ε / (1 + 3 * ε)) ∧
            R * ↑q ^ (2 / (1 + 3 * ε)) ≤ ↑(Phase59C1.rad P) * ↑(Phase59C1.rad D.natAbs)
Phase59C1.abc_sqrt_radical_tendsto (habc : Phase59C1.RationalABC) {b d : ℕ} (hb : 2 ≤ b) (hd : 0 < d)
  (hns : ¬IsSquare d) :
  (Phase59C1.RadicalExponentOne b fun m => Phase59C1.sqrtPrefix d (b ^ m)) ∧
    Phase59C1.RadicalExponentOne b fun m => (Phase59C1.signedNorm d (b ^ m) ↑(Phase59C1.sqrtPrefix d (b ^ m))).natAbs
Phase59C1.shifted_sqrt_norm_ne_zero {b d : ℕ} (hb : 2 ≤ b) (hd : 0 < d) (hns : ¬IsSquare d) (m : ℕ) (j : ℤ) :
  Phase59C1.signedNorm d (b ^ m) (Phase59C1.shiftedPrefix d (b ^ m) j) ≠ 0
Phase59C1.abc_shifted_sqrt_radical_tendsto (habc : Phase59C1.RationalABC) {b d : ℕ} (hb : 2 ≤ b) (hd : 0 < d)
  (hns : ¬IsSquare d) (j : ℤ) :
  (Phase59C1.RadicalExponentOne b fun m => (Phase59C1.shiftedPrefix d (b ^ m) j).natAbs) ∧
    Phase59C1.RadicalExponentOne b fun m =>
      (Phase59C1.signedNorm d (b ^ m) (Phase59C1.shiftedPrefix d (b ^ m) j)).natAbs
Phase59C1.phiPrefix (q : ℕ) : ℕ
Phase59C1.phiNumerator (q : ℕ) : ℕ
Phase59C1.phiNorm (q : ℕ) : ℕ
Phase59C1.phiPrefix_floor (q : ℕ) : ⌊↑q * ((1 + √5) / 2)⌋ = ↑(Phase59C1.phiPrefix q)
Phase59C1.phiCut_signed_values {q : ℕ} (hq : 0 < q) :
  have p := ↑(Phase59C1.phiPrefix q);
  ↑(Phase59C1.phiNumerator q) = 2 * p - ↑q ∧ ↑(Phase59C1.phiNorm q) = ↑q ^ 2 + p * ↑q - p ^ 2
Phase59C1.abc_phi_radical_tendsto (habc : Phase59C1.RationalABC) {b : ℕ} (hb : 2 ≤ b) :
  (Phase59C1.RadicalExponentOne b fun m => Phase59C1.phiNumerator (b ^ m)) ∧
    Phase59C1.RadicalExponentOne b fun m => Phase59C1.phiNorm (b ^ m)
Phase59C1.abc_sqrt_no_large_square_divisors (habc : Phase59C1.RationalABC) {b d : ℕ} (hb : 2 ≤ b) (hd : 0 < d)
  (hns : ¬IsSquare d) {η : ℝ} (hη : 0 < η) :
  ∀ᶠ (m : ℕ) in Filter.atTop,
    ∀ (s : ℕ),
      (↑b ^ m) ^ η ≤ ↑s →
        ¬s ^ 2 ∣ Phase59C1.sqrtPrefix d (b ^ m) ∧
          ¬s ^ 2 ∣ (Phase59C1.signedNorm d (b ^ m) ↑(Phase59C1.sqrtPrefix d (b ^ m))).natAbs
Phase59C1.abc_sqrt_two_radical_tendsto (habc : Phase59C1.RationalABC) {b : ℕ} (hb : 2 ≤ b) :
  (Phase59C1.RadicalExponentOne b fun m => Phase59C1.sqrtPrefix 2 (b ^ m)) ∧
    Phase59C1.RadicalExponentOne b fun m => (Phase59C1.signedNorm 2 (b ^ m) ↑(Phase59C1.sqrtPrefix 2 (b ^ m))).natAbs
Phase59C1.abc_sqrt_five_radical_tendsto (habc : Phase59C1.RationalABC) {b : ℕ} (hb : 2 ≤ b) :
  (Phase59C1.RadicalExponentOne b fun m => Phase59C1.sqrtPrefix 5 (b ^ m)) ∧
    Phase59C1.RadicalExponentOne b fun m => (Phase59C1.signedNorm 5 (b ^ m) ↑(Phase59C1.sqrtPrefix 5 (b ^ m))).natAbs
Phase59C1.abc_sqrt_eight_radical_tendsto (habc : Phase59C1.RationalABC) {b : ℕ} (hb : 2 ≤ b) :
  (Phase59C1.RadicalExponentOne b fun m => Phase59C1.sqrtPrefix 8 (b ^ m)) ∧
    Phase59C1.RadicalExponentOne b fun m => (Phase59C1.signedNorm 8 (b ^ m) ↑(Phase59C1.sqrtPrefix 8 (b ^ m))).natAbs
Phase59C1.abc_sqrt_twelve_radical_tendsto (habc : Phase59C1.RationalABC) {b : ℕ} (hb : 2 ≤ b) :
  (Phase59C1.RadicalExponentOne b fun m => Phase59C1.sqrtPrefix 12 (b ^ m)) ∧
    Phase59C1.RadicalExponentOne b fun m => (Phase59C1.signedNorm 12 (b ^ m) ↑(Phase59C1.sqrtPrefix 12 (b ^ m))).natAbs
Phase59C1.abc_decimal_sqrt_radical_tendsto (habc : Phase59C1.RationalABC) {d : ℕ} (hd : 0 < d) (hns : ¬IsSquare d) :
  (Phase59C1.RadicalExponentOne 10 fun m => Phase59C1.sqrtPrefix d (10 ^ m)) ∧
    Phase59C1.RadicalExponentOne 10 fun m => (Phase59C1.signedNorm d (10 ^ m) ↑(Phase59C1.sqrtPrefix d (10 ^ m))).natAbs
Phase59C1.abc_decimal_phi_radical_tendsto (habc : Phase59C1.RationalABC) :
  (Phase59C1.RadicalExponentOne 10 fun m => Phase59C1.phiNumerator (10 ^ m)) ∧
    Phase59C1.RadicalExponentOne 10 fun m => Phase59C1.phiNorm (10 ^ m)
Phase59C1.rad.eq_1 (n : ℕ) : Phase59C1.rad n = n.primeFactors.prod id
Phase59C1.shiftedPrefix.eq_1 (d q : ℕ) (j : ℤ) : Phase59C1.shiftedPrefix d q j = ↑(Phase59C1.sqrtPrefix d q) + j
Phase59C1.signedNorm.eq_1 (d q : ℕ) (n : ℤ) : Phase59C1.signedNorm d q n = ↑d * ↑q ^ 2 - n ^ 2
Phase59C1.phiNorm.eq_1 (q : ℕ) :
  Phase59C1.phiNorm q = (↑q ^ 2 + ↑(Phase59C1.phiPrefix q) * ↑q - ↑(Phase59C1.phiPrefix q) ^ 2).natAbs
```
