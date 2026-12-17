# Phase 65 · W1-E1 (Opus) · An effective decimal window theorem for *e*

**Team** E1, effective decimal theorem, Wave I. **Base** `research/phase-65-classical-repetitions` at `250deacac3e2a771e6ea40e00ef4a8fb92737f57`. **Files** this note and [`scripts/phase65_w1_e1_decimal_effective_opus.py`](../../scripts/phase65_w1_e1_decimal_effective_opus.py). **Inputs** Phase 65 brief §§1–2, §4, Appendix A and Appendix E1–E2, plus `NormalityChecker/ComplementaryRadixBounds.lean` and `NormalityChecker/Phase64DecimalEuler.lean` at the base commit.

Nothing here was compiled in Lean. A single AI model wrote this note. Cross-model review is not independent human peer review.

## 0. Verdict

**Appendix A is accepted.** A1 (the effective tail) and A2 (the sixteen witnesses) both survive a line-by-line audit against the exact Lean hypotheses. Four exact recomputations of the digits agree with A2. No line fails. Four points need a precise statement, though none needs a repair.

1. **The tail is a written composition.** Its non-arithmetic steps are kernel-verified *private* lemmas applied with their exact hypotheses. Lean's `growth` (`Phase64DecimalEuler.lean:1083–1115`) is an `∀ᶠ` statement whose cutoff is not exposed, so §2.3 replaces it with an explicit lemma. Three arithmetic facts are outside Lean.
2. **The constants are slack.** With the Lean statement unchanged, *J* = 8840 already suffices. For the brief's *J* = 10 000, the exact size of *D*₁₀₀₀₁ gives the cutoff 41 682. The dispatch prompt's "J = 8841" is off by one: the condition is *J* + 1 ≥ 8841.
3. **The constant-block bound 81 is sharp over the reals.** A terminating decimal attains it when its block of nines is followed only by zeros. For *e* the bound is strict.
4. **A sharper restatement of the private lattice lemma shrinks the certificate.** With symbolic estimates the cutoff falls to 8725 or 4028, and the finite certificate from 65 026 digits to about 4030. This matters for Lean, not for the truth of the theorem.

**Strongest exact results**

> **Theorem 1 (every decimal window).** Let *d*₁, *d*₂, … be the fractional decimal digits of *e*, indexed from 1. For every integer *n* ≥ 2 there is a *j* with *n* < *j* < 2*n* and *d*<sub>*j*</sub> ≠ *d*<sub>*j*+1</sub>. In Lean this reads `∃ i, n ≤ i ∧ i + 1 < 2 * n ∧ wordAt 10 1 (Real.exp 1) i ≠ wordAt 10 1 (Real.exp 1) (i + 1)`, with the zero-based witness *i* = *j* − 1.

The range *n* ≥ 50 005 is a Lean-supported paper proof (§2). The range 2 ≤ *n* ≤ 65 024 is a finite certificate (§3). The statement fails at *n* = 1, where the window has length one.

> **Theorem 2 (explicit decimal floor).** For every *n* ≥ 41 682, (9·10<sup>*n*</sup>)‖9·10<sup>*n*</sup>*e*‖ > 418/5. With only symbolic bounds the same holds for every *n* ≥ 50 005.

This is a Lean-supported paper proof. The cutoff 41 682 also relies on a finite certificate, the exact comparison *D*₁₀₀₀₁ ≤ 9·10<sup>41682</sup>. Theorem 2 is an explicit-cutoff form of `euler_decimal_floor_257_halves` with a smaller constant.

> **Corollary 3 (explicit logarithmic count).** For every *N* ≥ 3, at least 2 + ⌊log₂(*N* − 2)⌋ of the adjacent pairs (*d*<sub>*j*</sub>, *d*<sub>*j*+1</sub>) with *j* ≤ *N* − 1 differ. Equality holds at *N* = 3 and at *N* = 4.

This is a paper proof from Theorem 1, with a finite certificate for *N* ≤ 65 100.

**Wave I return.**

- *Strongest exact claim:* Theorem 1, with Theorem 2 and Corollary 3.
- *Proof outline:* a constant window forces *C*(9·10<sup>*n*</sup>) ≤ 81 (`repeatedBound`). The lattice lemma with *U* = 81 and *J* = 10 000 then puts a half-integer ±*ab*/2 within 419 904/10 001 of *q*(*qe* − *p*), and `coordinates` gives \|*ab*\| ≥ 257. Since 81 + 419 904/10 001 < 257/2, no such window exists for *n* ≥ 50 005. Exact digits cover 2 ≤ *n* ≤ 65 024.
- *First unproved line (first dependency outside Lean):* the hypothesis `hg` of `noCoincidence` and `coordinates` at an explicit *n*. It says 129(4*i* + 3) < 2<sup>*n*</sup> and 8*i*² < 2<sup>*n*−8</sup> whenever *n* ≥ 64 and *D*<sub>*i*</sub> ≤ 4·9·10<sup>*n*</sup> (§2.3). Lean proves it only eventually. The cutoff comparison and the closing inequality (§2.6), and the cover (§3), are also outside Lean.
- *Smallest serious falsification attempt:* a constant window [*n* + 1, 2*n*]. For *n* ≥ 50 005 it would need *C*(9·10<sup>*n*</sup>) ≤ 81, which §2 excludes. For *n* ≤ 65 024 the exact digits refute it. §6 lists the other attempts.

**Verifier.** Both `python -I -B` and `python -I -B -O` exit 0 with empty stderr. They print the same **5703-byte** stdout, SHA-256 `a893fe60d7de2e960526be8784ec472e023a98b689bfd5df47bcd0dd322cc357`, on Windows (CPython 3.13.13) and on Hail (CPython 3.14.4). The script has 33 897 bytes in 813 lines and no CR bytes. Its SHA-256 is `4bded90aa70b32db3c51d7867110de72fac9f1125ed0decd2df0a9951400649b`.

**Benchmarks.** No status changes. Theorem 1 concerns digit changes only. It says nothing about digit frequencies, normality or `BC-16`.

### Evidence by assertion

| Assertion | Label | Where |
|---|---|---|
| Eventual window theorem `euler_decimal_window_has_transition` (prior, GF-547) | Kernel-verified | `Phase64DecimalEuler.lean:1365` |
| Each Lean lemma invoked in §2 | Kernel-verified (private) | §1 table |
| Composition for *n* ≥ 50 005 (and *n* ≥ 41 682 via exact *D*₁₀₀₀₁ finite certificate) | Lean-supported paper proof | §2 |
| Symbolic growth and closing inequalities of the tail | Paper proof | §2.3, §2.6 |
| Exact cutoff comparisons (`D₁₀₀₀₁ ≤ 9·10⁴¹⁶⁸²`, etc.) | Finite certificate | §2.6, script B |
| Cover of 2 ≤ *n* ≤ 65 024 by sixteen triples (four exact methods) | Finite certificate | §3, script E–H |
| Enclosure R4 by Padé convergents (uses kernel-verified Padé sign) | Finite certificate | §3 |
| Theorem 1 for every *n* ≥ 2 (using §3 finite cover as Finite certificate dependency) | Lean-supported paper proof | §§2–3 |
| Theorem 2 (using exact *D*₁₀₀₀₁ check as Finite certificate dependency for 41 682) | Lean-supported paper proof | §2.8 |
| Corollary 3 (universal deduction from Theorem 1) | Paper proof | §4 |
| Finite sweep checking Corollary 3 through *N* ≤ 65 100 | Finite certificate | §4, script I |
| Sharper lattice bounds with *J* = 2210, 1104, 1121 | Paper proof | §2.7 |
| Longest run 5, *T*(65 100) = 58 556, *C*(9·10<sup>*n*</sup>) > 81 for 2 ≤ *n* ≤ 60 | Finite certificate (finite measurement only) | script C, H, I |
| C. S. Davis (1978), *J. Aust. Math. Soc. Ser. A* **25**, 497–502, Thm. 1 (comparison only) | External input | §4 |
| `BC-16` normality, simple normality, disjunctivity, discrepancy, and digit frequencies | Open | §0 |

## 1. The Lean declarations, exactly

*D*<sub>*k*</sub> is `padeDenominator k`, with *D*₀ = *D*₁ = 1 and *D*<sub>*k*+2</sub> = (4(*k* + 1) + 2)*D*<sub>*k*+1</sub> + *D*<sub>*k*</sub>. *N*<sub>*k*</sub> is `padeNumerator k`, with *N*₀ = 1, *N*₁ = 3 and the same recurrence. Put *q* = 9·10<sup>*n*</sup> and *C*(*q*) = *q*‖*qe*‖, where ‖·‖ is `distInt`. The brief's *Q*<sub>*k*</sub> is *D*<sub>*k*</sub>. `wordAt 10 1 x i` is ⌊10·{10<sup>*i*</sup>*x*}⌋ = *d*<sub>*i*+1</sub> (`SimpleNormalityKernel.lean:65`, `Basic.lean:15`).

| Declaration | File:line | Visibility | Content used |
|---|---|---|---|
| `repeatedBound x n L` | Phase64DecimalEuler:1316–1348 | private | If `wordAt 10 1 x j = wordAt 10 1 x (j+1)` whenever *n* ≤ *j* and *j* + 1 < *n* + *L*, then 10<sup>*L*</sup>‖9·10<sup>*n*</sup>*x*‖ ≤ 9 |
| `distInt_eq_abs_integer` | ComplementaryRadixBounds:2079 | private | Some *p* ∈ ℤ has ‖*y*‖ = \|*y* − *p*\| |
| `pade_general_half_integer` | ComplementaryRadixBounds:1592–1736 | private | Hypotheses 1 ≤ *U*, 7 ≤ *q*, 1 ≤ *J*, *D*<sub>*J*+1</sub> ≤ *q*, *N*<sub>*i*</sub>*q* − *D*<sub>*i*</sub>*p* ≠ 0 for all *i* ≥ *J*, and *q*\|*qe* − *p*\| ≤ *U*. Conclusion: some *k* ≥ *J* and *a*, *b* ≠ 0 with *a* ≡ *b* (mod 2), *D*<sub>*k*+1</sub>/4 ≤ *q* ≤ 4*UD*<sub>*k*+1</sub>, 2*q* = *aD*<sub>*k*+1</sub> + *bD*<sub>*k*</sub> and \|*q*(*qe* − *p*) − (−1)<sup>*k*</sup>*ab*/2\| < 64*U*²/(*k* + 1) |
| `noCoincidence` | Phase64DecimalEuler:1043–1081 | private | Hypotheses 1 ≤ *i*, 0 < *q*, 2<sup>*n*</sup> \| *q*, 129(4*j* + 3) < 2<sup>*n*</sup> for every *j* > 0 with *D*<sub>*j*</sub> ≤ 4*q*, and *q*\|*qe* − *p*\| ≤ 129. Conclusion: *N*<sub>*i*</sub>*q* − *D*<sub>*i*</sub>*p* ≠ 0 |
| `growth s b J` | Phase64DecimalEuler:1083–1115 | private | Eventually in *n* (`∀ᶠ n in atTop`, no exposed cutoff): 8 ≤ *n*, 7 ≤ *q*, *D*<sub>*J*+1</sub> ≤ *q*, and 129(4*i* + 3) < 2<sup>*n*</sup>, 8*i*² < 2<sup>*n*−8</sup> whenever 0 < *i* and *D*<sub>*i*</sub> ≤ 4*q* |
| `coordinates` with B = 257 | Phase64DecimalEuler:1145–1200 | private | Hypotheses 8 ≤ *n*, 0 < *q*, 2<sup>*n*</sup> \| *q*, *q* = 9·10<sup>*n*</sup>, 260 ≤ *k*, 8*k*² < 2<sup>*n*−8</sup>, *a*, *h* ≠ 0 and `form a h k = 2q`; `h₃` is vacuous for B = 257. Conclusion: 257 ≤ \|*ah*\| |
| `form a h k` | Phase64DecimalEuler:180 | private def | *aD*<sub>*k*</sub> + *h*·`padePrevious k`, with `padePrevious (k+1) = D k` (ComplementaryRadixBounds:1394, 1399) |
| `evenFloor` | Phase64DecimalEuler:1203–1250 | private | The eventual composition that §2 makes explicit |
| `pade_lower_bound j` | ComplementaryRadixBounds:933 | private | 2<sup>*j*</sup> ≤ *D*<sub>*j*+1</sub> |
| `pade_index_bound` | ComplementaryRadixBounds:1759 | private | If 0 < *k* and *D*<sub>*k*</sub> ≤ 4·2<sup>*m*</sup>, then *k* ≤ *m* + 3 |

## 2. Hostile audit of A1

### 2.1 A constant window forces *C*(9·10<sup>*n*</sup>) ≤ 81

Suppose *d*<sub>*n*+1</sub> = ⋯ = *d*<sub>*n*+*L*</sub> = *d*, and put *t* = {10<sup>*n*</sup>*x*} and *t*′ = {10<sup>*n*+*L*</sup>*x*}. Then *t* = *d*(1 − 10<sup>−*L*</sup>)/9 + 10<sup>−*L*</sup>*t*′, so

```text
9t − d = 10^(−L) · (9t′ − d),    9t′ − d ∈ [−d, 9 − d).
```

Take the integer *z* = 9⌊10<sup>*n*</sup>*x*⌋ + *d*. Then 9·10<sup>*n*</sup>*x* − *z* = 9*t* − *d*, hence 10<sup>*L*</sup>‖9·10<sup>*n*</sup>*x*‖ ≤ \|9*t*′ − *d*\| ≤ 9. This is `repeatedBound`, which uses the same *z* (line 1339). At *L* = *n* it gives *C*(9·10<sup>*n*</sup>) ≤ 81.

Script C checks the following edge cases on 800 exact rational inputs.

- **d = 0.** Here 9*t*′ ∈ [0, 9), so the bound is strict.
- **d = 9.** Here \|9*t*′ − 9\| = 9 exactly when *t*′ = 0. For *n* ≥ 2, *C* = 81 is **attained** by a terminating decimal whose block of nines is followed only by zeros (7 cases, all with *d* = 9 and *t*′ = 0; at *n* = 1, *C*(90) ≤ 45 always because ‖·‖ ≤ 1/2). For irrational *x*, 0 < *t*′ < 1, so *C* < 81 for *e*. With 0 < *t*′ < 1 the sample's largest value is 81 − 81·10<sup>−30</sup>.
- **Rounding direction.** *z* rounds up when *d* = 9. It is the nearest integer whenever *L* ≥ 2, since \|9*t* − *d*\| ≤ 9·10<sup>−*L*</sup> < 1/2. When *L* = 1 it can fail to be nearest (25 cases, all with *n* = 1). The proof uses only ‖*y*‖ ≤ \|*y* − *z*\|, so neither fact matters.
- **Ties and carries.** *qe* is never a half-integer because *e* is irrational, so the nearest integer *P* is unique. The identity above is exact, so no carry crosses position *n*.
- **Unreduced pair.** gcd(*P*, 9·10<sup>*n*</sup>) > 1 for 51 of the *n* ≤ 60; for example the gcd is 5 at *n* = 1 and 15 at *n* = 3. Neither `pade_general_half_integer` nor `noCoincidence` asks for coprimality, and the pair is used unreduced.
- **e itself (finite measurement).** Among 1 ≤ *n* ≤ 60, *C*(9·10<sup>*n*</sup>) ≤ 81 occurs only at *n* = 1 (*C*(90) ≈ 31.9), where the window has length one.

### 2.2 The lattice lemma with *U* = 81

Take *p* from `distInt_eq_abs_integer`, so that *q*\|*qe* − *p*\| = *C*(*q*) ≤ 81 = *U*. The hypotheses of `pade_general_half_integer` then read:

- 1 ≤ 81;
- 7 ≤ 9·10<sup>*n*</sup>;
- 1 ≤ *J* = 10 000;
- *D*₁₀₀₀₁ ≤ *q* (§2.6);
- noncoincidence for *i* ≥ *J* (§2.4);
- *q*\|*qe* − *p*\| ≤ 81.

All of them hold for *n* ≥ 50 005.

### 2.3 An explicit growth lemma replaces `growth`

Let *n* ≥ 64 and *q* = 9·10<sup>*n*</sup>, and suppose 0 < *i* and *D*<sub>*i*</sub> ≤ 4*q*.

1. **Index bound.** *i* ≤ 4*n* + 7 ≤ 22*n*. In Lean: 9·10<sup>*n*</sup> ≤ 16·16<sup>*n*</sup> = 2<sup>4*n*+4</sup>, so *D*<sub>*i*</sub> ≤ 4·2<sup>4*n*+4</sup>, and `pade_index_bound` gives *i* ≤ 4*n* + 7. The brief instead uses 2<sup>*i*−1</sup> ≤ *D*<sub>*i*</sub> ≤ 36·10<sup>*n*</sup> (`pade_lower_bound`). The script checks that this route already gives *i* ≤ 4*n* + 7 ≤ 22*n* for 8 ≤ *n* ≤ 4000.
2. **Exponential growth.** 4096(22*n*)² < 2<sup>*n*</sup> for every *n* ≥ 31; the last failure is at *n* = 30. The brief's induction from 64 works because (*n* + 1)² < 2*n*² for *n* ≥ 3, as 2*n*² − (*n* + 1)² = (*n* − 1)² − 2.
3. **Conclusion.** 129(4*i* + 3) ≤ 129(88*n* + 3) ≤ 11 739*n*² < 1 982 464*n*² = 4096(22*n*)² < 2<sup>*n*</sup>. Likewise 2⁸·8*i*² ≤ 991 232*n*² < 2<sup>*n*</sup>, that is, 8*i*² < 2<sup>*n*−8</sup>.

Lean's `growth` (lines 1083–1115) takes the same route. It bounds *q* ≤ 2<sup>*s*+*bn*</sup>, which gives *i* ≤ (*s* + *b* + 3)*n* = 22*n*. Only its step 4096(22*n*)² < 2<sup>*n*</sup> is eventual (line 1092, through `tendsto_pow_const_div_const_pow_of_one_lt`). Item 2 makes that step explicit.

### 2.4 Noncoincidence

`noCoincidence` needs three things: 2<sup>*n*</sup> \| *q*, which holds for 9·10<sup>*n*</sup>; the first conjunct of §2.3 for every *j* with *D*<sub>*j*</sub> ≤ 4*q*; and *q*\|*qe* − *p*\| ≤ 129, which holds because 81 ≤ 129. It then gives *N*<sub>*i*</sub>*q* ≠ *D*<sub>*i*</sub>*p* for every *i* ≥ 1, in particular for every *i* ≥ *J*.

The mechanism is short. Through the determinant, a coincidence gives *D*<sub>*i*</sub> \| 2*q*. Since *D*<sub>*i*</sub> is odd (`pade_coprime_two`), 2<sup>*n*</sup>*D*<sub>*i*</sub> \| *q*, so *q* > 129(4*i* + 3)*D*<sub>*i*</sub> ≥ 129*D*<sub>*i*+1</sub>. On the other hand `lowerError` (line 1021) gives 1 ≤ *D*<sub>*i*+1</sub>\|*D*<sub>*i*</sub>*e* − *N*<sub>*i*</sub>\|. Hence *q* ≤ *qD*<sub>*i*+1</sub>\|*D*<sub>*i*</sub>*e* − *N*<sub>*i*</sub>\| = *D*<sub>*i*+1</sub>*D*<sub>*i*</sub>\|*qe* − *p*\| ≤ 129*D*<sub>*i*+1</sub>, a contradiction. The constant 129 enters only here. The lattice error in §2.6 uses *U* = 81.

### 2.5 Coordinates at index *k* + 1, parity and the index shift

The lattice lemma writes 2*q* = *aD*<sub>*k*+1</sub> + *bD*<sub>*k*</sub> with *k* ≥ *J*. `coordinates` is applied at index *k* + 1, because `form a b (k+1)` = *aD*<sub>*k*+1</sub> + *b*·`padePrevious (k+1)` = *aD*<sub>*k*+1</sub> + *bD*<sub>*k*</sub> = 2*q*. This is exactly what `evenFloor` does at lines 1228–1232. The hypotheses of `coordinates` are met as follows.

- 260 ≤ *k* + 1, because *k* ≥ 10 000.
- 8(*k* + 1)² < 2<sup>*n*−8</sup> follows from §2.3 with *i* = *k* + 1, since *D*<sub>*k*+1</sub>/4 ≤ *q* gives *D*<sub>*k*+1</sub> ≤ 4*q*.
- 2<sup>*n*</sup> \| *q*, the equation *q* = 9·10<sup>*n*</sup> holds literally, *n* ≥ 8, and *a*, *b* ≠ 0.

**Parity and full shifted index.** In `coordinates`, the **sieve lookup** (`row`, `checked`, and the exception lookup) depends on the index only through *k* mod 2, while `form`, `handBound`, the size hypothesis, and `positiveCoord` use the full shifted index *k* + 1 throughout the call. `checked` evaluates `row` at both parities and both signs of *h*, using the 16 `decide +kernel` sweeps `small9`, `small17` and `block1`–`block210` (lines 555–572). The definition `exceptional` (line 533) flags four pairs, (*a*, *h*) = (1, 17), (17, 1), (2, −46) and (46, −2), at even index only. `noException` excludes them with Jacobi-symbol lemmas. The lattice lemma's congruence *a* ≡ *b* (mod 2) is not needed. The first coordinate is positive by `positiveCoord`, which needs the index to be at least 260 and \|*b*\| ≤ 256; the latter holds whenever \|*ab*\| < 257.

### 2.6 The contradiction and the arithmetic

Put *Y* = *q*(*qe* − *p*) and *Z* = (−1)<sup>*k*</sup>*ab*/2. Then \|*Z*\| ≥ 257/2, \|*Y*\| ≤ 81, and

```text
|Y − Z| < 64·81²/(k + 1) ≤ 419904/10001 < 95/2 = 257/2 − 81,
```

because 2·64·81² = 839 808 < 95·10 001 = 950 095. Hence 257/2 ≤ \|*Z*\| ≤ \|*Y*\| + \|*Y* − *Z*\| < 81 + 95/2 = 257/2, a contradiction.

**The cutoff.** Since *D*<sub>*k*+1</sub> ≤ (4*k* + 3)*D*<sub>*k*</sub> for *k* ≥ 1 and *D*₁ = 1, we get *D*<sub>*J*+1</sub> ≤ (4*J* + 3)<sup>*J*</sup> ≤ 40003<sup>10001</sup> < 10<sup>50005</sup> ≤ 10<sup>*n*</sup> < *q*. Exactly, *D*₁₀₀₀₁ has 41 683 digits, and the least *n* with *D*₁₀₀₀₁ ≤ 9·10<sup>*n*</sup> is **41 682**. The bound (4*J* + 3)<sup>*J*+1</sup> alone gives 46 025 (script B).

**Conclusion of A1.** For every *n* ≥ 50 005 the window [*n* + 1, 2*n*] is not constant; with the exact comparison this extends to every *n* ≥ 41 682. This is a Lean-supported paper proof. The only steps outside Lean are §2.3, the cutoff comparison and the final inequality.

### 2.7 How small can *N*₀ be?

The exact constant in the Lean statement is **64*U*²/(*k* + 1)** (`ComplementaryRadixBounds.lean:1600–1601`). The proof first establishes the sharper bound 32*U*²/(4*k* + 2) + 32*U*²/(4*k* + 6) (`hvbound` and `herrbound`, lines 1715–1725) and then weakens it (`hcompare`, lines 1727–1736). With *U* = 81, the contradiction of §2.6 needs the error bound at *J* to be at most 95/2.

| Error bound | Status | Least *J* | *N*₀ from exact *D*<sub>*J*+1</sub> | *N*₀ from (4*J* + 3)<sup>*J*+1</sup> |
|---|---|---:|---:|---:|
| 64*U*²/(*k* + 1), the Lean statement | Kernel-verified | 8840 | 36 374 | 40 213 |
| 32*U*²/(4*k* + 2) + 32*U*²/(4*k* + 6), inside the Lean proof | needs a restated lemma | 2210 | 7765 | 8725 |
| max(*g*(1/4), *g*(4*U*)), defined below | Paper proof, new | 1104 | 3548 | 4028 |
| the two-case bound below | Paper proof, new | 1121 | 3610 | 4097 |
| the brief's *J* = 10 000 | — | — | 41 682 | 46 025 (the brief uses 50 005) |

At *J* = 8839 the Lean bound is 47.5005 > 95/2, so 8840 is optimal for the unchanged statement.

**A sharper bound (proposed refactor; paper proof).** Follow the proof of `pade_general_half_integer` (lines 1603–1703) and put

- *s* = (−1)<sup>*k*</sup>, *a* = −*s*(*N*<sub>*k*</sub>*q* − *D*<sub>*k*</sub>*p*), *b* = *s*(*N*<sub>*k*+1</sub>*q* − *D*<sub>*k*+1</sub>*p*);
- *δ* = *D*<sub>*k*+1</sub>, *r* = *q*/*δ*, *v* = *D*<sub>*k*</sub>/*δ*;
- err = *δe* − *N*<sub>*k*+1</sub> and *Y* = *q*(*qe* − *p*).

Lean proves the identities (`hy`, `hcoord` and `hz`, at lines 1660, 1649 and 1701)

```text
(I1)  Y = s·b·r + r²·δ·err
(I2)  2r = a + b·v
(I3)  Y − s·a·b/2 = s·b²·v/2 + r²·δ·err
```

together with \|*Y*\| ≤ *U*, 1/4 ≤ *r* ≤ 4*U*, *δ*\|err\| < 2/*K*₂ (`hRerr`) and 0 ≤ *v* ≤ 1/*K*₁ (`hv`), where *K*₁ = 4*k* + 2 and *K*₂ = 4*k* + 6. From (I1), as in `hbr` (line 1683), \|*b*\|*r* < *U* + 2*r*²/*K*₂. From (I3),

```text
|Y − s·a·b/2| < g(r) = (U/r + 2r/K₂)² / (2K₁) + 2r²/K₂.
```

Expanded, *g*(*r*) = *α*/*r*² + *β* + *γr*² with *α*, *β*, *γ* > 0. This is convex on *r* > 0, so on [1/4, 4*U*] it is at most max(*g*(1/4), *g*(4*U*)), and it decreases in *k*. At *U* = 81 and *J* = 1104 the maximum is *g*(324) ≈ 47.479 ≤ 95/2; at *J* = 1103 it is 47.522.

A variant that is easier in Lean splits at *r* = 1 and bounds each factor monotonically: (4*U* + 2/*K*₂)²/(2*K*₁) + 2/*K*₂ for *r* ≤ 1, and (*U* + 8*U*/*K*₂)²/(2*K*₁) + 32*U*²/*K*₂ for *r* ≥ 1. It gives *J* = 1121. The script checks (I1)–(I3) as exact linear forms in *e* on 1400 triples (*k*, *q*, *p*), and the convexity bound on 1296 grid points (script D and K).

The bounds 1/4 ≤ *r* ≤ 4*U* are Lean's own (`(D (k+1))/4 ≤ q` and `q ≤ 4 U D (k+1)`). The gain over Lean has two sources: keeping *δ*\|err\| < 2/*K*₂ rather than the weaker *δ*\|err\| ≤ 1 used at line 1690, and bounding the size of *b* together with *r*. The identities are unchanged.

### 2.8 Theorem 2: an explicit floor

Let *n* ≥ 64 with *D*₁₀₀₀₁ ≤ 9·10<sup>*n*</sup>, that is, *n* ≥ 41 682. Suppose *C*(*q*) ≤ *c* = 418/5. Run §§2.2–2.6 with *U* = *c*; since 1 ≤ *c* ≤ 129, `noCoincidence` still applies. Then 257/2 ≤ \|*Z*\| < *c* + 64*c*²/10 001 ≤ 257/2, a contradiction. Hence *C*(9·10<sup>*n*</sup>) > 418/5 ≈ 83.6, equivalently 10<sup>*n*</sup>‖9·10<sup>*n*</sup>*e*‖ > 418/45. The next tenth, 419/5, fails the inequality.

For each *ε* with 0 < *ε* ≤ 255/2, the same argument with *U* = 257/2 − *ε* and *J* = max(10 000, ⌈64(257/2)²/*ε*⌉) gives *C*(9·10<sup>*n*</sup>) > 257/2 − *ε* for every *n* ≥ 64 with *D*<sub>*J*+1</sub> ≤ 9·10<sup>*n*</sup>. This is `euler_decimal_floor_257_halves` with its cutoff exposed. It is a Lean-supported paper proof.

## 3. Appendix A2: the finite cover, rebuilt four ways

| Method | What it computes | Result |
|---|---|---|
| R1 = brief E1 | Binary splitting of *A*<sub>*k*</sub> = *kA*<sub>*k*−1</sub> + 1 with *M* = 30 000, so *A*/*M*! < *e* < (*A* + 1)/*M*!, at 100 010 places | "Tail starts at 50005 with 16 witnesses"; the list equals A2 |
| R2 = brief E2 | Outward-rounded *T*<sub>*k*−1</sub> = 1 + *T*<sub>*k*</sub>/*k* from 1 < *T*₂₀₀₀₀ < 1 + 1/20 000, at scale 10<sup>65056</sup> | Final interval width 1 unit; "passed through n = 65024" |
| R3 (new) | Forward truncated terms *t*<sub>*i*</sub> = ⌊*t*<sub>*i*−1</sub>/*i*⌋ from *t*₀ = 10<sup>65100</sup>, where 0 ≤ 10<sup>65100</sup>/*i*! − *t*<sub>*i*</sub> < 2; the first zero term is at *i* = 17 133, so 10<sup>65100</sup>*e* ∈ (*S*, *S* + 2·17 133 + 3) | Brackets ⌊10<sup>65100</sup>*e*⌋ up to its last 5 digits |
| R4 (new) | *N*₈₈₄₀/*D*₈₈₄₀ < *e* < *N*₈₈₄₁/*D*₈₈₄₁ from the project's Padé columns | Fixes ⌊10<sup>65100</sup>*e*⌋ exactly; equals R1 on all 65 100 digits |

R4 needs the sign (−1)<sup>*k*</sup> of *D*<sub>*k*</sub>*e* − *N*<sub>*k*</sub>. The private `pade_error_formula` (`ClassicalDigitObstructions.lean:166`) writes *D*<sub>*k*</sub>*e* − *N*<sub>*k*</sub> as (−1)<sup>*k*</sup> times a quotient that the private `padeMoment_pos` (line 58) makes positive, so the sign is kernel-verified. It also follows from `pade_error_lt` and `pade_determinant`: *D*<sub>*k*+1</sub>(*D*<sub>*k*</sub>*e* − *N*<sub>*k*</sub>) = 2(−1)<sup>*k*</sup> + *D*<sub>*k*</sub>(*D*<sub>*k*+1</sub>*e* − *N*<sub>*k*+1</sub>), and the last term has absolute value less than 2*D*<sub>*k*</sub>/*D*<sub>*k*+2</sub> < 2. The script also uses the R1 enclosure to measure the sign and the bound \|*D*<sub>*k*</sub>*e* − *N*<sub>*k*</sub>\| < 2/*D*<sub>*k*+1</sub> for *k* ≤ 300, and checks that the R1 interval lies inside the R4 interval. R1 and R2 use only *e* = Σ 1/*i*!.

The brief's two blocks were also replayed verbatim on Hail in both modes. E1 printed 249 bytes, SHA-256 `dd291a3df9a174cfa9d1fabe253f9d396bdb776c65e5a93d94dfb2c4a822a6a4`. E2 printed 52 bytes, SHA-256 `9da3a07d3b4d3f6cf5943831665b1892b9ebdfd7267d6e94b9ec60b20df74099`.

**The sixteen triples.** A change at *j* covers every *n* with ⌈(*j* + 1)/2⌉ ≤ *n* ≤ *j* − 1. In Lean the witness is `j - 1`, and the window test `n ≤ j - 1 ∧ j < 2 * n` is the same condition. *M*<sub>*j*</sub> is the least *M* with *M*! ≥ 10<sup>*j*+3</sup>; for each triple, that single enclosure already decides ⌊10<sup>*j*+1</sup>*e*⌋ (script J).

| *j* | *d*<sub>*j*</sub> *d*<sub>*j*+1</sub> | Covers *n* | Lean index | *M*<sub>*j*</sub> |
|---:|:---:|---|---:|---:|
| 3 | 8 2 | 2 | 2 | 10 |
| 5 | 8 1 | 3–4 | 4 | 12 |
| 9 | 8 4 | 5–8 | 8 | 15 |
| 17 | 3 5 | 9–16 | 16 | 22 |
| 33 | 2 4 | 17–32 | 32 | 33 |
| 65 | 2 4 | 33–64 | 64 | 53 |
| 128 | 9 6 | 65–127 | 127 | 87 |
| 255 | 4 8 | 128–254 | 254 | 148 |
| 509 | 1 5 | 255–508 | 508 | 259 |
| 1017 | 4 3 | 509–1016 | 1016 | 458 |
| 2033 | 7 8 | 1017–2032 | 2032 | 821 |
| 4065 | 2 3 | 2033–4064 | 4064 | 1486 |
| 8129 | 8 2 | 4065–8128 | 8128 | 2712 |
| 16257 | 4 3 | 8129–16256 | 16256 | 4983 |
| 32513 | 5 9 | 16257–32512 | 32512 | 9211 |
| 65025 | 4 9 | 32513–65024 | 65024 | 17116 |

The ranges run contiguously from 2 to 65 024. The tail starts inside the last range, with overlap 50 005–65 024 (or 41 682–65 024).

Independently of the list, the script tests every 2 ≤ *n* ≤ 65 024 directly. The first change after position *n* always lies in (*n*, 2*n*), at most 5 places later. At *n* = 1 the digit window is the singleton `[2, 2]` (no candidate transition pair) and no triple covers it. As a finite measurement, the longest constant run among *d*₁, …, *d*₆₅₀₉₉ has length 5.

The cover is a finite certificate: exact integer arithmetic in Python, not Lean.

## 4. Corollary 3

Let *T*(*N*) count the *j* with 1 ≤ *j* ≤ *N* − 1 and *d*<sub>*j*</sub> ≠ *d*<sub>*j*+1</sub>. Since *d*₁*d*₂*d*₃ = 718, there are changes at *j* = 1 and *j* = 2. Put *j*₀ = 2. Theorem 1 at *n* = *j*<sub>*m*</sub> gives a change *j*<sub>*m*+1</sub> with *j*<sub>*m*</sub> < *j*<sub>*m*+1</sub> ≤ 2*j*<sub>*m*</sub> − 1. So *j*<sub>*m*+1</sub> − 1 ≤ 2(*j*<sub>*m*</sub> − 1), and therefore *j*<sub>*m*</sub> ≤ 2<sup>*m*</sup> + 1.

Now let *N* ≥ 3 and *M* = ⌊log₂(*N* − 2)⌋. Then *j*<sub>*M*</sub> ≤ *N* − 1, so the distinct changes 1, *j*₀, …, *j*<sub>*M*</sub> all count, and *T*(*N*) ≥ 2 + ⌊log₂(*N* − 2)⌋. Script I checks this bound for every 3 ≤ *N* ≤ 65 100, with equality only at *N* = 3 and *N* = 4. It also checks the doubling step along the actual chain of first changes for 58 554 steps.

**Weight.** The order of magnitude is not new. GF-547's eventual window theorem already gives *T*(*N*) ≥ log₂*N* − *C* with an unspecified *C*. Davis's general bound, *C*(*q*) ≫ log log *q*/log *q*, gives the same order through run endpoints, *t*<sub>*m*+1</sub> ≤ 2*t*<sub>*m*</sub> + *O*(log *t*<sub>*m*</sub>). What is new is a constant valid for every *N* ≥ 3 and tight at *N* = 3 and 4.

The window condition together with the changes at positions 1 and 2 gives an optimal bound on the number of changes (paper proof; without the two initial changes, a sequence changing only at 2<sup>*m*</sup> + 1 for *m* ≥ 1 satisfies Theorem 1 yet has zero changes among its first three digits). Take a digit sequence that changes exactly at positions 1 and 2<sup>*m*</sup> + 1 for *m* ≥ 0. It satisfies the conclusion of Theorem 1 for every *n* ≥ 2. For *n* = 2<sup>*t*</sup> with *t* ≥ 1 the change at 2<sup>*t*</sup> + 1 lies in the window. For 2<sup>*t*</sup> < *n* < 2<sup>*t*+1</sup> the change at 2<sup>*t*+1</sup> + 1 does. Yet this sequence has exactly 2 + ⌊log₂(*N* − 2)⌋ changes among its first *N* digits.

In the sampled range the true count is linear: *T*(65 100) = 58 556 (finite measurement).

## 5. Lean 4 blueprint for Wave III (Lean 4.36.0 on Hail)

Nothing in this section has been compiled. The names are proposals.

### 5.1 Placement and access

Create `NormalityChecker/Phase65DecimalEulerEffective.lean` and leave the frozen Phase 64 files unchanged.

```lean
module
public import NormalityChecker.Phase64DecimalEuler
public import NormalityChecker.ConvergenceDynamics
import all NormalityChecker.Phase64DecimalEuler
import all NormalityChecker.ComplementaryRadixBounds
import all NormalityChecker.ClassicalDigitObstructions
```

This follows the `import all` pattern of `Phase64DecimalEuler.lean:5–8`, which note N1 of the Phase 64 R3 review accepted. Add thin public wrappers so that the dependency on private names is explicit and can appear in `Audit.lean`.

| Private declaration | Wrapper to add | Note |
|---|---|---|
| `repeatedBound` | `public theorem decimal_repeated_window_bound` | open/qualify `SimpleNormalityKernel`, `ComplementaryRadixBounds`, `Phase64DecimalEuler`; declare `local notation "D" => padeDenominator` |
| `pade_general_half_integer` | `public theorem pade_lattice_half_integer` | as is |
| `noCoincidence` | `public theorem pade_dyadic_noCoincidence` | as is |
| `coordinates` with B = 257 | `public theorem decimal_coordinates_257` | quantify predecessor `k` directly with `a * D (k + 1) + h * D k = 2 * (9 * 10^n)` (growth and `260 ≤ k + 1` at `k + 1`), keeping `form` and `padePrevious_step` private inside the proof (a public signature mentioning `padePrevious` fails with `lean.unknownIdentifier`) |
| `distInt_eq_abs_integer` | `distInt_eq_abs_int` | as is |
| `pade_lower_bound`, `pade_index_bound` | none | used inside the growth lemma |
| `growth`, `evenFloor` | none; **not usable** (`∀ᶠ`) | replaced by §5.2 |

Internally `coordinates` also uses the private `positiveCoord`, `checked`, `handBound`, `decimalMods`, `noException` and `reject_sound`, and the 16 `decide +kernel` sweeps at lines 555–572. The wrapper inherits them unchanged.

### 5.2 The tail

```lean
theorem padeDenominator_succ_le_pow (k : ℕ) : D (k + 1) ≤ (4 * k + 3) ^ (k + 1)
theorem decimal_growth_explicit {n i : ℕ} (hn : 64 ≤ n) (hi : 0 < i)
    (hD : D i ≤ 4 * (9 * 10 ^ n)) : 129 * (4 * i + 3) < 2 ^ n ∧ 8 * i ^ 2 < 2 ^ (n - 8)
theorem decimal_tail_size {n : ℕ} (hn : 50005 ≤ n) : D 10001 ≤ 9 * 10 ^ n
theorem euler_decimal_window_tail {n : ℕ} (hn : 50005 ≤ n) :
    ∃ j, n ≤ j ∧ j + 1 < 2 * n ∧ wordAt 10 1 (Real.exp 1) j ≠ wordAt 10 1 (Real.exp 1) (j + 1)
```

- **`padeDenominator_succ_le_pow`.** Induction, using *D*<sub>*k*+2</sub> ≤ (4*k* + 7)*D*<sub>*k*+1</sub> (monotonicity) and `pow_le_pow_left`.
- **`decimal_growth_explicit`.** Show `9 * 10^n ≤ 2^(4*n+4)`, so that `pade_index_bound` gives `i ≤ 4*n+7`. Prove `4096 * (22*n)^2 < 2^n` by `Nat.le_induction` from 64, with base case `norm_num` and a `nlinarith` step using `(n+1)^2 < 2*n^2`. Finish with `nlinarith` or `omega`.
- **`decimal_tail_size`.** Use `Nat.pow_lt_pow_left (by norm_num : 40003 < 10^5)`, `← pow_mul` and `Nat.pow_le_pow_right`; this is purely symbolic. Alternatively, `decide +kernel` on `40003^10001 < 10^50005` is a single GMP comparison.
- **`euler_decimal_window_tail`.** Copy `evenFloor` (lines 1209–1250) with `U := 81` and `J := 10000`. Take `hs` from `repeatedBound` (as at line 1370) multiplied by 9, `hJ` from `decimal_tail_size` and `hg` from `decimal_growth_explicit`. Apply `coordinates (B := 257)` at `k+1` and close with `linarith`, using `419904/10001 < 95/2`.

### 5.3 The digit certificates

Do not let the kernel unfold `Nat.factorial` or `padeDenominator`.

1. **Enclosure.** For *M* ≥ 1, *A*<sub>*M*</sub>/*M*! < *e* < (*A*<sub>*M*</sub> + 1)/*M*!, where *A*₀ = 1 and *A*<sub>*M*</sub> = *MA*<sub>*M*−1</sub> + 1. For the lower bound use Mathlib's `Real.sum_le_exp_of_nonneg` with n = *M* + 2. For the upper bound use `Real.exp_bound'` with x = 1 and n = *M* + 1, together with (*M* + 2)/((*M* + 1)!(*M* + 1)) < 1/*M*!. Both lemmas are at `Mathlib/Analysis/Complex/Exponential.lean:244` and `:518` in the Mathlib checkout on Hail. Also prove Σ<sub>*m*≤*M*</sub> 1/*m*! = *A*<sub>*M*</sub>/*M*! by induction.
2. **Fast evaluator.** `affineComp (fuel lo len : ℕ) : ℕ × ℕ` composes *t* ↦ *kt* + 1 for *k* ∈ [*lo*, *lo* + *len*) by halving, by structural recursion on `fuel` (depth at most 15). This is the `interval` function of the brief's E1. Prove once that `(affineComp f 1 M).1 = M!` and `.1 + .2 = A M` whenever `M ≤ 2^f`. This keeps the kernel's recursion depth logarithmic. Evaluating `Nat.factorial 17116` or `A 17116` directly by `decide` risks unfolding `Nat.rec` thousands of levels deep.
3. **Bridge.** The public `ConvergenceDynamics.wordAt_eq_prefix_sub` (line 39), with `intPrefix b x m = ⌊b^m x⌋` (line 20), gives `wordAt 10 1 e i = ⌊10^(i+1) e⌋ % 10`. If `A*10^P/B = (A+1)*10^P/B = H`, then `⌊10^P e⌋₊ = H`. At `P = j + 1` this gives `wordAt 10 1 e (j-1) = H/10 % 10` and `wordAt 10 1 e j = H % 10`.
4. **One lemma per triple.** For example, `e_digits_65025 : wordAt 10 1 (Real.exp 1) 65024 = 4 ∧ wordAt 10 1 (Real.exp 1) 65025 = 9`. Its integer core, `(Aₘ*10^65026/M! = (Aₘ+1)*10^65026/M!) ∧ (Aₘ*10^65026/M!) % 100 = 49` at *M* = 17 116, is checked by `decide +kernel`. Give each triple its own lemma and its own *M*<sub>*j*</sub> from the §3 table. The largest kernel check is then one division of a 130 000-digit integer by a 65 000-digit one. Do not use `native_decide`.
5. **Cover.** Prove `euler_decimal_window_finite (h2 : 2 ≤ n) (h : n < 50005)` with 16 `by_cases` splits by `omega` over the ranges in the table.

The end-to-end statements are:

```lean
theorem euler_decimal_change_all_n {n : ℕ} (hn : 2 ≤ n) :
    ∃ j, n ≤ j ∧ j + 1 < 2 * n ∧ wordAt 10 1 (Real.exp 1) j ≠ wordAt 10 1 (Real.exp 1) (j + 1)
theorem euler_decimal_change_count {N : ℕ} (hN : 3 ≤ N) :
    2 + Nat.log 2 (N - 2) ≤ ((Finset.range (N - 1)).filter
      fun j => wordAt 10 1 (Real.exp 1) j ≠ wordAt 10 1 (Real.exp 1) (j + 1)).card
```

The count works with zero-based indices *i*<sub>*m*</sub> = *j*<sub>*m*</sub> − 1, where *i*₀ = 1 and *i*<sub>*m*+1</sub> ≤ 2*i*<sub>*m*</sub>, plus index 0. The digits *d*₁*d*₂*d*₃*d*₄ = 7182 come from the *j* = 3 certificate, or from `Real.exp_one_gt_d9` and `Real.exp_one_lt_d9`.

### 5.4 Optional: a smaller certificate

The last triples dominate the cost of §5.3 (*M* = 17 116, a 65 029-digit factorial). Script J gives these alternatives.

| Tail lemma | *N*₀ | Triples | Digits through | Largest *M* |
|---|---:|---|---:|---:|
| Lean statement, *J* = 10 000, symbolic bound (**recommended first**) | 50 005 | 16 stated | 65 026 | 17 116 |
| The same with the last triple (50006, 0, 8) | 50 005 | 15 stated + (50006, 0, 8) | 50 007 | 13 527 |
| Lean statement, *J* = 8840, exact *D*₈₈₄₁ | 36 374 | 15 stated + (36374, 8, 9) | 36 375 | 10 180 |
| Restated internal bound, *J* = 2210, symbolic | 8725 | 13 stated + (8725, 5, 4) | 8726 | 2884 |
| Sharp bound, *J* = 1104, symbolic (4419<sup>1105</sup> ≤ 9·10<sup>4028</sup>) | 4028 | 11 stated + (4029, 6, 2), or the first 12 stated | 4030 (4066) | 1474 (1486) |
| Two-case bound, *J* = 1121, symbolic | 4097 | 12 stated + (4097, 7, 3) | 4098 | 1496 |

A sharp variant needs a new lemma, `pade_lattice_half_integer_sharp`. Copy `pade_general_half_integer` and replace lines 1690–1736 with the chain of §2.7. That is an estimated few dozen lines of `nlinarith` work, in return for a certificate about 16 times smaller.

An exact *D*<sub>*J*+1</sub> needs a verified evaluator with bounded fuel, for instance a halving product of the 2×2 recurrence matrices. Do not run `decide` on `padeDenominator 8841` directly, which risks unfolding its two-step recursion to depth 8841.

### 5.5 Risks

- Kernel time and memory for the 65 000-digit `decide +kernel` checks are unmeasured. If they fail, switch to a smaller row of §5.4.
- Recheck the Mathlib lemma names against the pinned Mathlib.
- The wrappers break if a Phase 64 private name changes (R3 note N1).

## 6. Falsification attempts

1. **Block lemma.** Tried *d* = 0 and *d* = 9, terminating and periodic tails, and *L* = 1, where *z* need not be nearest. The bound held in every case, and 81 is attained only at *d* = 9 with *t*′ = 0.
2. **Index shift.** The lattice supplies 2*q* = *aD*<sub>*k*+1</sub> + *bD*<sub>*k*</sub>, which is `form a b (k+1)`. At index *k*, `form a b k` = *aD*<sub>*k*</sub> + *bD*<sub>*k*−1</sub> is a different number, so `coordinates` must be applied at *k* + 1.
3. **Constants.** At *J* = 8839 the Lean bound gives 47.5005 > 47.5, so the argument fails there. The growth inequality fails at *n* = 30, but the tail never needs *n* < 64. The choice *U* = 81 instead of 129 matters only for the lattice error.
4. **Witnesses.** Four exact methods agree, and so does a brute-force pass over every window that does not use the list. The case *n* = 1 fails, as the brief states.
5. **Shorter windows.** This method cannot reach them. A block of length *n* − 1 gives only *C* ≤ 810, which exceeds 257/2.

## 7. Reproduction

```sh
python -I -B scripts/phase65_w1_e1_decimal_effective_opus.py
python -I -B -O scripts/phase65_w1_e1_decimal_effective_opus.py
```

Both runs exit 0 with empty stderr and print 5703 bytes, SHA-256 `a893fe60d7de2e960526be8784ec472e023a98b689bfd5df47bcd0dd322cc357`. The last line is `Z all checks passed; sha256 of the preceding 36 lines 33fe4c0157992d3286707a993ecb77deb3ec162942bf894029faa37df6543c99`.

The runs took 8–10 s each on Windows 11 with CPython 3.13.13. On Hail, with CPython 3.14.4, they took 4–5 s each; the script ran from a temporary directory that was removed afterwards. The script writes LF bytes, so its output does not depend on the platform.

## 8. Next actions

1. **Wave III.** Build §5.2 and §5.3 using the first row of §5.4. Record the time and memory of the `decide +kernel` checks on Hail.
2. **Fallback.** If the 65 000-digit checks are too heavy, formalize the sharp lattice lemma of §2.7 and use the 12-triple row.
3. **Wave II exchange with E2.** The generic conditions used here are 2<sup>*v*</sup> \| *q*, *D*<sub>*J*+1</sub> ≤ *q*, *C*(*q*) ≤ *U* ≤ 129 and the explicit growth of §2.3 with *v* in place of *n*. Only `coordinates` with B = 257 uses *q* = 9·10<sup>*n*</sup>.
4. **Integrator.** If Theorem 1 is registered, label it Lean-supported paper proof + Finite certificate until §5 compiles. No benchmark changes.
