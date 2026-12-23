# Phase 85 · F · Independent review of the synchronized-head study

*Independent cross-provider review by Claude Opus 5.5 acting as an AI reviewer, after the previous reviewer ran out of quota without a report. Reviewed `notes/phase85/Recombination/` at `37e8db6d495fe40b94d1abc1a4c9056a5eb316e1`. Its subtree `8cb1294192554edbc9d1b49f090668417c97d2c4` matches `860efca41449fe6b895fb382b68e2b5cabe5cb51` exactly. The review base is `53326d5876bd9176250d42a14290f761e3d250c9` (tree `ab9c6332026246045941191b9892bada4911d64f`), which differs from the reviewed commit only in `notes/phase85/Results.md`. **Cross-model review is not independent human peer review.** Finite checks establish their stated finite facts only. No benchmark status changes.*

[Dispatch §F](../../docs/phase85-dispatch.md#f--surviving-information-after-recombination) · [Brief §F](../../docs/phase85-common-series.md#f-what-survives-when-every-term-is-restored) · [Package note](../../notes/phase85/Recombination/README.md) · [Checker](../../notes/phase85/Recombination/checker.py) · [LS-41](../../notes/phase84/Logarithm/README.md) · [GF-322](../../docs/results.md#gf-322) · [BA-334](../../docs/barriers.md#ba-334) · [GF-545](../../docs/results.md#gf-545)

## 0. Verdict

**ACCEPT WITH REVISIONS. Disposition: PAUSE, as the stop rule requires.**

The review found no failed implication. Every proved step reconstructs: the consequence for the original digits, the overlap identity, the corrected representatives and seam convention, the character comparison, the equivalence with GF-322, the binary first-maximizer valuation, the binary and ternary denominator and interval estimates, the simultaneous coprime surrogates, and the violated initialized constraint. Both checker modes replay byte for byte on Hail. The builder's verdict stands: the original digits of ln 2 do not advance. The proposed joint count is equivalent to the LS-41 §5 count (1) at the same frequency, so it reduces to D⁺(*k* ln 2; 2) < 1 through GF-322.

The note does not cite the earlier synchronized Taylor–atanh work, so its novelty and comparison need repair before registration. [GF-545](../../docs/results.md#gf-545) ([Phase 63 B1](../../notes/phase63/w1-b1-ln2-heads-sol.md)) already does three things with exactly these two series:

- it synchronizes the literal Taylor and atanh(1/3) heads at unique 2-adic and 3-adic valuation maxima;
- it proves the strict signed difference 0 < *D* < *U*<sub>*M*</sub> and the rigidity of the literal pair, which forces *x* = ln 2;
- it constructs a rational moving-origin translation that preserves the signed difference, both valuations and the cleared numerator modulo every retained lcm.

[GF-172](../../docs/results.md#gf-172) and [GF-182](../../docs/results.md#gf-182) also study the actual Taylor–atanh comparison. The F overlap identity and the common-translation control are therefore not new. The defensible increment is narrower. It is a two-sided version of [BA-334](../../docs/barriers.md#ba-334) (LS-41 §6). At each large scale, separately, coprime surrogates exist for the binary and the ternary series. They keep each exact reduced initial denominator and ⌊*s*/12⌋ protected low digits on each side, together with the literal next blocks. They give overlapping strict tail intervals that meet at the same rational target *d* ∈ {1, 1/3}. The binary side is new arithmetic: the first-maximizer cut *J*, the exact value *v*₂(*Q*₂) = *J* + *v*₂(*J*), and the count of primes in (*J*/2, *J*].

| # | Claim (note section) | Label | Verdict | First failed step | Repair |
| --- | --- | --- | --- | --- | --- |
| 1 | Target count ⇒ lim inf *E*<sub>*N*</sub> ≥ η/(12*k*), D⁺ < 1, both bit frequencies ≥ η/(48*k*) (Intended consequence) | Paper proof (conditional implication) | ACCEPT | none | none |
| 2 | Initialized updates, signed tails with *c*₂ = 2 and *c*₃ = 9/8, synchronized schedule, overlap identity, determinant (Exact overlap) | Paper proof | ACCEPT, not new | none | cite GF-545 §(2) and Phase 63 B1 for the synchronized literal pair |
| 3 | Corrected representative, wrap at exact equality to one, characters test only *h* + *l*, contrast with LS-38 | Paper proof | ACCEPT | none | R3 (state the *d* = 1 seam explicitly) |
| 4 | Joint count ⇔ D⁺(*ka*; 2) < 1, strictly stronger at *k* = 3 | Paper proof via GF-322 | ACCEPT | none | none |
| 5 | Common translation δ = 1 − *a* | Paper proof | ACCEPT, subsumed | none | R1: state that the Phase 63 moving-origin freeze preserves strictly more |
| 6 | Simultaneous surrogates *B*₂, *B*₃ for *d* = 1 and *d* = 1/3, including the binary valuation and size of *Q*₂ (Simultaneous rational controls) | Paper proof | ACCEPT | none | R1, R2, R4 |
| 7 | Hostile limits: carry 1 and 1/2, agreement 0 and 2/3 | Paper proof via LS-41 §4 | ACCEPT | none | R5 (complement wording) |
| 8 | Finite certificate and wrong alignments | Finite certificate | ACCEPT | none | optional R6 |
| 9 | Stop rule and first missing estimate | Scope | ACCEPT WITH REVISION | none | R4 (the determinant is not an extra constraint) |

## 1. Reconstruction

**Consequence for the original digits.** A hit gives ‖*k*2ⁿ ln 2‖ ≥ 1/8 − *k*(2/3)<sup>*M*</sup>/*R*, because for *n* < *M* the errors satisfy

~~~math
2^n e_3(R) < \frac{2^M}{4(R+2)3^R} \le \frac{(2/3)^M}{R},
\qquad
2^n e_2(U) < \frac{2^M}{(U+1)3^R} < \frac{(2/3)^M}{R}.
~~~

This uses 3<sup>*R*</sup> < 2<sup>*U*</sup> < 2·3<sup>*R*</sup>, *R* ≥ *M* and *U* + 1 > *R*. Retaining the first *M* terms for *M* ≤ *N* < 3*M* gives lim inf *A*<sub>*N*</sub>(*k* ln 2) ≥ η/24. Then ‖*kx*‖ ≤ *k*‖*x*‖ gives *A*<sub>*N*</sub>(ln 2) ≥ η/(24*k*). LS-41 §3 converts this into *E*<sub>*N*</sub> = 2*A*<sub>*N*</sub> + *o*(1) ≥ η/(12*k*), and the bit frequencies are at least lim inf *E*<sub>*N*</sub>/4. Conversely, GF-322 gives a positive lower density of changes for *k* ln 2. At each change the phase lies in [1/4, 3/4), so both heads clear 1/8 eventually. All constants agree with the note.

**Overlap.** The tails satisfy *f*(*s* + *q* − 1) < *e*<sub>*q*</sub>(*s*) < *c*<sub>*q*</sub> *f*(*s* + *q* − 1) strictly. The ratio bounds 1/(*s*+1) for *q* = 2 and 1/9 for *q* = 3 are checked. The cleared constraint *DP* = *Q*Σ is integral, because *iq*<sup>*i*</sup> divides *q*<sup>*s*</sup> lcm. *X* − *Y* = *e*₃ − *e*₂ and *P*₂*Q*₃ − *P*₃*Q*₂ = *Q*₂*Q*₃(*e*₃ − *e*₂) are definitional. The character bound 2π(|*h*| + |*l*|) · max scaled error follows from |e<sup>*iu*</sup> − e<sup>*iv*</sup>| ≤ |*u* − *v*|. The second head therefore supplies only the same unknown phase twice, as the note says and as GF-545 already shows for the literal pair.

**Binary valuation.** Every *i* < *T* − log₂ *T* has *i* + *v*₂(*i*) < *T*, so *T* − log₂ *T* ≤ *J* ≤ *T*. As the *first* maximizer, *J* has *i* + *v*₂(*i*) strictly smaller for every *i* < *J*. The term at *J* uniquely minimizes the valuation, so *v*₂(*Q*₂) = *J* + *v*₂(*J*) and *P*₂ is odd. When *J* ≥ 12, the congruence *B*₂ ≡ *P*₂ (mod 2<sup>⌊*J*/12⌋</sup>) makes *B*₂ odd. Coprimality then costs one class per odd prime divisor.

**Denominator and interval sizes.** The binomial argument is correct. For primes in (2*m*/3, *m*], ⌊2*m*/*p*⌋ = 2⌊*m*/*p*⌋. Primes up to √(2*m*) cost at most √(2*m*) log(2*m*). The upper bound for θ(2*m*/3) leaves (*J*/3) log 2 − *o*(*J*) for primes in (*m*, 2*m*] ⊂ (*J*/2, *J*], and each of these divides *Q*₂. The difference *U* − *J* ≤ *T*/12 + log₂ *T* + *O*(1) = *J*/12 + *O*(log *J*) gives log₂ *L* ≥ *J*/6 − *o*(*J*). The ternary side is literally LS-41 §6 with *a* replaced by *d*. Both feasibility problems are integer problems for the same fixed *d*, so the inclusion–exclusion argument needs no independence.

**The *d* = 1 boundary.** The restored heads lie strictly below 1, at distance between *f* and *c*<sub>*q*</sub> *f*. Hence {*k*2ⁿ*X*′} = 1 − *k*2ⁿ*e*′ ∈ (7/8, 1), and the circle distance is below 1/8 for *k* = 1 and *k* = 3. The checker's test `1/8 ≤ t % 1 ≤ 7/8` is the circle distance, and it is inclusive as in the note. The corrected representative *r*/*Q* + *k*2ⁿ*e*′ equals 1 *exactly* at every start. The floor convention "a wrap even at exact equality to one" is therefore used at every row of this control and returns 0 = {*k*2ⁿ·1}. With the same *z*, the pair (*z*, 1 − *z*) has *u* + *v* = 1 exactly, so the carry is 1, the bit is 0 and the bits disagree. The LS-41 §4 row for 0 or 1 applies. At *d* = 1/3, both heads clear 1/3 − *o*(1) at *k* = 1 and meet the seam at *k* = 3. The cases are correct as stated.

**Violated constraint.** Since 2/3 < ln 2 < 3/4, |*d* − ln 2| > 1/12, while the tail intervals have width below 2<sup>−*U*</sup>. So *B*<sub>*q*</sub> ≠ *P*<sub>*q*</sub>, and both surrogates violate *DP* = *Q*Σ at their initial cuts. This is the exact initialized constraint that dispatch §F asks for.

## 2. Replay on Hail (finite measurements only)

The raw blobs of the reviewed commit were copied to a fresh `mktemp -d` directory on Hail (Linux 7.0.0-43, Python 3.14.4). The directory was removed afterwards. `git archive` was avoided because `core.autocrlf=true` on the Windows host turns `expected_output.txt` into CRLF. An archive replay compares that CRLF copy, so it fails at byte 30 for reasons unrelated to the package.

~~~sh
set -o pipefail
python3 -I -B checker.py | cmp - expected_output.txt      # rc 0
python3 -I -B -O checker.py | cmp - expected_output.txt   # rc 0
~~~

| File | SHA-256 |
| --- | --- |
| `checker.py` | `db0bba8f2ee713f48b01b4a28e6e60d85c619260f50c26783789f84850c8a1c4` |
| `expected_output.txt` and stdout of both modes | `16ea762d45e1df0caad80be41327f03a3627525671fbe6660f5a163479eec9cc` |

The checker raises through `check()`, not `assert`, so `-O` drops no checks. A full run takes 0.15 s.

A separate reviewer script was run on Hail and is not committed. It rebuilt the heads by the gcd-reduced update and compared them with a 4000-digit `Decimal` value of ln 2. It found:

- *v*₂(*Q*₂) = *J* + *v*₂(*J*), *P*₂ odd, *v*₃(*Q*₃) = *M* + *j* and 3 ∤ *P*₃ for *j* = 1, …, 7;
- *T* − log₂ *T* ≤ *J* ≤ *T*, and *U* − *J* ∈ {1, 1, 6, 10, 33, 99, 291} against *J*/12;
- log₂ *L* − *J*/6 ≥ 4.8 for *j* ≥ 2, with log₂ *L* = 155.0 and 476.1 at *M* = 81 and 243. The binary prime count is very conservative: log₂ *Q*₂ exceeds *J* + *J*/3 by 140.5 and 422.9 bits;
- the determinant identity holds to 10<sup>−3000</sup>;
- the strict tail bounds hold for both literal final heads with *M* ≤ 729;
- the literal-head hit counts at *k* = 1 and 3 equal the counts for the true phases of ln 2: (57, 65) at 81, (180, 187) at 243 and (558, 542) at 729.

The 81 and 243 counts match the note. At *j* = 1 the binary interval is shorter than one (log₂ *L* < 0) and ⌊*J*/12⌋ = 0, consistent with "sufficiently large".

## 3. Required repairs

**R1 · Prior work.** In the opening paragraph and §Simultaneous rational controls, cite [GF-545](../../docs/results.md#gf-545) ([Phase 63 B1](../../notes/phase63/w1-b1-ln2-heads-sol.md)), [GF-172](../../docs/results.md#gf-172), [GF-182](../../docs/results.md#gf-182), [BA-288](../../docs/barriers.md#ba-288) and [BA-294](../../docs/barriers.md#ba-294) as the existing Taylor–atanh studies. State that the synchronized literal pair, its strict signed difference and its rigidity are GF-545 (2). State that the Phase 63 moving-origin freeze, which preserves the signed difference, both valuations and the cleared numerator modulo every retained lcm, subsumes the δ-translation control. Replace "This extends the one-cut control in LS-41 §6 to a pair" with a claim scoped to the increment in §0: two-sided coprime surrogates that keep each exact reduced initial denominator, linearly many protected digits on each side and the literal blocks. Name [BA-334](../../docs/barriers.md#ba-334) as the registered one-cut barrier.

**R2 · Decoupling.** State explicitly that the two surrogate problems are independent one-series problems tied only by the common *d*. Interval overlap then holds automatically and adds no constraint. The obstruction is per scale. It does not cover cross-scale updates, final reduced denominators, numerator information beyond ⌊*s*<sub>*q*</sub>/12⌋ digits, restored blocks longer than about *s*/12, or the per-start synchronized schedule for general *b*. "At every large scale" (line 11) should read "at each sufficiently large scale *M* = 3<sup>*j*</sup> separately", matching Results.md.

**R3 · The *d* = 1 seam.** After "For *d* = 1 neither restored head has any hits", add one sentence. At *d* = 1 the corrected representative equals one exactly at every start, so the wrap convention, not circle distance alone, is what returns phase 0.

**R4 · Next test (line 217).** The literal determinant follows from the two literal updates and gives no further information about ln 2. Rephrase it. Any gain must come from exact initialized updates on at least one side, carried across scales. The precise next test is single-series. Find the largest restored block length, or the protected depth, at which BA-334-type coprime surrogates for *d* ∈ {1, 1/3} still exist. Then decide whether their disappearance beyond that threshold can yield a quantitative count of guarded hits, rather than only the GF-545 rigidity *x* = ln 2.

**R5 · Complements (line 143).** "The latter complement need not be a subsum" implies that the first one is a subsum. Neither 1 − *z* nor 1/3 − *z* is the complementary subsum ln 2 − *z*. Write "Neither complement *d* − *z* is the complementary subsum. Both are real complements as in LS-41 §1."

## 4. Optional repairs

- **R6.** Add the exact checks *v*₂(*Q*₂) = *J* + *v*₂(*J*) and *v*₃(*Q*₃) = *M* + *j* to `checker.py`, since the checker currently tests only *q*<sup>*s*</sup> | *Q*. This changes no output.
- **R7.** Remove the UTF-8 BOM at the start of `README.md`. It is the only Phase 8x note with one. Rename the cleared denominator *D* to avoid a clash with D⁺ and *D*<sub>1,*N*</sub>.

## 5. Registration guidance

After R1–R5, the package may be registered as a narrow **Paper proof** barrier extending BA-334, together with the finite certificate. It names ln 2, so BC-09 may receive its identifier in `registry_ids`, but no status changes. Do not register it as a frequency bound, a discrepancy estimate or an independent arithmetic inequality, and do not describe the overlap identity as new. The all-thin problem and the paused Pell, Stoneham and prime-pool routes are untouched.
