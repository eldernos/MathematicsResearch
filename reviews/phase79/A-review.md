# Phase 79 · Package A review (Final test on initialized Pell rows)

**Reviewed revision.** Commit `10780b78ed686fcee7a03a8d8fafb668a096b137`. `git rev-parse HEAD` matched it before any edit. Reviewed files: `notes/phase79/Pell/README.md`, `check.py` (SHA-256 `aa687309…1fd5`) and `expected_output.txt` (SHA-256 `882c4570…dd1c`, LF, ASCII).

**Reviewer.** Claude Opus 5.5 (Anthropic), the Wave 2 cross-provider referee. This is a cross-model review, not independent human peer review.

**Sources reconstructed.** `AGENTS.md`; `docs/phase79-dispatch.md` §A; `notes/phase78/Pell/README.md` §§3–7 (GF-588, BA-310, sequence J, lifted variant); `notes/phase72/Quadratic.md` §2 (GF-576 signed reader); `notes/phase74/Results.md` §2 (GF-583); `notes/phase71/Projection.md` (GF-573); `notes/phase71/Pell/Controls.md` §§2–3.

**Method.** I re-derived every displayed inequality from the definitions in README §1 by hand. Where the README cites a numerical bound, I recomputed it with the crude bounds the README names, independently of the checker. I replayed the checker on Hail in both modes. I also wrote and ran a separate exact and 50-digit-decimal script on Hail over stdin. That script does not reuse `check.py` and is not part of the package. It checked:

* the §2 bounds on *h*, both jumps, on the true rows 3–700
* the exact numerator update on all 697 edges
* the adjacent gap max(|*T* − 3|, |*T*′ − 3|) on all 697 pairs. The minimum is 0.01507 > 1/400.
* every grid point *u* mod *q* on the early rows with *q* ≤ 3000, with its exactly updated successor: 4056 pairs, none with both scores within 1/400. This tests the claim that the gap holds for any initial point.
* 1/243 < *c* < 1/52 on every row. The observed maximum is 0.018518.
* the clean-row successor lemma of §4 on every clean row. There are only 12 clean rows and one clean exceptional row, so this check has low power.
* the finite form on all 45,150 subintervals of rows 3–302, with digit counts by `isqrt`. There were no violations. The minimum scaled slack is 7516.

Every check passed. These are finite measurements and establish no limiting claim.

## Verdicts

| Id | README location | Claim | Verdict |
|---|---|---|---|
| A-1 | §2, §3, opening | Adjacent strict misses force a pair sum > 6 + 1/400 | ACCEPT WITH MINOR REVISIONS |
| A-2 | §4, opening | Eventual omission of 2 forces block means ≥ 3 + 33/64 (block sum ≥ (33*N* − 31)/64) | ACCEPT |
| A-3 | §4 "Finite form" | 64 Σ(*T* − 3) ≥ 33*N* − 31 − 8361*C* | ACCEPT WITH MINOR REVISIONS |
| A-4 | §5 | Update errors < 1/(12*q*) on every late edge restore the true tail; 5/*q* does not suffice | ACCEPT |
| A-5 | §6, Decision, §7 | Control exclusions (J, lifted variant, changed start, its roundings) and the stop rule | ACCEPT WITH MINOR REVISIONS |
| A-6 | §7, `check.py` | Exact checker, coverage, zero-float discipline, Hail replay | ACCEPT WITH MINOR REVISIONS |

I found no false statement, no faulty implication and no inapplicable citation. Every item below is a minor wording, scope or coverage correction.

## A-1 · Gap for the strict test

**Statement reconstructed.** For every row ℓ ≥ 3 and the true update, max(|*T*<sub>ℓ</sub> − 3|, |*T*<sub>ℓ+1</sub> − 3|) > 1/400. If both rows miss (*T* ≥ 3), then *T*<sub>ℓ</sub> + *T*<sub>ℓ+1</sub> > 6 + 1/400.

**Checks.**

* *T* − 3 = 1 + 7*Y* − 8*Y*² = (1 − *Y*)(8*Y* + 1). Strict success ⇔ *Y* < −1/8. This is correct. *T* = 3 at *Y* = 1 is the only other equality, and Niven's theorem excludes *Y* = −1/8 on rational phases.
* Update. *s*′*p*′/*q*′ − *K* *sp*/*q* = *s*′(*p*′*q* − *pq*′)/(*qq*′), with *p*′*q* − *pq*′ = 2*q*² − *p*² = −ε. So *a*′ ≡ *Ku*/*q* − ε*h* with *h* = *s*′/(*qq*′). This is correct.
* *A*² = 8*P*² + 1 gives 2√2·*P* < *A* ≤ 3*P*, hence 3*P* < *P*′ = 3*P* + *A* ≤ 6*P*. Since log₃6 < 2, *j*′ − *j* ∈ {1, 2}. Correct.
* *h* = τ′*p*′/(27*q*) with *p*′/*q* = *p*/*q* + 2 ∈ [17/5, 7/2] and 1/3 < τ′ ≤ 1. This gives 17/405 < *h* ≤ 7/54. For *K* = 9, *h* = τ*p*/(3*q*′) with *p*/*q*′ ≥ 7/12, giving *h* > 7/108. Correct. The range 7/5 ≤ *p*/*q* ≤ 3/2 is invariant, since *r* ↦ (*r* + 2)/(*r* + 1) is decreasing and sends [7/5, 3/2] into [7/5, 17/12]. The *K* = 9 bound is **needed**. B→B at *K* = 9 has central distance 0 and error 600, and 10000·17/405 ≈ 420 would not clear it, while 10000·7/108 ≈ 648 does.
* Arcs. Three cases.
  * 0 ≤ *Y* ≤ 1/2 gives *G* ≥ 1.
  * For *Y* > 1/2: 1 − *Y* < 1/2000 ⇒ 8*Y* + 1 > 35/4. Then 8*d*²·35/4 ≤ 1/400 ⇒ *d* < 0.006, using 1 − sin = 2sin²(π*d*) ≥ 8*d*² for *d* ≤ 1/2. This gives B.
  * For *Y* < 0: 1 − *Y* ≥ 1 ⇒ |*Y* + 1/8| ≤ 1/3200. I recomputed both endpoint inequalities with the crude bounds 3.14 < π < 22/7: 2(22/7)(0.0198) = 0.124457 < 0.1246875, and *z* − *z*³/6 = 0.126516 > 0.1253125 at *z* = 2(3.14)(0.0202). So the README's stated bounds suffice. This gives C and E.
* Exclusion. I recomputed all 18 ordered (source, target, *K*) central distances by hand. The minimum cross distance is 2300 (B→C, *K* = 3, error 182) and 2700 at *K* = 9 (error 542), with all errors ≤ 600. The self pairs are 5000/0 (B) and 400/1600 (C, E), with errors 240/600 and 8/20. Against 10000*h* ∈ [420, 1296] at *K* = 3 and [648, 1296] at *K* = 9, for both signs, no case meets. The checker's closed test `left//1 == right//1 and left % 1 != 0` correctly certifies that [left, right] contains no integer.
* Edge cases. Row 3 is the first source, with *s* = 1 at *j* = 3. Both jumps and both determinant signs are covered. The proof uses only the true *K*, ε, *h*, so it applies to any circle sequence obeying the exact update. My grid-point scan found no counterexample for any initial *u*.
* The Conditional paragraph is correct. Rows before the last strict success cost at least −14 each, so with finitely many successes every growing family of blocks has liminf mean ≥ 3 + 1/800, wherever the blocks start.

**First faulty implication.** None.

**Smallest corrections.**

1. In §3, "holds for any initial circle point" should read "holds for any circle sequence obeying the exact update with the true *K*, ε, *h*", since the *h* bounds come from the genuine rows.
2. In §2, the sentence "the circle update is unique" is trivially true and adds nothing. Either delete it or say what uniqueness is meant.

**Prior art versus new.** The update identity is the Pell difference identity used in Controls §§2–3. The lift formula 27*u* = *u*₀ + *q*(*D* mod 27) is GF-588 §5's *b*<sub>*d*</sub> formula at *d* = 3. **New**: the explicit *h* bounds and the 1/400 two-row gap. This gives an *effective* constant 1/800 in place of the ineffective high-side gap of GF-588 §7(2), for intervals with no strict success, and it avoids GF-573.

## A-2 · Signed gap under omission

**Statement reconstructed.** If every trit of *x* after cut *i*<sub>0</sub> is 0 or 1, then every block *I* = [*m*, *n*] with *i*<sub>*m*</sub> ≥ *i*<sub>0</sub> satisfies Σ(*T* − 3) ≥ (33*N* − 31)/64.

**Checks.**

* *a* − *v* ≡ *s*(*p* − *qx*)/*q* = ε*s*/(*q*(*p* + *qx*)) = ε*c*. Correct.
* *c* = (τ/27)·*r*/(*r* + *x*) ≤ 15/(29·27) = 0.019157 < 1/52 = 0.019231, using *r* ≤ 3/2 and *x* > 7/5. This is tight but correct.
* Arc images.
  * ε = +1: [*c*, 1/6 + *c*] ∪ [1/3 + *c*, 1/2 + *c*].
  * ε = −1: [−*c*, 1/6 − *c*] ∪ [1/3 − *c*, 1/2 − *c*].
  * For both signs the distance to 1/4 is ≥ 1/12 − 1/52 = 5/78, and *Y* ≥ −sin(2π*c*) > −π/26.
  * cos(5π/39) ≤ cos(5/13) ≤ 1 − *z*²/2 + *z*⁴/24 = 0.92695 < 15/16, with 5π/39 > 5/13. Correct.
* Scores. *G*(−1/16) = *G*(15/16) = 17/32, and concavity gives *G* ≥ 17/32 between. For *Y* < −1/16, *G* is increasing below the vertex 7/16, so *G* ≥ (1 + π/26)(1 − 8π/26) > 1 − 8π/26 ≈ 0.0334 > 1/32. Correct.
* Successor, ε = −1. A negative sine occurs only on [−*c*, 0), so *v* < *c*. Then *c* − *v* > 1/(32π) gives *v* < 1/52 − 1/(32π) < 1/100. Next *v*′ = *Kv* < 9/100, and ε′ = +1 gives *a*′ ∈ (0, 9/100 + 1/52).
* Successor, ε = +1. Here 0 < 1/2 − *v* < 1/100. With *K* odd, {*Kv*} = 1/2 − *K*(1/2 − *v*), and ε′ = −1 puts *a*′ within 9/100 + 1/52 of 1/2 from below.
* In both cases 0 ≤ *Y*′ ≤ 2π(0.10923) = 0.686 < 7/8 and *G*′ = 1 + *Y*′(7 − 8*Y*′) ≥ 1. Correct. The determinant sign alternation ε′ = −ε is used correctly. Both jumps are covered, since only *K* ≤ 9 and *K* odd enter.
* Accounting. A paired successor has *Y*′ ≥ 0, so it cannot start another pair. The pairs are therefore disjoint.
  * A pair contributes > 33/32 = 2·(33/64).
  * An unpaired ordinary row contributes ≥ 34/64 > 33/64.
  * A final exceptional row contributes > 2/64, a deficit < 31/64.
  * The bound (33*N* − 31)/64 follows.
* GF-588 comparison. The GF-588 criterion asks for limiting mean ≤ 3 and yields strict successes. The new criterion accepts any liminf **strictly** below 3 + 33/64 and yields only recurrence of the digit 2. The README states the strict inequality and does not claim strict rows. At exactly 3 + 33/64 nothing follows, and the README claims nothing there. The equality case "limit 3" is covered by both results.

**First faulty implication.** None.

**Prior art versus new.** The arc description of {3<sup>*i*</sup>*x*} under omission and the even-floor sign bound are inherited (GF-576, GF-588 §7). The successor lemma and the 33/64 accounting are **new**.

**Remaining obligation.** The Conditional of §4 is stated for "growing consecutive blocks of the true rows" without a lateness hypothesis. That is correct, but the justification is the finite form with *C* bounded, or the same O(1) argument as in §3. One clause saying so would close the step.

## A-3 · Finite form with nine trits

**Statement reconstructed.** For 3 ≤ *m* ≤ *n*, let *C* be the number of positions in [*i*<sub>*m*</sub> + 1, *i*<sub>*n*</sub> + 9] carrying a 2. Then 64 Σ<sub>*I*</sub>(*T* − 3) ≥ 33*N* − 31 − 8361*C*.

**Checks.**

* For a clean row, *v* ≤ 1/6 + η or *v* ∈ [1/3, 1/2 + η], with η = 3<sup>−9</sup>/2. This is correct for both first trits. The second case follows from the all-ones tail bound plus the maximal unrestricted remainder 3<sup>−9</sup>/2.
* With *b* = 1/52 + η:
  * *Y* ≥ −2π*b*, so *G* ≥ 1 − 16π*b* > 1/32.
  * The distance to 1/4 is > 1/12 − *b*, and 2π(1/12 − *b*) > 5/13.
  * For a negative shift, the endpoint 1/2 + η − *c* stays below 1/2 because η < 1/243 < *c*.
  * I verified *c* > 1/243 from τ > 1/3 and *r*/(*r* + *x*) > 1/3. The minimum observed on rows 3–700 is well above it.
* Successor for ε = +1 when −η ≤ 1/2 − *v* < 0. Then {*Kv*} = 1/2 + *K*(*v* − 1/2) ≤ 1/2 + 9η, and subtracting *c*′ > 9η keeps *a*′ < 1/2. The successor needs no cleanliness. Correct.
* Unpaired unclean rows have *G* ≥ −14, a cost of ≤ 929 in the scaled inequality. A 2 at position π spoils only rows with *i*<sub>ℓ</sub> ∈ [π − 9, π − 1], and cuts strictly increase (*j*′ − *j* ≥ 1), so at most 9 rows. Every spoiled row of *I* uses a 2 inside the stated window. 8361 = 9·929. Correct.
* The Conditional window length *i*<sub>*n*</sub> + 9 − *i*<sub>*m*</sub> ≤ 2(*N* − 1) + 9 is correct, as is the positive-proportion consequence.

**Nothing is overstated in the inequality itself.** Two points of scope:

1. The constant 8361 is far from sharp. It charges every unclean row at the worst score −14, even when it is a paired successor. The README does not claim sharpness. It should say "an admissible constant" to avoid misreading.
2. On the genuine rows the finite form is nearly vacuous at the sizes checked. My replay found 12 clean rows among rows 3–700, one clean exceptional row, and a minimum scaled slack of 7516 over 45,150 windows. The checker's 130,305 windows therefore confirm the inequality but barely exercise the pairing mechanism. The README's sentence "The checker verifies the finite inequality…" is accurate. It should add that the test has low power, because 2s are dense in the true expansion.

**First faulty implication.** None.

## A-4 · Grid rigidity

**Statement reconstructed.** Suppose *b*<sub>ℓ</sub> = *m*<sub>ℓ</sub>/*q*<sub>ℓ</sub> with arbitrary integers *m*<sub>ℓ</sub>, and ‖*b*′ − *Kb* + ε*h*‖ < 1/(12*q*) on every edge ℓ ≥ *L*, with the true *K*, ε, *h* and *q* the earlier denominator. Then *b*<sub>ℓ</sub> = *a*<sub>ℓ</sub> for ℓ > *L*.

**Checks.**

* The error equals *e*/(*qq*′) with *e* the centered residue of *qm*′ − *Kq*′*m* + ε*s*′ mod *qq*′. So the hypothesis is |*e*| < *q*′/12, and *q*′/12 < *qq*′/2, so the centered representative is unambiguous.
* Next edge. Using *q*″ = 2*q*′ + *q* ≡ *q*, ε′ = −ε and *s*″ = *K*′*s*′, I get *e*<sub>ℓ+1</sub> ≡ −*K*′(*qm*′ + ε*s*′) ≡ −*K*′*e*<sub>ℓ</sub> (mod *q*′). Correct.
* *q*″/*q*′ = 2 + 1/(*r* + 1) ≤ 29/12 < 5/2. So |*e*<sub>ℓ+1</sub> + *K*′*e*<sub>ℓ</sub>| < (5/2 + 9)*q*′/12 < *q*′, and equality holds as integers. A nonzero *e* would grow by a factor ≥ 3 per edge while its bound grows by < 5/2, a contradiction. All tail errors vanish.
* With exact updates, Δ′ ≡ *K*Δ has denominator dividing *q* and *q*′, which are coprime by the determinant. So Δ′ = 0. Correct, with no coprimality of *m*<sub>ℓ</sub> needed.
* Converse at order 1/*q*. The rounded changed-start sequences have edge error ≤ 1/(2*q*′) + *K*/(2*q*) < 5/*q*, since *q*′ > *q*. They give *T* ≥ 3 eventually (even parity) and *T* < 3 eventually (odd parity). Both cannot equal *a* eventually, so a tolerance of 5/*q* cannot force the true tail. The checker confirms |err| < 5*q* in its units and the congruence *e*<sub>ℓ+1</sub> ≡ −*K*′*e*<sub>ℓ</sub> mod *q*′ on **all five** series, controls included. This is a genuine regression of the identity.
* The README correctly limits the claim. The optimal constant lies somewhere in [1/12, 5), and none is claimed. The result needs a whole tail. It improves Controls §3's one-edge tolerance 1/(*qq*′) only under that tail hypothesis. The changed-initial-point control lies off every exact grid, so §5 says nothing about it. The README distinguishes this correctly in §6.

**First faulty implication.** None. **Prior art**: Controls §3, the one-edge product-grid version. **New**: the tail version with tolerance of order 1/*q* and the matching converse.

**Remaining obligation (optional).** The phrase "This distinction matters for BA-310" is not self-explanatory. One sentence should say that the rounded examples lie on the *q*-grids but need not have reduced denominator *q*, which is the hypothesis class of BA-310.

## A-5 · Controls and the stop rule

**J.** Eventually 27 | *M* and *R* = 0 give 27 | *D*<sub>*k*</sub>. So *b*₃ ∈ [0, 1/27) and *Y* ∈ [0, sin(2π/27)) ⊂ [0, 7/8], and *T* = 4 + *Y*(7 − 8*Y*) ≥ 4. Correct. The checker's J has hits = 0 and mean ≈ 4.66.

**Lifted variant.**

* 2*D* ≡ −*H* mod 27 with *H* = −1 gives *D* ≡ 14, since 2·14 = 28 ≡ 1.
* At *U* → 0⁺, *b* → 1/12 and *b*₃ → (1/12 + 14)/27 = 169/324 = 1/2 + 7/324. The distance 7/324 = 0.0216 > 0.0202 gives *Y* < −1/8 − 1/3200 by the §3 sine bound.
* I checked that *H* = −1 holds for small *U* > 0, since *U* + 1/6 − 3<sup>*U*−1</sup> < 0 there, and that the distance 7/324 + *U*/54 stays in the strict-hit range on an interval of *U*.
* Mean. Shifting *b* by 1/2 at fixed *U* raises *H* by 1 and moves *D* mod 27 by −14 ≡ 13, which gives a half turn in *b*₃. With 2*b*₃ ≡ (*w* + ε*τ*)/27 ∈ (−1/27, 2/27), cos(4π*b*₃) ≥ cos(4π/27) ≈ 0.894 > 3/4. The branch-paired mean is ≥ 4cos(4π/27) > 3. Correct, given the equal β weights and the uniformity of *U* inherited from GF-588 §2.
* The checker's lift has 8 of 73 hits and mean ≈ 3.93, which is consistent.

**Changed start.**

* Digits 0 and 2 preserve the parity of ⌊3<sup>*n*</sup>*y*⌋.
* The smallest late tail is 00202… = 20/243. Then *d* = 10/243 − 1/52 = 0.02192 > 0.0202.
* Even parity gives positive sine. Odd parity gives *Y* < −1/8 − 1/3200 uniformly.
* The row-3 difference *y*/2 − *x* is irrational, so every exact grid is lost. The README places the failure at initialization, not at the update. Correct.
* Concatenations of 02 and 20 automatically have runs ≤ 2, which is the hypothesis Controls §2 needs.

**Exclusion of the grid controls from §5.** J and the lifted variant are {*ksp*/*q*} with 1 < *k* = *P*<sup>o(1)</sup>. They agree with *a* only if *q*/gcd(*q*, *s*) | (*k* − 1). This is weaker than the README's 2(*k* − 1), so the README's divisibility is sufficient as stated. That is impossible eventually because *q*/gcd(*q*, *t*) = *P*<sup>1/2+o(1)</sup>. By §5, infinitely many edges have error ≥ 1/(12*q*). The checker reports `small=0` for both. Correct.

**Smallest corrections.**

1. The second lifted-variant bullet ("visited with positive density") uses the GF-588 §2 scale law, but the citation appears only in the third bullet. Cite it in the second bullet as well.
2. In the J bullet, "Uniformity within parity at offset 0 cannot be moved through this choice of lift" would be clearer as "the offset-0 uniformity of J says nothing about *b*₃, because the lift 27 | *D*<sub>*k*</sub> confines *b*₃ to [0, 1/27)".

**Stop rule.** The dispatch rule continues the route only on an unconditional, arbitrarily late success for a genuine sign or coordinate. Otherwise it consolidates, pauses at Phase 79 close and names the reopening input. The package proves no such success:

* §3 gives only a conditional implication.
* §4 gives an implication for the digit.
* §5 gives rigidity without a sign.
* The finite counts (239 strict successes on rows 3–512) have no asymptotic force, and the README says so.

The recommendation to pause is therefore **required** by the rule, and the README states it. The reopening input it names is a liminf of pair sums ≤ 6 for strict rows, or < 7 + 1/32 for the digit. That input is exact: (7 + 1/32)/2 = 3 + 33/64, and pairs ≤ 6 give a row mean ≤ 3 + O(1/*N*). It is consistent with §§3–4. The README claims no transfer to BC-09 or BC-16 and no benchmark change. That matches the benchmark rules in `AGENTS.md`.

## A-6 · Checker and replay

**Replay on Hail** (Python 3.14.4), from `notes/phase79/Pell`, exactly as README §7 specifies:

~~~sh
ssh -o BatchMode=yes hail 'cd /tmp && python3 -I -B -' < check.py
ssh -o BatchMode=yes hail 'cd /tmp && python3 -I -B -O -' < check.py
~~~

Both runs exited 0, and `cmp` against `expected_output.txt` reported identical bytes for both. The script runs over stdin and writes no files. No `/tmp` file was created, and `~/wave3b-timing` was not touched. One runaway instance of my own independent script, whose grid loop was too large, was killed on Hail by PID. That instance created no files.

**Zero-float discipline.** The checker imports only `Fraction`, `factorial`, `gcd` and `isqrt`. Every `/` has a `Fraction` operand: in `constants()`, `z`, `hi` and `lo` are Fractions, and in `poly`, `z` is a Fraction. Every other division is `//` or `%` on integers. The checker contains no `float` and no `assert`. `require` raises `ArithmeticError`, so every condition survives `-O`.

**Soundness of `score`.**

* The angle π*v*/*q* is truncated with π<sub>lo</sub> = 3.141592653. The total error is ≤ (π − π<sub>lo</sub>)/2 + 10<sup>−9</sup> < 2·10<sup>−9</sup>, since *v*/*q* ≤ 1/2.
* The degree-15 and degree-13 alternating truncations bound sin from below and above on [0, π/2].
* `hi = floor(D·poly7) + 3` absorbs the floor loss and the 2·10<sup>−9</sup> Lipschitz margin. This holds without monotonicity, so it is also valid near π/2.
* The score `a = 4D + 7lo − (8lo²)//D` satisfies *a* − 1 < *D**f*(lo/*D*) ≤ *a*.
* |*f*′| = |7 − 16*Y*| < 24 on the enclosure [−1 − 10<sup>−8</sup>, 1 + 10<sup>−8</sup>].
* The only exact equality, *Y* = 1, is special-cased. Niven's theorem excludes any other exact *T* = 3.

The enclosures are sound.

**Coverage.**

* Covered:
  * all 36 closed exclusions
  * every numerical inequality of §§3–4, except *c* > 1/243 and the bound 7/5 ≤ *p*/*q* ≤ 3/2, which are elementary and which I verified by hand and numerically
  * the lift identity on every row
  * the reader floor identity on rows 3–512
  * the exact update on all 509 true edges
  * the two-row gap on all 509 pairs
  * the error congruence on all five series
  * the finite form on all 130,305 windows
  * the row 3, 4 and 6 examples
  * the counts K3 + K9 = 509 and 72
* Not covered: the asymptotic statements of §§4–6. The README correctly labels these as paper proofs.

**Smallest correction.** In §7, add one sentence: the finite-form check has low power on the genuine rows (few clean rows, large slack). The counts of hits, errors and small errors should be called diagnostics with no asymptotic force, as the README already does for the controls.

## Summary of required revisions

All are minor and none changes a statement's truth.

1. §3: state the hypothesis of "any initial circle point" precisely. In §2, drop or clarify "the circle update is unique".
2. §4 Conditional: one clause explaining why the blocks need not be late.
3. Finite form: call 8361 an admissible constant, and note the low power of the finite check on the true rows.
4. §5: expand the BA-310 sentence.
5. §6: cite GF-588 §2 in the second lifted-variant bullet, and reword the J uniformity sentence.

**Evidence labels.** The labels are correct and separate:

* inherited Kernel-verified: GF-576
* inherited Paper proof: GF-588
* new Paper proofs: §§2–6
* Conditional: the consequences
* Finite certificate: `check.py`
* External input: §7 literature

The external-input paragraph of §7 lies outside the claims assigned to this review, and I did not audit its page citations. No Lean result is claimed for the new work.
