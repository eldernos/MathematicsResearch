# Phase 40 R2-Sonnet: cross-provider adversarial review of W1-C-Astra, W1-A-Astra, W1-B-Sol, W1-J-Astra

Review ID `phase40-r2-astra-lambert-euler-sonnet`. Base commit `2fe1bd4f1cfafc179f3aa25839b99ef147f68d3a`. Reviewer: Claude Sonnet 5.5. No reviewed file was edited.

**Cross-provider AI review is not independent human peer review.** Nothing below upgrades any evidence label. The external inputs (Halász phase law, Phase 39 factorial comparison, Mertens, Matomäki–Radziwiłł, Serre, Kozachinskiy–Shen) were audited for logical use only, not re-proved.

## Verdicts

| Deliverable | Verdict | Critical | Moderate | Minor |
|---|---|---:|---:|---:|
| W1-C-Astra (signed Lambert, base-16 `E_+(8)`) | **accept with repairs** | 0 | 3 | 5 |
| W1-A-Astra (critical squarefree, `D^+ <= 0.998693979`, `W = 746,060`) | **accept with repairs** | 0 | 2 | 4 |
| W1-B-Sol (ordinary Lambert) | **accept with repairs (minor only)** | 0 | 0 | 4 |
| W1-J-Astra (Euler/modular) | **accept with repairs** | 0 | 2 | 3 |

No finding falsifies a headline number or a deduction. Every headline claim reproduced independently. Each repair concerns presentation, an unstated scope or an unreplayed claim.

## 1. Replay and zero-float evidence

- `python -B` on Windows (Python 3.13.13): all four scripts exit 0. Stdout matches every number in the notes, including `PASS`.
- `python3 -B` on Hail (Python 3.14.4): all four exit 0 in 0.4–2.2 s, with stdout byte-identical to Windows after stripping CR.
- Independent runtime zero-float harness (a reviewer script, not in the repository; available on request). It rewrites each script's AST so that every `BinOp`, `UnaryOp`, `Call`, `Subscript` and `AugAssign` result is type-checked, and it also profiles every Python-level function return, so floats leaking through `fractions`, `functools` and the like are caught. Checked counts: signed 29.1M expressions and 62.1M returns; critical 2.9M and 13.4M; ordinary 4.0M and 23.6M; Euler 15.1M and 33.4M.
  - **No float or complex value is produced by any script computation.**
  - Two classes of hit are harness artefacts. (i) `importlib` `path_stats` mtimes. (ii) `ast.iter_fields` tuples carrying the float literals `0.25`, `2j` and `0.5` inside the scripts' own audit rejection-test snippets (ordinary script 4 hits, Euler script 1).
  - Limitation: C-level return values (`math.*`, builtins called internally by the standard library) and temporaries inside helpers are not observable, and nothing was patched into `fractions`.

## 2. W1-C-Astra: `notes/phase40/w1-signed-lambert-astra.md`, `scripts/phase40_signed_lambert_astra.py`

### Independent reconstruction

1. **Coefficients and signs.** `c_m = (1-a) tau(r)`, with sign `+` at `a=0`, `0` at `a=1` and `-` at `a>=2`, densities 1/2 and 1/4. The squarefree coefficients `2^omega(r)`, `0` and `-2^(1+omega(r))` also check by hand.
2. **Carry/borrow chain.** I re-derived `d_i = b_i + t_i - 2 t_{i+1}`, `t_i in {0,1}`, from `S_i - O_i in {0, -2^i}`. A random test of 20,000 normalized expansions confirmed the chain lemma.
3. **Floor `33/16`, brute force without DP.** I enumerated all 16 hex digits × all 32 chains `t_0..t_4 in {0,1}^5` × all signed digits with `|d_i|<=1`. The profile is `[0,2,1,3,2,4,3,2,1,3,2,4,3,2,1,0]`, sum 33, mean `33/16`, range 4. This exactly matches the script's DP.
4. **Reduction inequality, tested on random data.** Over 20,000 random signed multisets of 1–6 hex blocks, `sum_blocks g <= cost(multiset) + 1` always held (maximum slack `0`). Swapping the `+`/`-` price roles makes it fail immediately, so the orientation `(p,m,h)=((2,1,2,1),(1,2,4,2),-1)`, the sign of `h` and the `+`↔`p` convention in the note are all validated.
5. **Certified cost bound, independent code.** I rebuilt `B` in 70-digit `Decimal` arithmetic directly from the note's prose (primes ≤ 4095, `e<32`, odd marks ≤ 729, a=0 and 2≤a≤40, upper first moment with the `1+3/p^2` tail, residual at mean price). I got `cost per hex digit = 2.026393744959...`, which rounds up to the certified `2.026393745`, and `TV >= 0.0090265637602...`. The script's exact fraction is `0.00902656376023182...`, so rounding is outward everywhere.
6. **Tail inequalities, re-derived by hand.** I re-derived the Chernoff/`I(t)` bounds, including the `t/(j+1)`-ratio remainder and the direction `1/sum_{j<46} x^j/j! >= e^{-x}`. I also re-derived the CDF-upper/lower roles in `failed = bad + F_0^+ + 1 - F_R^-`. The one-source displacement CDFs `F_r(32)` from `cdf()` bracket a Monte Carlo of the Poisson–Dirichlet(1) stick-breaking law, within 4×10^-4 Monte Carlo noise.
7. **Symmetric weight-cone theorem.** Over all integer rays in the cone, with entries up to 14, 14 and 12 for widths 2, 3 and 4, the maximum symmetric margins are `-0.0528851`, `-0.0386621` and `-0.0041263`. These match the note, with the same maximisers `(1,1)`, `(1,2,3)` and `(1,1,2,2)`. The convexity argument is valid: on each chamber the floor is linear and the cost is concave. I additionally tested 46,950 `(w,h)` pairs with endpoint potential `h` from −12 to 12, and `floor_h <= floor_0` in every case.
8. **Stretch 1/2 asymmetric obstruction.** All identities are exact: `152/251` gives rates `64/251` and `26/251`, the common-mark term equals `251/128 F`, and the total is `263/128 F` (squarefree `17/8 F`). Both exceed `F/k` at `k=1,2` (e.g. `263/256 > 1`).
9. **Two-tag floor inequality (§4), randomised.** `floor(G+z) <= 4 sum_{i<i'} x_i x_{i'} + 2z` for `x_i <= 1/2`: 2×10^6 random trials, no violation. Hand case analysis agrees.
10. **Cross-source adjacent/same-column covering (§3).** The mod-6 covering over `d in [0, 2u]` with `u=1024` is replayed correctly by the script (lines 303–311).
11. **Binary bounds.** The embedded Phase 39 selector inputs `508445581794` and `508107154440` match `scripts/phase39_lambert_exploitation_sol.py:241`. The new bounds `0.507339998` and `0.507627021` reproduce and stay above `1/2`, so no binary milestone is claimed.

### Findings

- **M-C1 (Moderate): residual-mass step is asserted by "linearity".** Note lines 39–41 and 48; script lines 49–66 and 84–94. The residual (marks > 729, valuations ≥ 32, a > 40, large-prime squares) is charged at the *mean* price `R_sigma * mean(price)`. That is valid only if the phase law holds for the first moment of the whole residual. For the infinitely many residual mark classes this needs a truncation lemma: finitely many classes with exact phase equidistribution, plus a tail `> T` charged at the maximum price with first moment `eps(T) -> 0`. Repair: write that lemma, with explicit `T` and `eps(T)`. There is ample room: the conservative moment factor `tail_den/(tail_den-3)` alone contributes about `1e-3` per hex digit, against a margin of `0.0361`.
- **M-C2 (Moderate): scope of the §2 impossibility theorem.** Note line 9 says "best symmetric floor", and §2 is silent on endpoint potentials `h`; `symmetric()` (lines 169–192) uses `h = 0` only. My finite check (item 7) shows `h` cannot help, but that is not in the note. Repair: state "symmetric prices, `h=0`" in §0 and §2, and add either a one-line proof (complement/reversal symmetry) or the finite check.
- **M-C3 (Moderate): §3 (lines 71–79) is not replayable and is highly compressed.** It is labelled "Paper proof". Only the covering and two exponent inequalities are replayed. Everything else (nominal CRT comparison at fixed marks, Chernoff degree 32, overlap second moment, Cauchy–Schwarz, `O(1/P)` spoiled-pair accounting) has no certificate and no stated lemma. The tags require a valuation at 3 of order `mark - 1 ≈ 2^2089`, i.e. `m >= 3^(2^2089)`. This is legitimate in the `N -> infinity` limit but should be said, since the density is positive but any rate is vacuous. §3 does not feed the headline theorem. Repair: either downgrade to "Paper proof (sketch)" or split into numbered lemmas with exact hypotheses.
- **m-C1 (Minor):** "total variation distance" is undefined. The proof uses `|E_P f - E_U f| <= (max f - min f) * max_A |P(A) - U(A)|`. State `TV = max_A`.
- **m-C2 (Minor): finite-N caution.** At `N = 6×10^5` bits the actual hex distribution of `E_+(8)` is far from uniform (sup-TV `0.364`, mean `g = 1.536`, digits 0 and 8 each at about `3.2/16`). Empirical source cost per hex digit is `2.096` (phases uneven), against the certified asymptotic `2.026`. With empirical marks and phase-averaged cost it is `2.0249 < 2.0264` at `M=4×10^5` (the mark law matches the Euler product: positive-class `E[U]` `0.7002` vs `0.7014`). Positive-source phases converge quickly (max deviation `6×10^-4` at `2^21`); negative-source phases are still `8.6%` off at `2^21`, decaying slowly. So the theorem is purely asymptotic and not falsifiable or confirmable at feasible `N`, and the TV bound `0.009` is evidently far from sharp. A sentence to that effect would pre-empt naive empirical objections.
- **m-C3 (Minor):** `binary()` hard-codes `right` and `old` per `k`. Add a provenance comment or assertion against the Phase 39 script.
- **m-C4 (Minor):** `chernoff()` uses 46 exponential terms (conservative, correct), and `cdf()` has no docstring on the left/right-sum direction that justifies `low <= true <= high`. Add one.
- **m-C5 (Minor):** the audit forbids literal `x**-k` but not a variable negative exponent, which would yield a float. The harness shows none occurs. Add a runtime `assert exponent >= 0` or forbid `**` on non-`Fraction` operands.

**Outward rounding and the Halász/odd-mark/tail chain.** I found no wrong direction: lower masses floor, moment ceil, `ceil_div` for `moment` and `missing`, `endpoint(..., upper)`. The Halász phase law is used only through "equal mass on four phases per fixed sign and mark", exactly as the code does; the tail enters only through `missing`. The scripts are consistent with the note.

**Verdict W1-C-Astra: accept with repairs** (M-C1 to M-C3 before the result is cited as a kernel-quality chain).

## 3. W1-A-Astra: `notes/phase40/w1-critical-squarefree-astra.md`, `scripts/phase40_critical_squarefree_astra.py`

### Independent reconstruction

1. **Arrival convention.** `A_j = #{m>=1 : m - omega(m) = j}` over all positive integers with `omega(1)=0` (`m=1` lands at `j=1`) is correct: the three sums `sum mu^2(n)/(2^n-1)`, `sum 2^(omega(m)-m)` and `sum A_j 2^-j` agree to `2^-588` at truncation 600. It matches the registry `GF.toml:3255`. The telescope `sum d = S + c_end - 2c_start - sum c_int` was verified on 2,000 random raw sequences.
2. **Constant-word inequality.** `S + c_{j+v} >= v` for the all-ones and the all-zero-nonvoid-guard cases. Both derivations hold: in the all-zero case a zero carry cascades zero raw entries through the guard.
3. **Mixed-word arithmetic.** `P(mixed) >= (C_* - 1)/38 - u_G` follows from `E[clipped * 1_nonmixed] <= E c + 38 P(void)` and `E c <= 1`.
4. **Gap family.** `1 <= g < 20,000` gives `delta_H/(2(H-1)) - 1/20001`.
5. **Lower carry mean.** `kappa >= C_*/(v+1)` follows from `(v-S)_+ <= zeros + c_{j+v}`.
6. **Polynomial majorants, independent Lagrange evaluation in `Fraction`.** `p(z) <= h(z)` for all integers in `[-441, 200000)`, and the quartic is negative and decreasing beyond. `p >= 1_{z>=-57}` for all integers in `[-5329, 300000)`. The scripts' forward-difference tail argument is valid by Newton's formula.
7. **Poisson ledger, independent direct summation (80-digit `Decimal`).** `E p(Pois(441)-441) = 0.15636045855804700...`, matching the Newton-basis ledger. Then `C_* = 3.13169742520...`, `u_G = 0.000128719744...`, `delta_H = 0.05596858092`, `M(p) = 0.9581986476571` at `lambda=5329`, `M(p)^140 = 0.00253383`, `140(2^-16 + 2^-17) = 0.00320435`, and total `0.005738175868`, which rounds up to `0.005738176`. All printed values reproduce. `W = 140 × 5329 = 746,060` and `100,611,128/746,060 = 134.9`. Phase 39's `0.006497973595` at `100,611,128` is correctly improved (`notes/phase40/s0-audit-sonnet.md:73`).
8. **Discrepancy lift, line by line.** The `1/32` no-chain bound, the `xi = 1 - 2^-31` chain lemma (re-derived: `2u_i - u_{i+1}` constant, `|u_0 - a'| <= l/(2^31 - 1)`), `B_s = (s-1) delta_H/(H-1)` (concavity of `min(u, s-1)`), and the minimising band `s = 12` all check. `1 - D^+ >= min(...) = 0.001306021`. The note's `0.998693979` is exactly `1 - 0.001306021`, with the floor decimal rounding correctly outward.
9. **Countermodel (§5).** Verified for `h = 3..19` by the script and independently by the telescope.
10. **Residue tolerance.** The width-8 value `0.013082383` and the thresholds `135/256` check. The alternating `exp(-1)` partial sum ending in a negative term gives a valid lower mass.

**"Zero independence assumed?" Confirmed.** All dependence among omitted primes is handled by (i) linearity of expectation for the one-source displacement `|T - t|` (a first-moment/crossing count, §1 second estimate, no independence), and (ii) the CRT-based factorial comparison, whose Poisson reference is a model that only the reference expectations factor through. The 140-bin product in §3 uses exactly the comparison theorem, not independence of the arithmetic bins. **Rounding is outward at every step** (floor for lower bounds, ceil for upper bounds, `upper_decimal`/`lower_decimal` correct).

### Findings

- **M-A1 (Moderate): `D^+` and "extreme discrepancy" are not defined in the note** (lines 17, 82–85), and the script prints `1 - D^+` but never asserts `D^+ <= 0.998693979`, the carry-mean upper endpoint `0.999946185`, or the "135×" ratio. Repair: define `D^+ = limsup_N sup_{arcs I}(freq_N(I) - |I|)` (confirm the convention), and add three assertions to `mixed_and_gaps()`/`recovery()` (`1 - gap`, `1 - transition`, `100611128/746060`).
- **M-A2 (Moderate): the strip/slack budget is not itemised** (line 56, "widen the fixed central strip to absorb its losses into the displayed slack"). The script's visible slack is only `1.3×10^-10` for the recovery error, with `m = 140` bins. Repair: add an explicit `strip_loss` parameter with `assert 140 * strip_loss < slack`, or state the Gaussian-tail multiple used.
- **m-A1 (Minor):** the audit allow-list contains the undefined name `"target"` (`phase40_critical_squarefree_astra.py:15`) and the dotted strings `"ast.parse"`/`"ast.walk"` in `methods` (line 17) can never match an attribute name; the real handling is the `fn.value.id == "ast"` branch. Cosmetic, but the allow-list should be exact.
- **m-A2 (Minor):** `check_envelope` scans `[-lambda, 8*lambda)` and then uses Newton differences. State that `8*lambda > 0` and that the target is constant beyond `0`, which is what makes the tail argument valid.
- **m-A3 (Minor): regime caution.** The Poisson reference for nominal counts in a 441-column (resp. 5329-column) bin requires the displacement spread `sqrt(loglog N)` to dominate the bin width, i.e. `loglog N >> 2×10^5`. At feasible `N` the physical column counts are nearly deterministic (variance about `loglog N`, not `v`). So no finite-N sample can test `C_*`, `delta_H` or `epsilon_W`. Add this remark so the replay is not read as a finite-N validation.
- **m-A4 (Minor):** the first estimate of §1 (`(log(alpha/beta))^k` falling-factorial limit) is stated but not used by any numerical constant. Mark it as background.

**Verdict W1-A-Astra: accept with repairs.** The discrepancy improvement is real but small (`1 - D^+ >= 0.0013`). The headline "135× width reduction" is correct (`134.9×`).

## 4. W1-B-Sol: `notes/phase40/w1-ordinary-lambert-sol.md`, `scripts/phase40_ordinary_lambert_sol.py`

### Independent reconstruction

1. **Local identities.** The script's 3,024 checks reproduce.
2. **Packing constants, rewritten from the note's formulas** (mod-8 mark masses, Bonferroni sieve degree, retention `beta`, Markov success `s_ok`, first/second moment `A^2/(vB)`). All four reproduce:
   - `E(4)` immediate carry floor `4.369287299×10^-12`.
   - `L_G`: `1.957784645×10^-13` (`E(4)`), `8.201669×10^-15` (`E(8)`), `8.974903×10^-16` (`E(16)`).
   - The three `L_G` rows equal the printed `0.000000000000195778464`, `...008201669` and `...000897490`.
   - The `E(4)` immediate floor exceeds Phase 39's `3.245×10^-18` by a factor `1.35×10^6`.
3. **Discrepancy ceilings.** I rewrote the arc-test table and the infimum over expiry lengths from the note (plus 3000 random-length sanity checks). Ceilings `0.8739943216229515`, `0.8156499062713196`, `0.7970878988437038` match the printed values to 15 digits. `E(4)` improves GF-223 by only `1.2×10^-10`, `E(8)` by `3.8×10^-6` and `E(16)` by `1.5×10^-5`. No milestone (0.85, 0.80, 0.75) is reached, and the note labels them Open.
4. **Stationary witnesses.** The mixture-of-periodic-orbit excesses, recomputed independently, are `0.8645035255`, `0.8003484845`, `0.7769650511`, all above their targets, as stated. Carry-ceiling `0.645869080406` reproduces.
5. **Entropy criterion (§4.1).** The `H(D) - H(R)` inequality (`|·| <= H(c) <= 1 + rho`, by Gibbs against `2^{-v-1}`) and the `w(alpha m + 2 log2 w)` bound are correct. The converse (`w >= alpha - 1/m`) follows by splitting at `2^{-alpha m}`.
6. **§4.2 circulation decomposition.** Standard and correct as stated.

### Findings (all Minor)

- **m-B1:** the embedded Phase 38/39 numerators (`PHASE38`, `PHASE39`) have no provenance pointer in the script. Phase 39's `E(4)` and `E(8)` floors appear in `notes/phase39/w3-lambert-exploitation-sol.md:145-146`. Add comments with GF/BA-92 ids for the rest.
- **m-B2:** `ln` is upper-bounded by a 20-term odd series with explicit tail (`log_upper`). That is sound; add one line stating why the tail bound `z^41/(41(1 - z^2))` is valid.
- **m-B3:** the table in §1.3 gives bounds to 15–21 digits for quantities in the `1e-12`–`1e-16` range. Say plainly that they are certified lower bounds of a method that is nowhere near a milestone, so the "improvement by 10^6" is measured against an artificially small prior value.
- **m-B4:** §3 witnesses are for the listed constraint set only. The note says so; also say that they do not bear on the actual `E(4)`, `E(8)`, `E(16)` values.

**Verdict W1-B-Sol: accept with repairs (minor only).**

## 5. W1-J-Astra: `notes/phase40/w1-euler-modular-astra.md`, `scripts/phase40_euler_modular_astra.py`

### Independent reconstruction

1. **Exact binary frequencies for `D(E^3)(1/2)/d` (Theorem 4).** Direct computation of 2×10^6 bits with big-integer enclosure (tail 2^-512):

| d | ones/N | proved limit | difference |
|---|---:|---:|---:|
| 5 | 0.524482 | 21/40 = 0.525 | −5.2×10^-4 |
| 7 | 0.499304 | 1/2 | −7.0×10^-4 |
| 9 | 0.581191 | 7/12 = 0.58333 | −2.1×10^-3 |

   All are within the stated `O_d(1/sqrt N)` rate. At `d=7` the 2-bit words are `(0.2163, 0.2844, 0.2844, 0.2149)` against the proved `(3,4,4,3)/14 = (0.2143, 0.2857, 0.2857, 0.2143)`, and `0001` is at `2.0×10^-3`, decaying. By hand: cycle orbits at `d=5` (period 20, zero states `(2,1)`), `d=7` (42, `(3,3)`), `d=9` (18, `(6,3)`) and the frequencies `21/40`, `1/2`, `7/12` follow. The exact extreme discrepancies `1/4`, `1/7`, `1/2` check by exhaustive arc enumeration over the weights.
2. **Theorem 5 (`theta_3(1/b)^2/8`).** `sum_{m<=n} r_2(m) ≡ 4 (floor(sqrt n) + floor(sqrt(n/2))) (mod 8)` and the head formula `b^n + 4(...)` are correct (the script verifies 8,192 residues). The grids `{1,5}/8` (`b ≡ 1 mod 4`) and `{1,3,5,7}/8` (`b ≡ 3 mod 4`), discrepancy `1/2` and `1/4`, and non-simple-normality in every odd radix follow. Direct digit counts at `N = 3×10^4` confirm the grid structure qualitatively (e.g. `b=9`: digits 1 and 5 about `0.38` and `0.37`). The remaining mass comes from non-negligible tails, since the two-square density decays only like `1/sqrt(log n)`. Convergence is therefore too slow to confirm the limit numerically.
3. **Theorem 1 (simultaneous radices).** The supremum over `b >= 2` is correctly reduced to `b = 2` (`b^{L-h} <= 2^{L-h}` for `h > L`), and the exceptional set is independent of `b`.
4. **Proposition 2.** The Cauchy–Schwarz chain, the `H sum sF` replacement bound `T S sqrt(H)`, and the identity `s(pm) = epsilon_p s(m)` (including repeated factors) are correct.
5. **Theorem 3 / Corollary 3a (coefficient-edit barrier).** The block substitution `V' = P + ((U - P) mod Q)`, the correction `V' - U + sQ b^g`, and the padding are verified by 44,884 single-block exhaustive cases (`512 + 13122 + 31250`) and 154 block edits on real Euler and theta supports with whole-integer and frozen-coefficient checks.
6. **Pentagonal/absolute-tail enclosures.** `|a(n)| <= n+1 <= 4(n+1)` with guard `4(limit+3)`, and the derivative tail `4((s+1)^2 + 4(s+1) + 6)` (from `sum j^2 2^-j = 6`), are correct.
7. **Replay claims.** All `Finite certificate` counts (934, 1054 + 989 = 2043, incidence 29, mismatches 211/246/253, ones 2115/2084/2292) reproduce. The "Windows and Hail reproduced the same output" claim is confirmed (§1).
8. **Citation.** arXiv:2007.04290 exists and is Matomäki–Radziwiłł, *Multiplicative functions in short intervals II*, matching the note. I did not read the statement of Corollary 1.2(ii), but earlier review `notes/phase23/reviews/track-a12-review.md:57` records a check of that statement.

### Findings

- **M-J1 (Moderate): `E^24` and `theta_3^4` in Corollary 3a rest on Serre's Theorem 2(iv)** for positive lower density of the support of `Delta` (note lines 88). I did not verify the numbering or content of that clause against Serre (1985). Repair: quote the statement, or cite the non-vanishing density result for `tau(n)` explicitly.
- **M-J2 (Moderate): Theorem 4 limit statements are asymptotic with an `O(P/sqrt N)` class-weight error, shown to be about `1.3×10^-2` for `d=9`.** The note quotes `O_d(log(2N)/sqrt N)`. Both are `o(1)`, but the empirical gap of `2.1×10^-3` at `N = 2×10^6` suggests the displayed rate hides a sizable constant. Repair: state the constant (`P` times a small factor) and the transient for the first `O(log N)` places per gap.
- **m-J1 (Minor):** "Y_7 is simply normal" is correct, but the same theorem shows `Y_7` is not 2-normal. Add that explicitly to avoid over-reading.
- **m-J2 (Minor):** Theorem 5 at finite `N` shows a large deviation from the grid (e.g. `b=5` digits 1, 2, 4 total about `0.24` at `N = 3×10^4`). A remark that convergence follows `1/sqrt(log n)` (the two-square density) would prevent confusion.
- **m-J3 (Minor):** the note's §5 describes a Hail reproduction; give the Python version, as I observed 3.14.4 on Hail.

**Verdict W1-J-Astra: accept with repairs.**

## 6. Cross-cutting remarks

1. All four headline theorems are asymptotic at scales (`loglog N`, `(log N)^(-c)`, `1/sqrt(log n)`) that are numerically invisible, so the replays certify finite inequalities and exact limit cycles, not behaviour at any computable `N`. Empirical data at finite `N` neither supports nor contradicts the claims; the reduction chains that connect finite integers to the certificates did test out (§2 items 3, 4 and §3 items 1, 2).
2. The evidence labels are used correctly. The scripts' `Finite certificate` claims are exactly what the scripts compute, and no script result is presented as an actual digit frequency of a benchmark constant.
3. I did not review Lean declarations beyond confirming that `NormalityChecker/FrontierEscape.lean` exists, and I did not re-prove any Phase 38/39 external inputs.
4. Registry and benchmark status changes are not part of this review. Per `AGENTS.md`, benchmark statuses may change only on a registered result; the `E_+(8)` base-16 theorem and the `E*(2)` discrepancy bound need registry entries before any status edit.

**Cross-provider AI review is not independent human peer review.**
