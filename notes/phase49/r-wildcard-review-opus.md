# R-Wildcard-Opus: review of the W2 first-occurrence note

**Targets.** [`notes/phase49/w2-wildcard-astra.md`](w2-wildcard-astra.md) and [`scripts/phase49_w2_wildcard_astra.py`](../../scripts/phase49_w2_wildcard_astra.py), both by Astra (Codex).

**Reviewer.** Claude Opus 5.5 (Anthropic). This is a cross-provider AI review. It is **not** independent human peer review.

**Verdict: Accept with minor fixes.** I found no Critical or Major problems and seven Minor ones. Both theorems are correct as stated. I checked every step of both proofs by hand. Theorem 2's lower bound really is Ω(*b*<sup>*L*</sup>) in log<sub>*c*</sub> *T*, not Ω(*b*<sup>*L*/2</sup>). The claim that `10100000` is the last 8-bit word of *F*, first ending at digit 2<sup>251</sup>, is right. I confirmed it with an independent enumerator that does not use either offset rule. It reads the words directly from the concatenated block strings. The minor findings concern credit for results already in Candidate L, one implicit constant, and labelling.

## 1. The reciprocal Fermat claim: last 8-bit word `10100000` at digit 2<sup>251</sup>

**Conventions.** *F* = 1/3 + 1/5 + 1/17 + ⋯ ≈ 0.596, so *F* has no integer part and its fractional part is *F* itself. *R*<sub>2,2</sub> ≈ 0.404, and 1 − *R*<sub>2,2</sub> = *F* holds by the telescoping identity 1/(*x*+1) = 1/(*x*−1) − 2/(*x*² − 1). Neither expansion ends in a constant tail, because words of every length occur. For example 0<sup>*L*</sup> must occur for *L* beyond any cutoff, which rules out a tail of ones, and 1<sup>*L*</sup> rules out a tail of zeros. So digit *i* of *F* is 1 minus digit *i* of *R*<sub>2,2</sub> for every *i* ≥ 1, and there is no carry at index 0 or 1. Word *u* first ends at position *E* in *F* exactly when its complement 2<sup>*L*</sup> − 1 − *u* first ends at *E* in *R*<sub>2,2</sub>. Positions are 1-based and count the last digit of the word, in the note, in the script and in my checks.

I checked the 1-based convention directly. A brute-force scan of 2<sup>15</sup> digits of *F*, computed from the Fermat series itself with an exact tail enclosure, begins `1001100010010111`. The word `0` first ends at digit 2. The script reports *T* = 8·2⁰ − 6 = 2 at *L* = 1.

**The L = 8 value.** At *L* = 8 the least *s* ≥ 2 with 2<sup>*s*−1</sup> ≥ 10 is *s* = 5, so *M* = 32. The script gives (*h*, *t*) = (246, 0) for the *R*-word 255 − 160 = 95 = `01011111`. The endpoint is 32 · 2<sup>246</sup> = 2<sup>251</sup>.

**Could `10100000` appear earlier?** No. I wrote an independent enumerator that does not use rule 1 or rule 2. It relies only on the aligned-block description, which I verified by hand (§2) and numerically (§3). For each height *h* ≤ *H* it takes the first block of that height, *n* = *c*<sup>*h*</sup>, as the actual digit string of *W* + *h*. It reads every internal window there. It also reads every crossing window against the **actual** strings of the neighbouring blocks *n* − 1 and *n* + 1, with heights ν<sub>*c*</sub>(*n* ± 1) computed rather than assumed. This covers every possible first occurrence:

- An internal window in a block of height *h*′ already occurs at the same offset in block *c*<sup>*h*′</sup>, which is no later.
- Two consecutive blocks cannot both have positive height, so every pair of neighbouring heights first appears at a boundary of the form (*c*<sup>*k*</sup> − 1, *c*<sup>*k*</sup>), (*c*<sup>*k*</sup>, *c*<sup>*k*</sup> + 1) or (1, 2).

The enumerator confirms that `10100000` is the unique last word, ending at exactly 2<sup>251</sup>. The next two words are `10101000`, ending at 2<sup>243</sup>, and `10110000`, ending at 2<sup>235</sup>. A carry seam cannot produce an earlier hit, because the crossing windows were read from the true neighbouring strings.

## 2. The universal theorems for every *b*, *c* ≥ 2

### Theorem 1 (exact first endpoints): correct

- **Prefix lemma.** *c*<sup>*i*</sup> ≥ 2*i* gives *R* ≤ Σ 1/(4<sup>*i*</sup> − 1) ≈ 0.4206 ≤ 4/9. The tail bound 1/((*Q* − 1)(1 − *Q*<sup>−2</sup>)) ≤ 16/45 at *Q* ≥ 4 is right. The sum 4/9 + 16/45 = 4/5 < 1, so the first *c*<sup>*j*</sup> digits are exactly *w*<sub>*j*</sub>.
- **Aligned blocks.** (*Q*<sup>*c*<sup>*J*</sup></sup> − 1)/(*Q*<sup>*c*<sup>*i*</sup></sup> − 1) adds 1 at base-*Q* exponents divisible by *c*<sup>*i*</sup>. Since *c*<sup>*i*</sup> divides *c*<sup>*J*</sup>, these are the left-numbered positions *n* with *c*<sup>*i*</sup> dividing *n*. So block *n* is *W* + ν<sub>*c*</sub>(*n*) for *n* ≤ *c*<sup>*J*</sup>.
- **Margin.** *W* = (1 + *q* + ⋯ + *q*<sup>*c*−1</sup>)*w*<sub>*s*−1</sub> + 1 is right, because *s* ≥ 2 makes *w*<sub>*s*−1</sub> well defined. Its low *P* digits are *w*<sub>*s*−1</sub> + 1. We have *w*<sub>*s*−1</sub> + 1 + *J* ≤ (4/9)(*q* − 1) + 1 + *q*/4 < *q*. So raising the height changes only the last *P* digits. The top *M* − *P* = (*c* − 1)*P* ≥ *L* + 2 digits are common to all blocks. This is the fact that makes the right-hand part of a crossing window constant.
- **Rule 1.** The window at offset *d* has value ⌊(*W* + *h*)/*b*<sup>*d*</sup>⌋ mod *b*<sup>*L*</sup>. It equals *v* exactly when (*W* + *h*) mod *b*<sup>*L*+*d*</sup> lies in [*v b*<sup>*d*</sup>, *v b*<sup>*d*</sup> + *b*<sup>*d*</sup> − 1]. That interval does not wrap around. Counting up from outside it, the first entry is its left endpoint, so the least height is (*v b*<sup>*d*</sup> − *W*) mod *b*<sup>*L*+*d*</sup>. The *h* = 0 case is handled separately, as it must be.
- **Rule 2.** The right-hand *r* < *L* digits of a crossing window are the top digits of *W* in every block. The left-hand part is (*W* + *h*) mod *b*<sup>*L*−*r*</sup>, so the least height is (⌊*v*/*b*<sup>*r*</sup>⌋ − *W*) mod *b*<sup>*L*−*r*</sup>.
- **First block of a given height.** Any *n* with ν<sub>*c*</sub>(*n*) = *h*′ satisfies *n* ≥ *c*<sup>*h*′</sup>, so the least eligible height gives the earliest block. This holds for composite *c* too.
- **Cutoff and ordering.** Rule 1 at *d* = 0 always gives a height at most *H*, so *E*(*v*) ≤ *M c*<sup>*H*</sup>. Any window in block *c*<sup>*H*</sup> + 1 or later, or crossing boundary *c*<sup>*H*</sup>, ends after *M c*<sup>*H*</sup>. Hence only the carry-free range is used. Offsets lie in [−(*M* − *L*), *L* − 1], a spread of *M* − 1. Since *M c*<sup>*h*+1</sup> − *M c*<sup>*h*</sup> ≥ *M*, ordering endpoints is the same as ordering the pairs lexicographically.

**Edge cases.** My independent enumerator agreed with the script's `first_end` on **every word** in each of the following cases, 4,002 words in all. The 0<sup>*L*</sup> and (*b* − 1)<sup>*L*</sup> words were included in every row. I found no mismatches.

| (*b*, *c*) | Lengths tested |
| --- | --- |
| (2, 2) | 1 ≤ *L* ≤ 10 |
| (2, 3) | *L* ≤ 8 |
| (2, 4) | *L* ≤ 7 |
| (3, 2) | *L* ≤ 5 |
| (3, 3) | *L* ≤ 4 |
| (4, 2) | *L* ≤ 4 |
| (5, 4) | *L* ≤ 3 |
| (2, 7) | *L* ≤ 5 |
| (6, 6) | *L* ≤ 2 |
| (10, 2) | *L* ≤ 2 |

A separate run also agreed on every word at (2, 2) for *L* = 13 and 14.

### Theorem 2 (log<sub>*c*</sub> *T* = Θ(*b*<sup>*L*</sup>)): correct, and the lower bound really is Ω(*b*<sup>*L*</sup>)

- **Words that can cross a boundary.** A crossing window ends in the length-*r* prefix of *W* for some 1 ≤ *r* < *L*, which leaves at most Σ *b*<sup>*L*−*r*</sup> = (*b*<sup>*L*</sup> − *b*)/(*b* − 1) candidate words.
  - For *b* ≥ 3 this is at most *b*<sup>*L*</sup>/2.
  - For (2, 2), *w*<sub>2</sub> = 15 · (1/3 + 1/15) = 6 = `0110`. A word ending in `0110` already ends in `0`, so the *r* = 4 term is redundant. At least 2<sup>*L*−4</sup> + 2 words remain, which uses *L* ≥ 5.
  - For *b* = 2 and *c* ≥ 3, *w*<sub>1</sub> = 1 is padded to *c* ≥ 3 digits and begins `00`, so the *r* = 2 term is redundant.

  In every case at least *b*<sup>*L*</sup>/16 words can occur only inside a block.
- **Counting internal words.** Through digit *M c*<sup>*j*</sup> every block height is at most *j*. The *j* + 1 consecutive integers *W* + *h* give at most ⌊*j*/*b*<sup>*d*</sup>⌋ + 2 distinct values of ⌊(*W* + *h*)/*b*<sup>*d*</sup>⌋. Summing over 0 ≤ *d* ≤ *M* − *L* gives at most 2*M* + *jb*/(*b* − 1) internal words. Words that cross the right edge of block *c*<sup>*j*</sup> end after *M c*<sup>*j*</sup>, so they are correctly left out.
- **The lower bound.** At *j* = ⌊*b*<sup>*L*</sup>/64⌋, using *b*/(*b* − 1) ≤ 2, at least *b*<sup>*L*</sup>/32 − 2*M* words are still missing. So log<sub>*c*</sub> *T* ≥ ⌊*b*<sup>*L*</sup>/64⌋ once *b*<sup>*L*</sup>/32 − 2*M* > 0. This is a **linear-in-*b*<sup>*L*</sup>** lower bound on log<sub>*c*</sub> *T*, with no square root anywhere. It comes from an occupancy count, not a pigeonhole on levels, which is why it avoids Candidate L's *K*<sup>2</sup> support growth.
- **The upper bound.** Rule 1 at *d* = 0 gives *T* ≤ *M c*<sup>*b*<sup>*L*</sup>−1</sup>.
- **The limit.** Together the bounds give log<sub>*b*</sub> log<sub>*c*</sub> *T* = *L* + *O*(1), hence the stated limit.

**Numerical check of the counting bound, using the enumerator.** I found no violations of *b*<sup>*L*</sup>/16 − *jb*/(*b* − 1) − 2*M* in any of these runs:

- (2, 2) for *L* = 11 to 14, at a spread of *j* values;
- (3, 2) at *L* = 6, (2, 3) at *L* = 10, (3, 3) at *L* = 6 and (4, 2) at *L* = 5, each sampled at 200 values of *j*.

At (2, 2) and *j* = 2<sup>*L*</sup>/64 the true missing counts are 3,531 at *L* = 12 and 14,130 at *L* = 14. The proved bounds are 64 and 448. The bound holds with a large margin.

### Comparison with Candidate L and Phase 45

- Candidate L v2, Theorem D(a) and Corollary `cor:wait`, gives *T*<sub>*L*</sub> ≥ 2<sup>Ω(*b*<sup>*L*/2</sup>)</sup> for every chain. Open problem 3 asks for the exact exponent between 2<sup>Ω(*b*<sup>*L*/2</sup>)</sup> and *c*<sup>*s*+*b*<sup>*L*</sup>−1</sup>. The note states this bound correctly.
- Theorem 2 improves the **lower** bound to log<sub>*c*</sub> *T* ≥ *b*<sup>*L*</sup>/64 − *O*(1) for geometric chains. This settles open problem 3 up to a constant factor in log<sub>*c*</sub> *T*. This is new relative to the repository.
- I searched `docs/registry/*.toml`, `docs/atlas/barriers.toml` and the notes from Phases 43–48. None of them contains an Ω(*b*<sup>*L*</sup>) bound or a first-occurrence formula for *R*<sub>*b*,*c*</sub>. GF-298 explicitly lists "the exact exponent in the waiting-time bound" as not claimed.
- Phase 45 §3.2 and §4 give exact counts over arbitrary prefixes and the complemented Fermat counts. They give no minimal endpoint. The note's comparison is accurate.

## 3. Audit of `scripts/phase49_w2_wildcard_astra.py`

**Static audit.** The script uses only `Fraction`, integers, `//`, `%` and `divmod`. It has no floats, no true division, no `math` calls and no `assert`. It checks conditions with `require`, which raises `RuntimeError`, so `-O` cannot strip any of them. It runs nothing at import time, because the entry point is under a `__main__` guard.

**Circularity.**
- `check_formula` is not circular. `seed()` builds *W* from the recurrence used in the proof. The comparison digits come from `rational_prefix`, which uses only the defining series and an exact tail bound. The tail bound Σ<sub>*m*≥1</sub> 1/(*a*<sup>*m*</sup> − 1) ≤ *a*/(*a* − 1)² < 2/*a* holds for *a* ≥ 4.
- The test compares each predicted endpoint, or the predicted absence beyond 4,096 digits, with the scan.
- The counts are right. 6,181 = 3 · 62 + 2 · 363 + 1,364 + 3,905.
- The Fermat complement check computes the Fermat series independently of the *R* series.
- The "complete binary threshold for 1 ≤ *L* ≤ 12" is an **evaluation of the formula**, not an independent digit check. The note frames it that way, as "finite evaluation of the formula".

**Runs on Windows.**

| Run | Exit status | stdout |
| --- | --- | --- |
| `python -B` | 0 | 511 bytes |
| `python -B -O` | 0 | 511 bytes, identical (`cmp`) |

The SHA-256 of stdout is `52ae902736bb51888622118b4fa933757050a9dbe4da5e8555d2d999b0c6d4fb`, which matches the note. The runtime is under 1 second.

**My independent checks.** I ran these as stdin heredocs and saved no files.

1. **Block lemma on true prefixes.** For nine (*b*, *c*, *L*, *J*) cases I split *w*<sub>*s*+*J*</sub> into *M*-digit blocks and checked that each block equals *W* + ν<sub>*c*</sub>(*n*). The cases include (2, 2, 8, *J* = 4), (5, 4, 1, 2) and (2, 5, 3, 1). All passed.
2. **Context enumerator against `first_end`.** As described in §1 and §2, with 0 mismatches.
3. **Direct scan of the Fermat series.** I computed 2<sup>15</sup> digits of *F* from the Fermat series with an exact enclosure. Every prediction for *L* ≤ 8 agrees with the scan, including absences.
   - The predicted *E*(0⁴) = 2048 and *E*(1⁴) = 17 are observed directly.
   - At *L* = 5, *E*(1⁵) = 4097 is observed, just beyond the script's own 4,096-digit window.
   - At *L* = 5 the word 0⁵ is correctly absent, since its prediction is 16 · 2<sup>20</sup> − 2.
4. **The §4 example at *L* = 4.** *W* = 26472 = `0110011101101000`. The internal heights for *d* = 0, …, 12 are exactly 7, 22, 20, 16, 136, 120, 88, 24, 1944, 5784, 5272, 4248 and 34968. No crossing suffix matches *v* = 15. The other 15 Fermat words end by digit 34. Every claim in the example holds.

## 4. Findings

**Critical: none.**

**Major: none.**

**Minor.**

- **m1 (credit for the upper bound).** §2 says "Rule 1 supplies the upper bound", and the abstract presents Θ as new. The upper bound *M c*<sup>*b*<sup>*L*</sup>−1</sup> = *c*<sup>*s*+*b*<sup>*L*</sup>−1</sup> is already in Candidate L open problem 3. *Repair:* say that the upper bound coincides with Candidate L's, and that the new content is the matching lower bound and the exact endpoint formula.
- **m2 (credit for the aligned-block lemma).** The aligned-block lemma is Candidate L Theorem B(c), whose condition *w*<sub>*k*</sub> + *J* < *B*<sub>*k*</sub> holds here with room to spare. The note's real addition is the margin refinement: only the last *P* digits change, so the top *M* − *P* ≥ *L* + 2 digits stay fixed. §3 says "carry-free block description at bounded depth", which slightly understates the overlap. *Repair:* cite B(c) for the block form, and credit only the margin refinement as new.
- **m3 (wording about open problem 3).** "The limit identifies the exponent asked for in Candidate L's open problem 3" can be read as solving the problem. The problem asks for the *exact* exponent, and the constant in log<sub>*c*</sub> *T* / *b*<sup>*L*</sup> is still open, as the note itself says. *Repair:* "settles open problem 3 up to a constant factor in log<sub>*c*</sub> *T*", or "determines the double-exponential order".
- **m4 (implicit threshold).** "For all sufficiently large *L*" in Theorem 2 can be made explicit. The specialization holds once *b*<sup>*L*</sup> ≥ 128*M*, and *b*<sup>*L*</sup> ≥ 128*c*²(*L* + 2) is enough. For (2, 2) this means *L* ≥ 12, where *M* = 32 and the bound is met exactly: 64 ≥ 64. *Repair:* state the explicit condition.
- **m5 (evidence label for the headline claim).** The claim "last word `10100000` at 2<sup>251</sup>" is a Paper proof (Theorem 1) plus an exact evaluation of the formula. Nobody observed it in the digits. §4 headlines it under **Finite certificate**. *Repair:* label the *L* ≥ 5 thresholds "exact evaluation of the Paper-proof formula". Reserve **Finite certificate** for the 4,096-digit series comparisons.
- **m6 (verifier coverage).** The verifier does not test Theorem 2's counting bound. Its formula test has no case with *c* ≥ 5 or *b* ≥ 6, and it never compares the formula with digits beyond 4,096. *Suggestion:* add a short context enumerator, like the one in §1, that checks every word for a few larger (*b*, *c*, *L*) and checks the missing-word bound at several *j*. My runs found no failures in either test.
- **m7 (terse justifications).** Three points need a few more words:
  - "The endpoint result already gives every word for *R*<sub>2,2</sub>, ruling out an eventually constant digit tail" needs "for every *L*". Otherwise it could be cited instead: Candidate L Theorem F gives digit *k* mod 2 at position 2<sup>*k*</sup>.
  - "Every possible earlier hit … crosses one of their boundaries" should exclude boundary *c*<sup>*H*</sup>, since windows crossing it end after *M c*<sup>*H*</sup>.
  - "First endpoints take *O*(*L*) candidate positions" is correct. It is worth saying that the count is *M* < *c*²(*L* + 2).

## 5. Scope statement

Theorems 1 and 2 are **Paper proofs**. Neither has a Lean formalization. The 4,096-digit and 2<sup>15</sup>-digit comparisons are **Finite certificates**. *R*<sub>*b*,*c*</sub> and *F* are not in the fixed 50-constant roster, so no benchmark status changes. This review is a cross-provider AI review (Anthropic reviewing OpenAI/Codex work). It is not independent human peer review.
