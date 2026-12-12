# Phase 44 Wave I referee report: tracks A, B, C and Wildcard

**R3-Review-ABC-W1-Sonnet**, independent cross-provider mathematical referee (Claude Sonnet 5.5). Reviewed commit `ee11ad2`.

**Scope and standing caveat.** This is a cross-provider AI review of the four Sol `xhigh` Wave I deliverables. **Cross-provider AI review is not independent human peer review.** It gives no change of registry status, benchmark status or evidence label. Verdicts below are recommendations to the PI.

| Track | Deliverable | Verdict |
|---|---|---|
| A | `w1-arithmetic-balance-sol.md` and `phase44_arithmetic_balance_sol.py` | **Sound with repairs** (one rendering defect, wording and label repairs) |
| B | `w1-finite-family-sol.md` and `phase44_finite_family_sol.py` | **Sound with repairs** (label and hypothesis repairs, no mathematical error found) |
| C | `w1-order-extension-sol.md` and `phase44_order_extension_sol.py` | **Sound with repairs** (minor; solver scaling and presentation) |
| W | `w1-wildcard-sol.md` and `phase44_wildcard_sol.py` | **Sound with repairs** (a non-sharpness remark, priority citations) |

No Critical findings and no Major gap in any track. Every headline claim I tested survived independent exact or high-precision checks. A claim is recorded as unverified only where I say so.

## 0. Method and evidence

All commands were run on the Windows host (Python 3.13). Scratch scripts lived in the session scratchpad outside the repository. They were not added to the worktree and are not committed. The Hail/Lean build was not exercised because no Lean statement was changed.

1. **Verifiers.** All four scripts, run with `python -B`, exit 0 with their "verified/PASS" lines:
   - arithmetic balance: all witnesses verified (3.5 s);
   - finite family: 26,490 checks (2.0 s);
   - order extension: 24 base/order cases (27.7 s);
   - wildcard: four instances (4.5 s).
2. **Zero floats.** Three checks per script, all clean:
   - AST scan: no float literals, no `float`/`math.sqrt`/`log`/`exp`/`random` calls. The `math` imports are `factorial`, `isqrt`, `gcd`, `lcm`, `comb`, `prod`, `ceil`, `floor` only.
   - Runtime: every `/` rewritten to assert a non-float result. Divisions executed: 0 (arithmetic balance), 12,493 (finite family), 126,931 (wildcard), 760,054 (order extension). Float-valued results: 0 in every script.
   - A `sys.setprofile` pass over C-level returns found 0 float returns in all four scripts.
3. **Independent scratch checks** (outside the repository):
   - Track A: exact rationals, ln 2 to 4,300 bits.
   - Track B: exhaustive integer enumeration and exact `Fraction` 3-adic valuations.
   - Track C: exact random tables and an exact LP stress.
   - Wildcard: 200-bit fixed-point and `uint64` finite-difference simulations up to N = 3·10⁷.
4. **Literature.** Two web searches for priority. Results are leads, not verified priority.

Evidence labels (`Kernel-verified`, `Lean-supported paper proof`, `Paper proof`, `Finite certificate`, `Conditional`, `External input`, `Open`) are checked in §5.

## 1. Track A — `W1-A-ArithmeticBalance-Sol`: Sound with repairs

### What I verified independently

- **Taylor identities.** For n = 1..600, with ln 2 to 4,300 bits and exact `Fraction` Taylor tails, I checked every identity:
  - `u_n = r_n + t_n − c_n⁺` and `1 − u_n = {S_n} + v_n − c_n⁻`;
  - `c⁺ + c⁻ = z_n`, with the strict tie rule;
  - `t_n + v_n = δ_n`, `1/(n+2) < t_n < 1/(n+1)`, `0 < v_n < 1/((n+1)(n+2))`;
  - `q_n = d_{n+1} + 2c_n⁺ − c_{n+1}⁺`.

  All hold. Through time 512 the scratch gave 5 positive wraps, 0 negative wraps, `Z = 5` and 262 ones in 512 bits, exactly as the verifier reports. There are only 3 positive episode starts through 600.
- **Carry-run recovery.** The opening theorem holds exactly, where the terminal run is resolved by scanning past the prefix. For K = 100, 200, 300, 400, 500 the number of ones among d₂..d_{K+1} equals (positions in 1-runs followed by 0) + (#{q_n = 0 with a positive wrap starting at n+1}) in every case: 55, 106, 161, 213, 258. With the terminal run unresolved my first count was off by one (303 vs 304), which is precisely the "unresolved terminal run" caveat of §2.2.
- **Episode-start bound.** I re-derived every step: `u_n < t_n < 1/(n+1) ≤ 2^{−H}`, `2H` ones for a negative start, disjoint charged intervals, the `2(M−1)` weight below M, and the choice `M = ⌊N/(log₂N)²⌋`. It is correct, and in fact it bounds `E⁺ + 2E⁻`.
- **Prime-denominator Taylor reflection exclusion.**
  - The mod-p algebra is right: the factor is `1 + 2^h + 2^{h−2}·1_{2p≤n+h}`, and multiplied by 4 it is `4 + 4·2^h` or `4 + 5·2^h`.
  - I tested every prime `p ∈ (n/2, n]` with `p > 4 + 5·2^h` for h = 1..5, n = 10..879. That is 154,027 triples, with 0 counterexamples: `p | den(R_n + R_{n+h})` always.
  - The hypothesis is not vacuous. For smaller p there were 21 triples (n < 300, h ≤ 4) with `p ∤ den`.
- **Padé and quadratic prefixes.** The Padé bound `0 < log((1+z)/(1−z)) − 2z/(1−z²/3) ≤ 2z⁵/(5(1−z²))` is right, and `P(1/3) = 9/13`. The finite certificates check out independently: ln 2 and 9/13 agree on exactly 9 bits, √2−1 and 2/5 on exactly 4. The 11/63 orbit has no reflected state.
- **The two explicit irrational series.**
  - `X = 1/3 + Σ_{m∈{j!}} 4^{−m}`: base-4 digits in {1,2}, so each binary pair is exactly `01` or `10`. Over 3,000 bits there are exactly 1,500 ones and no `000` or `111`. The exact value matches.
  - `Y` with `a_m = 1 + 2·1_{m square}` gives binary 1-frequency → 1/3 (0.342 at 4,500 bits, with the `+⌊√k⌋` correction visible).
  - The stated frequencies are correct.
- **Packet normalisation identity** `N·F₁ = J − C`: 200 random packet systems, all exact.
- **Barrier example** (`0¹1¹0²1²…`): the wrap density tends to 1/2 only slowly. I measured 0.357 at N = 3,000, consistent with the predicted `O(log N/√N)` loss from run ends. This is not an error (see A-m5).
- **Transfer-theorem bookkeeping, circle-error barrier model and irrationality of ln 2.**
  - The inequalities and the sufficient test `2^n|x − a/Q| < 1/(2Q)` are algebraically correct.
  - The circle-error model `1/(2^m+1) = 0.\overline{0^m1^m}` is correct, with average circle error `(1/m)(2^m−1)/(2^m+1) < 1/m` and mismatch rate exactly 1/2.
  - The Hermite-type irrationality proof is the standard one.

### Findings

**A-M1 (Moderate, defect).** `w1-arithmetic-balance-sol.md:128` and `:132` use `¤¤¤math` and `¤¤¤` instead of a fenced `math` block. The displayed Padé error bound renders as literal text. AGENTS.md requires the rendered Markdown to be checked.
*Fix.* Replace line 128 with the three-backtick opener plus `math`, and line 132 with a three-backtick closer. The grep for `¤` shows exactly these two lines.

**A-m2 (Minor, scope wording).** Line 3 states the headline theorem as a statement about the prefix count "through time N". It is exact only after scanning to the first symbol ≠ 1 at or beyond the end of the prefix (line 100 handles this). The asymptotic statement along all N is unaffected.
*Fix.* Append to line 3 "(with the terminal run of 1s resolved by scanning forward)".

**A-m3 (Minor, significance).** The carry-run recovery is an exact reformulation of the binary digit stream through the integer carries of the rational Taylor orbit. It converts the digit question into a frequency question for runs of `q_n = 1` and does not narrow it. The note says this correctly with its **Open** labels. The positive-wrap bound does not bound the runs that carry the mass. The note should say that the `N/log₂N` bound controls only the second summand of the recovery formula, not the run mass.
*Fix.* Add one sentence after line 3: "The wrap-start bound controls only the correction term; the run mass is the Open content."

**A-m4 (Minor, exposition).** Line 56: "Multiplying by a fixed denominator for e^a" is unnecessary, because `e^a = 2^b` is an integer. The integration-by-parts irrationality proof of ln 2 is classical; cite it (Hermite/Niven).
*Fix.* Cite Niven's proof and delete the clause.

**A-m5 (Minor, rate).** The barrier (§2.3, line 104) gives wrap density → 1/2 at rate `O(log N/√N)`. The slowness explains why a finite experiment at N = 3,000 sees about 0.36. Add "with error `O(√N log N)/N`" after "density 1/2".

**A-m6 (Moderate in clarity, no error found).** The sharpness and rigidity paragraph (line 170) packs several independent claims into one paragraph:
1. coverage-ρ sharpness;
2. zero finite-state dimension of the 1/3 model;
3. phase-switching under the aggregate hypothesis;
4. the AC-03 comparison.

The ρ-sharpness arithmetic is correct: endpoints `ρ/2` and `1 − ρ/2`. The ρ = 0 endpoints and the "remain greedy" remark are asserted without construction.
*Fix.* Split into four bullets, and give the explicit sparse-opposite-digit construction (digits `1` at positions growing like `2^j`) for ρ = 0.

**A-m7 (Minor, labels).** Line 5 assigns Bertrand's postulate the label **External input**. It is a classical theorem. That is acceptable, but the label should also name the prime number theorem if it is used. It is not used in Track A.

## 2. Track B — `W1-B-FiniteFamily-Sol`: Sound with repairs

### What I verified independently

- **Binary partition.**
  - I assigned every 3-free seed below 3·10⁵ to the four families `{1}`, `{8·5^a}`, `P`, complement. There were 0 overlaps.
  - No seed in `P` has more than one decomposition `a·m` (0 multi-decompositions).
  - `v₂(a·m) ≤ 2` for every `a` coprime to 210 and `m ∈ G`, so `P` is disjoint from the `8·5^a` family (v₂ = 3).
  - `2^a` with a ≥ 4 lies in the complement family.
  - Counts below 3·10⁵: 1, 7, 1,908, 198,084. Coverage is by definition of the complement, and disjointness and uniqueness hold.
- **Ternary partition.**
  - Seed classes `{1}`, `{7,11}-smooth`, residual ≡ 1, 3 mod 4: counts 1, 22, 39,989, 39,988 among odd 5-free seeds below 2·10⁵, with correct coverage and disjointness.
  - `13(20t+1)` and `13(20t+3)` are residual seeds in the two progression classes.
  - Every odd n has a unique 5-free seed.
- **Collective-carry theorem.**
  - Theorem 1's telescope `Σ(d_{n+1}(X) − d_{n+1}(A)) = Σ e_n + e₀ − e_N` is exact on 300 random rational instances, including negative remainders, with `0 ≤ C ≤ s`.
  - The reflection identity `e(u,w) + e(J(u),J(w)) = 1_{u=0} − 1_{w=0}` is exact on 2,000 random cases.
  - The `h_δ` formulas match `g − g_δ` exactly, and `g_δ` is odd under J.
  - The examples are consistent: `(1/7, 2/7)` phases `3/7, 6/7, 5/7` average 2/3, and `(1/7, 1/7)` gives the carry-2 density 1/21.
  - The `D` and `1 − D` example gives `z_n = 1` pointwise.
  - The three-progression example sums exactly to `1/3` (see B-m5).
- **Seven-ray packet.**
  - Signed numerators `−28, 21, −20, 15, 14, −12, 10` sum to 0.
  - Seeds and offsets `(5,20,7,28,10,35,14)`, all offsets ≤ 1, are right.
  - `E′ = {15, 24, 40}` with `−8 + 5 + 3 = 0` is correct.
  - **3-adic reset.** I computed the exact aggregate sum over all of `P` with all indices ≤ n and found `v₃ ≥ 1` (so 3-integral) at every tested n in `I_k = [44.1·3^k, 45·3^k)` for k = 1, 2, 3 (n = 133, 134, 397, 398, 401, 404, 1191, 1192, 1203, 1214). A scan of n = 40..129 outside the intervals found 62 shifts with negative valuation, so the interval condition is doing real work.
  - The shell-density arithmetic (lower factor η/2, upper factor 3η/(2(1+η))) and the off-axis argument (admissible scales a < 9q, forced `a = q`, Fermat reduction) re-derive correctly.
- **Theorem 4 (isolated-large-prime exclusion).**
  - The proof is correct: `ℓ ≤ K`, only `3^d` and `2·3^d` can be multiples of `3^d`, `H` has 3-adic unit leading behaviour, and `K!·H` is a nonzero integer of size ≤ `K·K!`.
  - **Brute force.** I enumerated all subsets of the integer window `[L, 3L)` with `Σ(−1)^e/e = 0`, for L = 5..21 (meet in the middle). Nonempty solutions exist only at L = 14, 15 (primes 5, 7 at offset 1) and L = 19..21 (prime 7 at offset 1). There are 0 solutions with a prime seed at offset 0, as the zero-offset case of Theorem 4 predicts, and no prime ≥ 11 appears.
- **Track T5 exclusions and grammar.**
  - BC-26 is `L(1, χ₁₂) = ln(2+√3)/√3`.
  - The generating-function simplification `(1−t⁴−t⁶+t¹⁰)/(1−t¹²) = (1−t²)/(1−t²+t⁴)` is correct, with antiderivative `atanh(√3t/(1+t²))/√3`.
  - Both claimed series, `(1/2)Σ(3/4)^j/(2j+1)` and `(2/3)Σ(1/3)^j/(2j+1)`, evaluate to `ln(2+√3)/√3`. `(2/3)Σ(−1/3)^j/(2j+1)` gives `π/(3√3)` for BC-24.
  - `ln 10 = 4 ln 2 − Σ(3/8)^n/n` is right.
  - The `3/4` radix mismatch holds by the valuation argument: `v₃(3/4) > 0`, so `3/4 ≠ b^{−r}`. The registry note for BC-26 localises the radix-three row of BC-26 on the `1/3` form, which is consistent with Exclusion 2's remark that `1/3` fits.
- **References.** All relative links in the four notes resolve. `LS-01` is `status = "lean"` with unsigned finite-support normality in the defining radix. The base commit `d4879e9` exists. GF-286, GF-290 and GF-298 are `paper` status, so "paper proof" is the right label for results depending on them.

### Findings

**B-M1 (Moderate, label and hypothesis).** `w1-finite-family-sol.md:28` labels binary normality of `R₁` as **Lean-supported paper proof**. LS-01 (scope field) asserts normality only in the defining radix `b = 2⁸`. The passage to radix 2 rests on the note's sketch "average the eight offsets and apply rational scaling". The Lean-supported part is exactly normality of `(1/8)·Σ_{m∈⟨3,5⟩} 256^{−m}/m` in radix 256. That passage is the classical equivalence of normality in `b` and `b^k` (Pillai/Niven–Zuckerman), which should be cited, or the sketch completed (a binary word of length ℓ is a union of radix-2⁸ cylinders after choosing the offset, and the offsets average).
*Fix.* Relabel as "**Lean-supported paper proof** (radix 2⁸) plus **External input** (normality in radix `b^k` implies normality in radix `b`; Niven–Zuckerman 1951)".

**B-M2 (Moderate, label).** Theorem 2, "sharp asymptotic seam condition" (lines 68–83), is an equivalence whose only hypotheses are asymptotic reflection-invariance of the empirical law of the *output* phases `w_n = t_n(X)` and uniformity of `u_n`. Reflection symmetry of `w_n` is nearly as strong as the conclusion, and is not checkable from core data alone. The note itself says so in the **Conditional** paragraph that follows. The word "sharp" is unsupported anywhere in the note (no sharpness example for the constant or the form).
*Fix.* Heading: "Theorem 2 (**Conditional** seam criterion)", drop "sharp", and state in the first line that the hypothesis is a symmetry hypothesis on the output law.

**B-m3 (Minor, quantifiers).** Opening paragraph and §6 item 5 state that the carry balance for the partition is **Open**. Correct. But §1's last sentence "R₂ prefix resets" (line 28) is not defined at that point. It should say "R₂ is the packet family of §4".

**B-m4 (Minor, bound).** Theorem 4's cutoff `K·K!` with `K = 3^{d+1} − 1` is far from sharp: at `d = 1` it is 322,560, while the exhaustive search up to L = 21 finds only primes 5 and 7. Not an error. A one-line remark saves a later reader from treating it as a computed barrier.

**B-m5 (Minor, triviality).** The "simply normal sum that fails full normality" paragraph (line 89) produces the rational number `1/3`. The cancellation `−ΣM_i + A = 0` makes the example identically `X = 1/3`, so "Theorem 1 gives zero mean defect" is a restatement. It correctly illustrates that the criterion is collective, but says nothing about native families, and the note itself says the construction "uses digits of the specified core". Add "(here `X = 1/3`)".

**B-m6 (Minor, completeness).** The "Higher polylogs" bullet (line 165) states that the exact sign identity does not certify prefix resets for `s ≥ 2` because the error valuation is `1 − (s−1)j`. This is correctly flagged as a limitation. No further action.

## 3. Track C — `W1-C-OrderExtension-Sol`: Sound with repairs

### What I verified independently

- **Constraint count `b^{k−2}(b−1)²`.** The kernel of both marginal maps on a fixed interior word has dimension `(b−1)²` (2b−1 independent constraints on b² entries, one dependency per interior word), summed over `b^{k−2}` interior words. The H-matrix construction has zero row and column sums, and all contrasts are independent. My exact random-table tests agree.
- **Stability bound** `max_w |P(w) − b^{−k}| ≤ ((3b−2)/b²) ε + β/b + (b−1)² E`, tested on random positive tables for `(b,k)` with `b^k ≤ 300` (60 tables per case, including non-stationary ones with `β > 0`) and on 100 near-uniform perturbations per case. No violation. The coefficient bookkeeping `(2b−2)/b² + 1/b` is correct.
- **Asymptotic stationarity boundary error.** `N(q(v) − p(v)) = 1_{suffix=v} − 1_{prefix=v}` is exact, so `β ≤ 1/N`.
- **Binary Walsh reconstruction** is exact for `k = 2..5` on arbitrary signed rational tables. The reconstruction formula `P(auc) = (p(au) + q(uc))/2 − M(u)/4 + 2^{−k}(2a−1)(2c−1)ΣC_{{0,k−1}∪S}χ_S(w)` held for every word of every table. `C_{{0,1}} = 1 − 2(P(01) + P(10))` at `k = 2`. The general bound `ε + β/2 + 2^{−k}Σ|C|` follows from the same bookkeeping.
- **Rational contrasts.** The integer orthogonal basis `h_j`, `h_j^* = h_j/(j(j+1))` and `B_h = 1 − 1/b` hold exactly for `b = 2..5`. The identity `H = ΣT_{ij}h_i^*h_j^*` holds for random signed tables at `k = 2, 3`.
- **The explicit witness.**
  - `X = Σ(63 + 63t_n)/4096^{n+1}` and `Y = 13X`. I built both by exact integer arithmetic over 3,000 blocks, so a carry-free `13·block` is checked by assertion. Block patterns `000000111111`, `000001111110` for X, and `001100110011`, `011001100110` for 13X, are as claimed.
  - X: one-frequency 0.5, pair table `00: 0.4167, 01: 0.0833, 10: 0.0833, 11: 0.4167`, so exact order 1.
  - 13X: one-frequency 0.5, pair table all 0.25, and triple `111` has frequency 0 (and `000: 0.0278`, `010` and `101` as the block cycle forces), so exact order 2 with `111` absent across seams.
  - The Thue–Morse non-periodicity argument (`t_{2^m − p}` alternates with the parity of m) is valid.
- **Power-radix counterexample.** I constructed the de Bruijn-based rational counterexample for `(b, m, k) = (2,2,2), (2,2,3), (2,3,2), (3,2,2)`. In every case the base-`b^m` order-k tables are exactly uniform, the base-b length `(k−1)m + 1` is uniform, length `(k−1)m + 2` is not, and the overlap equality rate matches `1/b + (1−1/b)/m` exactly (0.75, 0.75, 0.6667, 0.6667). The sharpness claim for `k ↦ (k−1)m + 1` is confirmed.
- **Order-step examples.** `2·0.\overline{0132}_4 = 4/17 = 0.\overline{0330}_4` is not simply normal, and `13·(1/65) = 1/5` upgrades order 1 to order 2. Both are exact.
- **Exact LP / Farkas solver.** I called the API directly.
  - 45 randomly generated feasible equality/inequality systems for `(2,2), (2,3), (3,2)`: every `verify_result` returned True. Statuses were `uniform-forced` ×18 and `countermodel` ×27.
  - Every countermodel table, once expanded, satisfied stationarity, uniform marginals, nonnegativity and every supplied row, and was nonuniform. Every equality-only `uniform-forced` verdict agreed with an independent exact rank computation (rank = dimension).
  - Hand-built cases verified: infeasible (`P(000) = 1/2`, `P(000) = 1/16`), `uniform-excluded`, `countermodel` on a proper face.
  - Equality-only systems at `(2,4)` with 6 and 9 rows and `(3,3)` with 6 and 12 rows solve in under 0.1 s and verify.
  - One aggregate random stress that mixed up to `dim + 1` dense equalities with up to 3 five-term inequalities at `(2,4)` and `(3,3)` ran more than 10 minutes and I cancelled it. I did not isolate the case, so this is an observation of scaling, not a bug report. Isolated inequality-only cases of the same size solve instantly.

### Findings

**C-m1 (Minor, solver scaling).** Line 147 acknowledges worst-case Fourier–Motzkin growth, and line 161 mentions "a production search interrupted by a resource limit". The reference solver has no resource guard and no `incomplete` status. A caller handing it dense systems at `(3,3)` or `(2,4)` can hang (my aggregate stress). Since Campaign X Track T3 will drive this solver, a bounded interface is cheap.
*Fix.* Add a row-count or time budget to `solve` that returns a status `incomplete` with no mathematical content, and record it in §7's API list.

**C-m2 (Minor, exposition).** Line 114's irrationality paragraph contains a transducer sentence and an unnecessary second route. The needed fact, that the Thue–Morse sequence is not eventually periodic, is classical. The first argument in the paragraph (shift by `2^m`, then `t_{2^m−p}`) is self-contained and correct.
*Fix.* Delete the transducer sentences and cite Thue–Morse non-periodicity (Allouche–Shallit).

**C-m3 (Minor, label).** Line 112 describes `X` as "an irrational arithmetic value". It is a 2-automatic explicit number and the claim is a transfer-law statement. "Explicit automatic witness" is the accurate word, and the sentence "no priority claim" at line 124 is appropriate. The example is classical machinery applied to a multiplier; it does not touch the order question for any arithmetic constant in the benchmark roster.

**C-m4 (Minor, sharpness not demonstrated).** Several sharpness assertions (the constants `(b−1)²` and `1/4`, the `k + s` threshold) are argued only by sketched constructions. I verified the formulas and the `k + s` jump argument at the level of algebra, not each sharpness construction. They are not used downstream, but should carry "sketch" if reused.

## 4. Track W — `W1-W1-Wildcard-Sol`: Sound with repairs

### What I verified independently

- **Divisibility criterion (`d+1` offsets, `b | some c_i`).** I computed the primitive Lagrange relation `c` for 16 `(b, d, offsets)` configurations with `α = √2/d!`, and tested uniformity of the joint digit law in both directions.
  - `b | c_i` predicted uniform; observed uniform (chi²/df ≈ 1): `(2,3,(0,1,2,4))` relation `(−3,8,−6,1)`; `(2,3,(0,2,3,7))` relation `(−10,42,−35,3)`; `(3,3,(0,1,2,3))`; `(3,3,(0,1,2,4))`; `(3,3,(0,1,2,5))`; `(2,2,(0,2,5))`; `(3,2,(0,2,5))`; `(2,4,(0..4))`; `(3,4,(0..4))`; `(5,4,(0,1,2,3,5))`; `(5,5,(0..5))`.
  - No `c_i` divisible by `b` predicted nonuniform; observed nonuniform: `(2,3,(0,1,2,3))`; `(3,3,(0,1,3,4))` (chi²/df ≈ 20); `(3,2,(0,1,2))`; `(2,1,·)`; `(4,2,(0,1,2))`; `(6,2,(0,1,2))`; `(7,3,(0,1,2,3))`; `(4,3,(0,1,2,3))`; `(5,3,(0..3))`.
  - Tiny-bias cases `(5,4,(0..4))` and `(7,5,(0..5))` have χ² near noise at N = 6·10⁴ to 2·10⁵. With N = 2·10⁷ (finite differences in `uint64`) the residue statistic `Σc_i·w_i mod b` for `(5,4,(0..4))` is `1.0156, 0.9926, 0.9892, 0.9916, 1.0109` (sd ≈ 0.0005): a significant bias of the predicted tiny size. The divisible control `(2,3,(0,1,2,4))` gives `1.0003, 0.9997` (sd 0.0003).
  - So the criterion is confirmed in both directions, including when the bias is very small.
- **Binary quadratic remark.** Three primitive coefficients sum to 0, so one is even. Confirmed algebraically.
- **Euler–Frobenius nonvanishing at `ζ = e(1/b)`.** For b = 2..8, m = 2..8, 400 random `u` each, `min|Σ_k f_m(k+u)ζ^k| = 3.3·10⁻⁶` (near a root at a particular `u`, never zero). For `b = 2`, `m = 2, 4, 6` the sum vanishes exactly at `u = 1/2`, as the note's rational-`u` exception predicts. I derived `H₃(u) = 2u(u−1) ≠ 0`.
- **Ternary cubics have exact order 4.**
  - Lengths 1–4 are uniform and length 5 is not, for every `δ` tested:
    - the note's witness `P = (1/√2)n³/6`;
    - `α = √2/6` with irrational lower coefficients;
    - `α = (√2−1)/6` (δ ≈ 0.414);
    - `α = 1/6 + (√2−1)/6000` (6α = 1 + (√2−1)/1000, so δ ≈ 4·10⁻⁴, irrational);
    - `α = 1/12 + (√2−1)/60000` (δ ≈ 0.5);
    - `α = 1 + (√2−1)/6000` (6α just above 6, δ ≈ 4·10⁻⁴).
  - chi²/df at L = 5 is 29–41, against ≈ 1 at L ≤ 4. The small-δ case has chi² 1.5–2.8 at L ≤ 4 because of slow convergence.
  - Control: ternary quadratic is uniform at L ≤ 2, not at L = 3 (chi²/df 1,057).
  - The note's `F₅(00000) = (121 − 162δ)/1944 = 0.003317` for `δ = 1/√2` compares to 0.003153 from 3·10⁵ samples (1.6σ), and to `1/243 = 0.004115`.
  - The `δ > 113/162` inequality is correct (0.7071 > 0.6975).
  - Relation analysis at length 5: `H = (Z−1)³(a + bZ)` has middle coefficient `3(b − a)`, invisible unless `a = b`, leaving the multiples of `(−1,2,0,−2,1)`. Correct.
- **Prime-power lower bound.**
  - The band-support argument (`(Z−1)^{p^a} ≡ Z^{p^a} − 1` mod p, at most `2(r+1) ≤ d` monomials cannot vanish to order d) is correct.
  - Cross-checks at the bounds: for `(2,4)` and `(3,3)`, uniform at `L = d+⌊d/2⌋`. Empirical chi² at `(2,4)`, `L = 5..8` and `(2,8)`, `L = 9..12` shows no significant departure (|z| ≤ 3).
  - `(2,2)` first fails at `L = 4`, `(3,3)` at `L = 5`, `(2,3)` at `L = 4`, `(5,4)` at `L = 5` (the finite relation search finds visible relations at these lengths).
  - `d = 4`, base 2: the search shows no visible relation with integer `Q` entries in `[−7, 7]` through `L = 7`; the first visible one appears at `L = 8` (`[−7, 21, −21, 7, 7, −21, 21, −7]`). So the lower bound `d+⌊d/2⌋ = 6` is not sharp there.
- **Discrepancy constant `G₂ = 3/2 − 2δ`.** Recomputed from the binary rotation pair table (`00: δ−1/2`, `01, 10: 1−δ`, `11: δ−1/2`): range of cumulative minus position is `3/2 − 2δ`.
- **Cutoff argument.** The absent-word claim is sound: words at starts inside open cells are determined by the cell, at most `Σ binom(M, k)` cells; boundary starts number at most `dL`; `binom(M, L) ≥ b^L` for `M ≥ bL`.

### Findings

**W-m1 (Minor, non-sharpness remark).** Lines 13 and 112: "uniform through length `d + ⌊d/2⌋`" is a lower bound, and it is not sharp in general. For `(b, d) = (2, 4)` the exhaustive visible-relation search finds none until length 8 (integer `Q` in `[−7, 7]`, a finite search, not a proof), so the true order is at least 7 on that evidence. The note makes no claim of exactness for general prime powers, only for `d = p = 3`. A reader may over-read "`d + ⌊d/2⌋`". Add: "The lower bound is attained for `(p, d) = (3, 3)` and `(2, 2)` and is not sharp in general (computationally `(2, 4)` has order ≥ 7)".

**W-m2 (Minor, scope of the ternary-cubic statement).** Line 13: "every ternary cubic in this family has exact order 4" should read "for every real cubic `P` with irrational leading coefficient, the real number `X₃(P)` has exact normality order 4". The word "ternary cubic" could be read as a cubic with coefficients in `ℤ[1/3]`. Normality order depends only on `δ = {6α}` and is independent of lower coefficients, as the note proves.

**W-m3 (Moderate, priority; leads from two standard searches, not verified in detail).**
- The identification of this family with prior art is correct for Adamczewski–Konieczny (Prop. 12.3 and Theorem A) and Weyl.
- Additional prior art worth checking before any priority claim:
  - for `d = 1`, the Sturmian/Beatty-word literature (Morse–Hedlund), which already gives exact binary pair and higher frequencies;
  - Hofer–Ramaré and Mukhopadhyay–Ramaré–Viswanadham on `β⌊αp(n)⌋`, and Madritsch–Tichy (arXiv 2509.19810) on generalized-polynomial binary sequences and their discrepancy, cited by the search result as nearest to `⌊b·αn^d⌋`;
  - Davenport–Erdős (1952) is the concatenation construction, a different object, but the same Weyl machinery.
- The note's own wording ("provisional") is right. The if-and-only-if divisibility criterion and the exact ternary-cubic order 4 may still be new. A targeted literature check of Madritsch–Tichy and Hofer–Ramaré is the cheap step.
*Fix.* Add the three references with "to be checked for overlap" to §6.

**W-m4 (Minor, algorithm completeness).** The §4 polytope algorithm (triangulating a polytope by coning from one vertex, with a common interval for the sign pattern) is argued in detail but exercised by the verifier only on four instances (`d ≤ 3`) and their exact frequencies. The independent simulation I ran matches the first-word frequency for `d = 3`. For `d ≥ 4` or `b ≥ 5` the algorithm is untested beyond the rank-one shortcut. The note says exhaustive enumeration is expensive; adding one `d = 4` instance would test the geometry in a dimension where vertices are not simplicial.

## 5. Evidence labels

| Item | Label in note | My assessment |
|---|---|---|
| A: carry-run recovery, wrap-start bound, three obstructions, packet theorem, two series, transfer bounds | **Paper proof** | Agree. Each derivation re-checked; numerical agreement as above. |
| A: AC-03 | **Kernel-verified** (registry status `lean`) | Agree. |
| A: ln 2 simple normality, strict frequency interval | **Open** | Agree. |
| A: Bertrand | **External input** | Agree (see A-m7). |
| B: Stoneham cores `T₁`, `U₁` | **Lean-supported paper proof** | Agree. The Lean-supported part is the radix-`b` normality of `α(b, p)` and affine invariance. |
| B: `R₁` binary normality | **Lean-supported paper proof** | **Over-labelled** (B-M1). |
| B: Theorem 2 seam criterion | default **Paper proof** | **Should be Conditional** (B-M2). |
| B: Theorems 1, 3, 4, grammar, exclusions | **Paper proof** | Agree. |
| B: prime number theorem use | **External input** | Agree. |
| B: carry balance of the partition | **Open** | Agree. |
| C: all theorems | **Paper proof** | Agree. |
| C: GF-290 theta check | **Finite certificate** plus GF-290 (`paper`) | Agree. |
| C: Lean statements | proposals | Agree. |
| W: divisibility criterion, prime-power bound, ternary cubic, algorithm | **Paper proof** | Agree. Priority marked provisional. |
| W: four-instance table | **Finite certificate** | Agree. |

Across all four notes, finite digit statistics are treated as measurements. The AGENTS.md line "state that cross-model review is not independent human peer review" is present in all four notes.

## 6. Suggested drop-in edits, in priority order

1. `w1-arithmetic-balance-sol.md:128,132` — restore the `math` fence (A-M1).
2. `w1-finite-family-sol.md:28` — relabel the radix-2 normality step of `R₁` (B-M1).
3. `w1-finite-family-sol.md:68` — retitle Theorem 2 as Conditional, drop "sharp" (B-M2).
4. `w1-wildcard-sol.md:13` and `:112` — wording of the ternary-cubic statement and the non-sharpness note (W-m1, W-m2).
5. `w1-wildcard-sol.md` §6 — add the three priority leads (W-m3).
6. `phase44_order_extension_sol.py` — resource-budget argument and `incomplete` status (C-m1).
7. Remaining minor wording items (A-m2 to A-m7, B-m3 to B-m6, C-m2 to C-m4, W-m4).

I did not edit any reviewed note or script.
