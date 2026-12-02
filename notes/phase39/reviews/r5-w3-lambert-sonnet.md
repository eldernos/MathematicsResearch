# Phase 39 Wave III adversarial referee report: W3-Lambert-Exploitation-Sol

R5-Sonnet (Claude Sonnet 5.5, high effort) reviewed `notes/phase39/w3-lambert-exploitation-sol.md` and `scripts/phase39_lambert_exploitation_sol.py` at base commit `e586826`. Neither file was edited. The review reads the note's proofs, replays the script, and re-derives each headline number with separate code written for this review (scratch files, not committed). Part of that separate code reuses the script's own helper modules, as flagged under "Independent checks".

**Cross-provider AI review is not independent human peer review.** Nothing below changes a benchmark status. The deductions keep the evidence labels the note gives them (Paper proof, Finite certificate, External input, Conditional, Open).

## Verdict

**Accept with repairs.** 0 Critical, 2 Moderate, 7 Minor.

All four requested probes survive. No proof step fails, no scale range is uncovered, and no rounding direction is wrong. The two Moderate findings concern the evidence chain around the headline results. The numbers themselves reproduce.

## Reproduction

`python -B scripts/phase39_lambert_exploitation_sol.py` exits 0 on Windows (Python 3.13.13) in about 85 s. It prints every quoted figure: `0.303438849652`, base 32 `w=(1, 2, 3, 4, 4)` with floor `33/112`, cost `<= 0.294317477143`, margin `0.000325380000`, TV `>= 0.000650760001`, the squarefree gap `0.000019180188607`, the mixed floors `0.000509922366`, `0.001275165032`, `0.004081947705`, `0.043303009819`, transitions `0.000001016049410`, the `10^g1` floor `0.000000328623259`, constant-word bound `0.534029485533`, recovery error `0.006497973595`, `D+` bounds `0.873994321739`, `0.815653691167`, `0.797102919214`, and the stretch 15 and 14 one-frequencies. The last line is `PASS: exact certificates and zero-float audit of 11 sources`.

## Independent checks performed

1. **Weights and floor.** For `w=(1,2,3,4,4)` the five cyclic tests `w_{i+1} <= 2 w_i` are `2<=2`, `3<=4`, `4<=6`, `4<=8` and the wraparound `1<=8`. All hold. I recomputed the free-end block cost over all 32 blocks by brute-force enumeration of borrow paths `t_0..t_5` with steps in `{-1,0,1}`, not by the script's two-state recursion. The mean cost over the 32 blocks divided by `S=14` is exactly `33/112`. The maximum block cost is 7, so the normalized maximum is exactly `1/2`. Also `33/112 = 0.2946428571...`, and the difference with `0.294317477143` is `0.000325380000...`, so the inequality `0.294317477143 < 33/112` holds with room. The TV bound is `margin/(max-min)` with min cost 0, which is `2 x margin`. The script's `assert 2*margin >= 0.000650760001` is therefore the correct form.
2. **Per-mark savings.** For every odd mark `U <= 31` and each of the five phases, the script's minimum-cost recursion agrees with brute-force enumeration of all `{-1,0,1}` digit strings summing to `U`, plus spot checks at 33, 45, 63, 81. There were 0 mismatches. A top position above `bit_length(U)` can only add cost, so the recursion's length is sufficient. The certified lower masses `retained_marks()` never exceed a separate floating-point Euler-product convolution of the mark law through primes up to 20,000 (maximum violation 0). Certified and floating-point masses agree to about 3 significant digits (mark 3: `0.127035` against `0.127156`). The floating-point weighted cost for this weight vector is `0.29360`, against the certified `0.29432`, and `0.30273` against the certified `0.30344` unweighted. The certificate is sound and conservative. Rounding directions are right everywhere: floor division for masses, an upper bound on the NAF mean, lower rounding for margins, and upward rounding for costs.
3. **Block-floor lemma.** For `w` in `{(1,2,3,4,4),(1,1,2,2,2),(1,2,3,5,5)}`, 9,000 random integers show the global minimum weighted signed cost never falls below the sum of free-end block costs. This tests the integer inequality of §1 and Wave I §1.1.
4. **Search neighbourhood.** Of the 2,221 admissible length-5 vectors with entries at most 6, exactly three have positive certified margin: `(1,2,3,4,4)` with `3.25e-4`, `(1,2,3,5,5)` with `1.68e-4`, and `(1,2,3,6,6)` with `9.95e-5`. The winner is not an isolated artefact. For base 16 no vector in the grid has positive margin (best `-0.004686`).
5. **Squarefree arc lemma.** I re-derived the lift argument (below) and ran a randomized test of the multiscale lemma on 1,500 random periodic orbits (period 5 to 15, chain lengths `J=2..6`) over all arcs, including wrapping arcs. It had 0 violations. Weakening the lemma (dropping `eta`, or doubling `B_s`) produces 102 and 47 violations, so the test detects errors.
6. **Constants.** `D_T` closed form, `D_21, D_22, D_24, D_25, D_42, D_43` all agree with the note, and each bound lies strictly between the quoted pair. `17*43303009819/(42619*10^12) + (1-2^{-31})/2^{19} = 1.91801886076e-5 > 19180188607/10^15`. The gap `1.918...e-5` is exactly `19.81` times `968/10^9`.
7. **Pile credit removed.** With `packed_piles` replaced by 0, every printed digit of `radix_bounds()` and `ordinary_bounds()` is unchanged.
8. **Dynamic zero-float guard.** I replayed the whole script with every `/` and `**` in the script and all imported local modules wrapped to flag a `float` or `complex` result. There were 559,442 true divisions and 1,748,610 powers, with 0 float or complex results.

## Probe 1: base 32 and completion of every `2^l`, `l >= 5`

**Verified.**

- Cyclic weights, the floor `33/112`, the maximum `1/2` and the inequality against `33/112` are as stated.
- **Marks.** Positive sources have mark `odd(tau(m))` with 2-adic weight `1/2`. Negative sources `m=2^a r` with `a>=2` have mark `odd(a-1) odd(tau(r))` with weight `2^{-a-1}`. The coefficient `c_m=(1-a)tau(r)` is correct: odd divisors minus even divisors of `m`. The mark 3 alternatives `1+2` and `-1+4` are covered by the full-path recursion. `5,7,9,11,13,15` and every other odd mark up to 81 are covered.
- **Rounding.** The `1-1/1992` square exclusion is valid: the sum of `p^{-2}` over primes `p>997` is at most `sum_{odd n>=999} n^{-2} <= 1/1996 < 1/1992`. Negative sources are cut at `a<=24`; dropping `a>24` loses lower mass only, which is conservative. Marks above 81 are dropped, which is also conservative because every retained mark has non-negative saving (`assert cost <= baseline`).
- **Saving scale.** The factor `1/(3 S)` in `raw - saving/(3 S)` and the pile term `ell * s_min / S` are dimensionally consistent: units per column equals block cost divided by `S`.
- **Phase uniformity.** For `ell=5` the base 32 conclusion rests on the one-source phase law, with its fixed-valuation reduction including the prime 5, in Wave I §1.2. For a source with `5 | m`, `3m` is zero mod 5 and uniformity comes entirely from the spread of `v_2(tau)` modulo 5 (`z^{omega}` twists), not from `m mod 5`. The Halász argument handles this by fixing valuations at the divisors of `ell`. I found no gap, but this is the single external input behind a margin of `3.25e-4`. It is disclosed in the note's External input paragraph.
- **Does base 32 depend on the packing?** No. The pile term is `<= 2^{-479}`, about `10^{-144}`. The printed margin and TV are identical with it removed. The base 32 result stands on the weighted NAF cost with mark savings alone, as §1.1 says.
- **Pile arithmetic.** For K=88, r=4 and weights `(1,2,3,4,4)`: `min_i min(2 w_i, 4 w_i - w_{i+2})` is 1 (at `i=0`), so the saving is positive at every phase, as claimed. The same holds for `(1,1,2,2)`.

**Completion of `l >= 5`.** No superadditivity or splitting is needed, and none is used. Each `l` has its own floor against the certified cost.

- `l=5` (this note).
- `l=6,7` (Wave I `w1-signed-lambert-sol.md`). This note's own certificate also clears them: weights `(1,1,2,2,2,2)` have floor `0.30625`, cost `<= 0.299179` and margin `0.00707`; weights `(1,1,2,2,2,2,2)` have floor `0.309896`, cost `<= 0.299889` and margin `0.01001`.
- `l>=8` (Phase 38 `GF-209`). Unweighted floors computed exactly are `kappa(8)=0.305664`, `kappa(9)=0.308594`, and they rise to `0.327778` at `l=40`. All exceed both the old bound `0.303977546` and the new `0.303438849652`. The unweighted floors at `l=5,6,7` are `0.2875, 0.296875, 0.301339`, so the weights are needed exactly for `l=5,6,7`.

There is no gap. See M1 for the presentation repair.

## Probe 2: critical squarefree `E*(2)`

I re-derived the argument from the definitions rather than from the note's summary. `D^+` is the limit superior of the extreme discrepancy over half-open intervals of `[0,1)` with absolute difference. A half-open interval and its circle complement are both half-open circle arcs, so `D_N <= sup` over circle arcs of `(count/N - length)`. The note controls exactly that, uniformly in the prefix.

- **Lift step.** Let `I` have length `l<1/4` with `J` consecutive orbit hits and let `v_i` be lifts in one real interval of length `l`. Then `2v_i - v_{i+1}` lies in one open interval of length `3l<1`, so it has a single integer value `A`. This holds for a wrapping arc because the real lift has no seam. Then `v_i - A = 2^i (v_0 - A)`, `|v_0 - A| <= l/(2^{J-1}-1)`, and every point of the lifted interval is within `l/eta` of `A`, with `eta = 1-2^{1-J}`. The fixed point `v_0=A` is included. Hence the circle norm of every point of `I` is `<= l/eta`, strictly below `2^{-s}` when `l < eta 2^{-s}`.
- **Excluded fraction.** A phase of circle norm below `2^{-s}` has `s` leading zeros or `s` leading ones, so it starts a constant `s`-window. Every point with a mixed `s`-window therefore lies outside `I`. Either a prefix contains a `J`-chain in `I`, giving excluded fraction at least the mixed `s`-frequency, or it contains none, giving at least `1/J - 1/n` from `floor(n/J)` disjoint blocks. This dichotomy is prefix-wise, so `limsup` and arc suprema do not need to commute.
- **Scale ranges, all covered.**
  - The bands `[eta 2^{-s-1}, eta 2^{-s})`, `s>=2`, tile `(0, eta/4)`.
  - Arcs of length at least `eta/4` have gap at least their length.
  - The cutoff `s*` (here 20) handles all smaller arcs with one fixed scale, so the `o(1)` is uniform.
  - For `s<=H` the run argument gives the ratio `(s-1)/(H-1)`; for `s>=H` mixed `H`-windows imply mixed `s`-windows.
  - There is no uncovered range. This closes the `A-C3` failure mode of `R1-Sol` in `W1-A-Sonnet`: the `1/8 < l < 1/4` range, the `s>H` range and the wrapping arcs.
- **Run ratio.** A run of length `m` contributes `min(m, s-1)` mixed starts at scale `s`, and `min(m,s-1)/min(m,H-1) >= (s-1)/(H-1)` for `s<=H` (cases `m<=s-1`, `s-1<m<H-1`, `m>=H-1`). Prefix-end runs cost `O(s)` and `O(H)` starts.
- **Closed form.** The band bound at `H = 42620` is `gap(s) = delta (s-1)/(H-1) + eta 2^{-s-1}`. Successive differences are `delta/(H-1) - eta 2^{-s-2}`, negative for `s<=17` and positive for `s>=18`, so the minimum is at 18 with value `1.918018860759e-5`. The note's rational bound is correct and above `19180188607/10^15`. The script's `multiscale_gap` agrees and its `break` condition is valid because `B_s` is nondecreasing.
- **Mixed-word mechanics.** The all-one and all-zero cases of the carry telescope are right: `S_v = sum d + 2c_0 + sum_{i=1}^{v-1} c_i - c_v >= v - M` in both, using that a zero outgoing carry would empty the guard. Cauchy–Schwarz on the positive part of the score is valid. The windows `H = v + 120` match the code (`7960 -> 8080`, `42500 -> 42620`).
- **Transition and `10^g1`.** Each transition lies in at most `H-1` windows, so transitions `>= delta/(H-1) = 1.016049410e-6` and each direction `>= 5.08024705e-7`. Long zero runs of length `>= 2^22` contribute at least `2^22 - H + 1` copies of `0^H` each, so the subtraction `0.534029485533/(2^22 - 1217576 + 1)` is valid. The result is `3.286232596e-7`, as printed.
- **Carry recovery.** The decomposition `err <= 1[tail >= 2^{-H}] + 1[0^H] + E[tail]`, using `err <= floor(tail) + 1` when `err >= 1`, gives `2^{-W} + 2^{H-W} + f_{0^H}^+`. With `W = H + 32` the first two terms sum to less than `2^{-31}`, as the script adds. The parameters recompute: `426 * 236176 + 120 + 32 = 100611128`. Monotonicity in `W` for the former width is correct, since the integer-crossing event shrinks as the truncated tail shrinks.

## Probe 3: ordinary `E(4)`, `E(8)`, `E(16)`

- **Occupancy to discrepancy.** I re-derived `S_G >= O_G - rho + L_k` from the completed-hit count `f_1 + S_G`, the identity `mean(d)+mean(c) = rho`, and `I_j <= [c_j>0 and d_{j+1}=0]`. The carry inequality `c_j - I_j >= floor(B_{j+1}/3)` is correct in all three cases (`t=0`, `t=1`, `t>=2`). The script's surrogate check is a valid proxy, though the grid is finite. The radial ratio `(min(r,G-1)+1)/(G-1)` holds in all run cases. The recomputed transitions `(O_G - C/k)/(G-1)` match the printed values.
- **Periodic exclusions.** The closed form `max_a (a/T - (2^{a-1}-1)/(2^T-1))` agrees with the script's brute force. `D_T` is increasing for `T>=4` through `T=199`, so the brackets `(42,43)`, `(24,25)`, `(21,22)` are the first crossings.
- **Union occupancy.** The selection by `r_a(t) <= r_0`, the intensity interval for the omitted mass, the escape charge by linearity of expectation, and the square exceptions above `P=2^16` charged with `1/(2k(P-1))` are consistent between note and code. I did not independently rederive the Wave I CDF recurrence.
- **Credit.** See M2.

## Findings

### Critical

None.

### Moderate

- **M1 — The completion of every `2^l`, `l>=5` is stated by reference, not replayed, and its other inputs are not yet cross-reviewed.** The abstract says "with Wave I, this covers every `2^l` for `l>=5`". The script certifies only `l=5` (and the failing `l=4`). Bases 64 and 128 come from `w1-signed-lambert-sol.md`, which has no recorded cross-provider review in `notes/phase39/reviews/` at this commit. `l>=8` comes from `GF-209`. `docs/benchmarks/progress.md` still lists "ordinary `E_+(8)` in bases `2^l` (`2<=l<=7`)" as open. The conclusion is correct: my checks above certify `l=6,7` with this note's own machinery and confirm `kappa(l)` for `8<=l<=40`. **Repair.** Add to the replay a three-line table: `l=5` margin, `l=6` weights `(1,1,2,2,2,2)` and `l=7` weights `(1,1,2,2,2,2,2)` with their margins (`0.00707`, `0.01001` here), and `kappa(8)=0.30566...` exceeding `0.303438849652`. State coverage as `l=5` (this note), `l=6,7` (replayed here and in Wave I), `l>=8` (`GF-209`, unweighted). Register nothing until the Wave I base-64/128 note is itself reviewed.
- **M2 — The pile credit sits in the certified chain of every `E(2^k)` bound and in the base 32 margin, but changes no printed digit.** Code comment: "Floor solely from this wave's arithmetic and the independent pile credit". `ordinary.discrepancy` adds the credit to `O_G`, and `radix_bounds` adds the pile term to the margin. The credit is at most `2^{-170}`, `2^{-191}`, `2^{-207}` and `2^{-479}`. I verified every printed number is identical with the credit set to 0. The note says "almost all" of the improvement comes from the occupancy comparison; it is all of it. §1.1 then asserts several sub-claims by cross-reference only: the union of valuation and sign classes inheriting the 99/100 strip comparison, convexity of the positive part for the mean edge charge, and the `K=88` CRT exponent `0.966<1`. These are plausible but unproved here, and they are not needed. **Repair.** Compute and state the headline bounds with credit 0, and move §1.1 and the carry-credit paragraph to a remark labelled Paper proof, not used in any headline. If it stays on the critical path, give the sub-claims explicit proofs.

### Minor

- **m1 — "First nine odd primes through 23" is wrong.** With `split=9` the grouped primes are `3,5,7,11,13,17,19,23,29`, so the range ends at 29. The script's `assert sieve_primes(23)[-1] == 23` is vacuous and does not check the claim. The comment "exponent_cap for primes below 30" is consistent with 29. **Repair.** Say "first nine odd primes through 29" and assert `split == 9` against the actual prime list.
- **m2 — Stale base commit.** The note header says "Base commit `7d9607c`"; the reviewed tree is `e586826`, whose parent `745f33e` descends from `7d9607c`. **Repair.** Name the commit the work was authored against.
- **m3 — The zero-float audit does not cover true division or negative powers in imported modules.** It scans literals and constructor calls everywhere, but only forbids `/` and negative `**` in the new script. The 11 audited sources contain about 190 `/` nodes. §4 states its scope accurately, but "exact certificate" is a stronger claim. The instrumented replay found no float or complex result in about 2.3 million operations. **Repair.** Add a runtime guard like the one used here, or restrict the claim to what the AST audit proves.
- **m4 — The guard and overflow constants are quoted but not asserted.** "Void upper bound `0.000012807562`" for `(G,b,q,r)=(120,53,36,8)` is not asserted in the script. I recomputed it: `1.280756115852e-5`, rounded up to `0.000012807562`. The cap overflows (`M=40` `0.004234744584`, `M=48` `0.000920643530`) are used silently. **Repair.** Assert or print them.
- **m5 — The Open paragraph is ambiguous and omits the new `E(16)` result.** "Binary simple normality of ordinary `E_+(2^15)` and squarefree `E_+^*(2^14)` remain open" should read "simple nonnormality", since that is the live question given the Wave I thresholds. The note leaves `D^+(E(8);2)<0.80` open (correct, `0.815653691167`) but never states that `D^+(E(16);2)=0.797102919214 < 0.80`, which the script asserts. **Repair.** State it and label it Paper proof plus Finite certificate.
- **m6 — The finite arc and run checks are small proxies.** `check_arc_and_runs` tests odd moduli 31, 63, 127 with chains up to 6 and binary words of length at most 8, not `J=32`. The note's "checks the lift inequality" overstates what the loop tests. The multiscale lemma itself is proved in the note and I confirmed it by a separate randomized test, but the script contains no check at the used parameters. **Repair.** Say "illustrates", or add a periodic-orbit test like the one described above.
- **m7 — The periodic-orbit phrasing needs a scope sentence.** `D_T` is not monotone for small `T` (`D_1=1`, `D_2=2/3`, `D_3=4/7`, `D_4=0.55`), and the script's loop starts at `T=2`. The note's statement is correct only for the single quoted `T`: "excludes discrepancy as large as that of `1/(2^T-1)`" means `D^+` is below `D_T` there. If it is meant to exclude every period `>=T`, add monotonicity for `T>=4` (checked through 199 here, not proved).

## What survives, and scope

- Base 32 simple nonnormality of ordinary `E_+(8)`: **Paper proof** with **Finite certificate**, resting on the **External input** (Halász phase law) at margin `3.25e-4`. It is independent of the pile packing.
- Completion of every `2^l`, `l>=5`: correct, with the bookkeeping of M1.
- Squarefree gap `1 - D^+ >= 0.000019180188607`, mixed floors, transition and `10^g1` floors, carry-truncation bound: **Paper proof** with **Finite certificate**; the scale ranges, wrapping arcs, fixed points and seams are covered.
- `E(4), E(8), E(16)` discrepancy bounds: **Finite certificate** within the stated parametrized comparisons; independent of the pile credit.
- Stretch 15 and 14 one-frequencies and the base 16 shortfall: finite measurements of upper bounds only; they decide nothing. The Conditional carry-credit thresholds `0.060930591417` and `0.046733671893` are correctly labeled.

Finite digit statistics enter no bound. Cross-provider AI review is not independent human peer review.
