# A cylinder one digit short of a named place

No specified digit of *e*, √2, *φ*, ln 2, or *π* is proved here to occur infinitely often in any integer base at least 3. No new nonnormality statement and no new discrepancy bound for any one of those orbits is proved either.

What is proved is a boundary between two data. A finite continued-fraction prefix of *φ*, in every integer base *b* ≥ 3, determines fewer than one fractional digit per partial quotient on average from the beginning, and the next digit is not constant on that prefix. The same counting bound holds for √2 once *b* ≥ 6, and it already fails for √2 in bases 3, 4, and 5. Separately, the standard factorial bounds on the tail of *e* leave the first undecided base-*b* digit ambiguous, including at a stage where the tail’s own leading digit is unique. In each case the two values are realized by explicit rationals that satisfy every hypothesis the argument used.

Evidence for the three theorems below is a paper proof. The accompanying script is a finite certificate for the worked examples and for the range checks named at the end. It is not a proof of any unbounded statement beyond those theorems.

## Notation

The golden ratio is *φ* = (1 + √5) / 2. It satisfies *φ*² = *φ* + 1, and 1 < *φ* < 2. The Fibonacci sequence is *F*₁ = 1, *F*₂ = 1, and *F*ₙ = *F*ₙ₋₁ + *F*ₙ₋₂. The base-*b* digits in this note are the greedy digits: the integer digit is ⌊*x*⌋, and the later digits are read from the orbit *x* ↦ *b x* by taking the integer part at each step and keeping the fractional part. On a half-open cylinder [*k* *b*⁻ᵐ, (*k* + 1) *b*⁻ᵐ) those *m* fractional digits, after the integer part has been removed, are constant.

Let *J* be a nonempty open interval contained in some cylinder [*k*, *k* + 1). Write *m*(*J*) for the largest integer *m* ≥ 0 such that *J* lies in a cylinder [*a* *b*⁻ᵐ, (*a* + 1) *b*⁻ᵐ). The maximum is finite because |*J*| > 0. The digit in place *m* + 1 is

⌊*b*^{m+1} *x*⌋ − *b* ⌊*b*^m *x*⌋.

It is constant on each child cylinder of depth *m* + 1.

**Lemma 1.** *b*^*m*(*J*) ≤ 1 / |*J*|. The digit in place *m*(*J*) + 1 takes at least two values on *J*.

The first claim is the comparison of lengths: a cylinder of depth *m* has length *b*⁻ᵐ. For the second, maximality puts *J* inside one depth-*m* cylinder and outside every child of depth *m* + 1. An open interval is connected, and those children partition the parent, so *J* meets two adjacent children. Those children carry two different digits in place *m* + 1. When the interval under study is the fractional part of a cylinder inside (1, 2), place *m* + 1 is a fractional digit.

Continued-fraction cylinders are the usual ones. With the initialization *p*₋₂ = 0, *p*₋₁ = 1, *q*₋₂ = 1, *q*₋₁ = 0 and

*p*ₖ = *a*ₖ *p*ₖ₋₁ + *p*ₖ₋₂,    *q*ₖ = *a*ₖ *q*ₖ₋₁ + *q*ₖ₋₂,

every real whose first partial quotients are *a*₀, …, *a*ₙ has the form (*α* *p*ₙ + *p*ₙ₋₁) / (*α* *q*ₙ + *q*ₙ₋₁) for some complete quotient *α* > 1. As *α* runs over (1, ∞) this is the open interval with endpoints *p*ₙ / *q*ₙ and (*p*ₙ + *p*ₙ₋₁) / (*q*ₙ + *q*ₙ₋₁). The determinant *p*ₙ *q*ₙ₋₁ − *p*ₙ₋₁ *q*ₙ = (−1)ⁿ⁻¹, proved by the usual one-line induction from the recurrence, makes the length equal to 1 / (*q*ₙ (*q*ₙ + *q*ₙ₋₁)). Call this open interval *C*(*a*₀, …, *a*ₙ). It lies in (1, 2) when *a*₀ = 1 and the later partial quotients are positive, and the cylinders nest when a further partial quotient is appended. Fractional digits are the digits of *x* − 1 on that interval.

## The golden prefixes

**Lemma 2.** *F*ₙ ≤ *φ*ⁿ⁻¹ for every *n* ≥ 1.

This holds for *n* = 1 and *n* = 2. If it holds up through *n* ≥ 2, then

*F*ₙ₊₁ = *F*ₙ + *F*ₙ₋₁ ≤ *φ*ⁿ⁻¹ + *φ*ⁿ⁻² = *φ*ⁿ⁻² (*φ* + 1) = *φ*ⁿ⁻² · *φ*² = *φ*ⁿ.

**Theorem 1.** Let *b* ≥ 3 be an integer. Let *C*ₙ be the open interval of reals whose partial quotients *a*₀, …, *a*ₙ are all equal to 1, and let *m*ₙ be the number of fractional base-*b* digits common to every point of *C*ₙ. The cylinders nest and *m*ₙ is nondecreasing. For every *n* ≥ 0,

*m*ₙ ≤ *n*    and    *m*ₙ < (*n* + 1) log_b(*φ*²),

with log_b(*φ*²) < 1. Equivalently, if *N* = *n* + 1 is the number of partial quotients in the prefix, then *m*ₙ ≤ *N* − 1. Among any initial run of *N* prefixes, at least one adds no new fractional digit, and the proportion that add at least one digit is strictly less than log_b(*φ*²). The digit in fractional place *m*ₙ + 1 is not constant on *C*ₙ.

For this continued fraction, *q*ₙ = *F*ₙ₊₁. The identity *F*ₙ₊₁ + *F*ₙ = *F*ₙ₊₂ then gives

|*C*ₙ| = 1 / (*F*ₙ₊₁ *F*ₙ₊₂).

Lemma 1 supplies *b*^*m*ₙ ≤ *F*ₙ₊₁ *F*ₙ₊₂. Lemma 2 supplies *F*ₙ₊₁ ≤ *φ*ⁿ and *F*ₙ₊₂ ≤ *φ*ⁿ⁺¹, so

*b*^*m*ₙ ≤ *φ*²ⁿ⁺¹ = (*φ*²)ⁿ⁺¹ / *φ*.

The comparison *φ*² < *b* is elementary: *φ*² = (3 + √5) / 2, and (3 + √5) / 2 < 3 if and only if √5 < 3, that is 5 < 9. For every integer *b* ≥ 3 one then has *φ*² < 3 ≤ *b*, hence (*φ*²)ⁿ⁺¹ < *b*ⁿ⁺¹ and

*b*^*m*ₙ < *b*ⁿ⁺¹ / *φ* < *b*ⁿ⁺¹.

Thus *m*ₙ ≤ *n*. Taking *N* = *n* + 1, the prefix that uses *N* partial quotients determines at most *N* − 1 fractional digits. Since *m*ₙ starts at 0 for the single partial quotient *a*₀ = 1 (the fractional interval is (0, 1)) and never decreases, the number of prefixes among the first *N* that strictly increase the depth is at most *m* of the last one, hence at most *N* − 1, and is strictly less than *N* log_b(*φ*²).

The last sentence of the theorem is Lemma 1 applied to the fractional interval of *C*ₙ. Both digits are carried by points whose partial quotients still begin with those *n* + 1 ones, because both points lie in *C*ₙ.

The bound is special to this unit. The same length computation with a larger fundamental unit need not keep *m* below the number of quotients.

**Theorem 2.** Let *λ* = 1 + √2, and let *D*ₙ be the open interval of reals with partial quotients *a*₀ = 1 and *a*₁ = ⋯ = *a*ₙ = 2. Write *m*ₙ for its common fractional base-*b* depth.

1. For every integer *b* ≥ 2 and every *n* ≥ 0, the digit in place *m*ₙ + 1 is not constant on *D*ₙ.
2. For every integer *b* ≥ 6 and every *n* ≥ 0, *m*ₙ ≤ *n*.
3. The inequality *m*ₙ ≤ *n* is already false for *b* = 3 at *n* = 3: four partial quotients determine four ternary digits.

The split is Lemma 1 again. For the counting bound, the denominators satisfy *q*₀ = 1, *q*₁ = 2, and *q*ₙ = 2 *q*ₙ₋₁ + *q*ₙ₋₂. The root *λ* obeys *λ*² = 2*λ* + 1, and *q*ₙ ≤ *λ*ⁿ. Indeed *q*₀ = *λ*⁰ and *q*₁ = 2 < *λ* because 1 < √2. If the bound holds up through *n* − 1 ≥ 1, then

*q*ₙ = 2 *q*ₙ₋₁ + *q*ₙ₋₂ ≤ 2 *λ*ⁿ⁻¹ + *λ*ⁿ⁻² = *λ*ⁿ⁻² (2*λ* + 1) = *λ*ⁿ.

The inequality is strict for every *n* ≥ 1. It holds at *n* = 1, and if *q*ₙ₋₁ < *λ*ⁿ⁻¹ while *q*ₙ₋₂ ≤ *λ*ⁿ⁻², the recurrence gives *q*ₙ < *λ*ⁿ. Therefore, for *n* ≥ 1,

*q*ₙ (*q*ₙ + *q*ₙ₋₁) < *λ*ⁿ (*λ*ⁿ + *λ*ⁿ⁻¹) = (*λ* + 1) *λ*²ⁿ⁻¹ = √2 · (*λ*²)ⁿ,

where the last step is (*λ* + 1) / *λ* = √2. That rationalization is

(2 + √2) / (1 + √2) = (2 + √2)(√2 − 1) = √2.

Since *λ*² = 3 + 2√2 and 2√2 < 3 (equivalently 8 < 9), one has *λ*² < 6. For every integer *b* ≥ 6,

√2 · (*λ*²)ⁿ < √2 · *b*ⁿ < *b*ⁿ⁺¹,

the first step because *λ*² < *b* and the second because √2 < *b*. The cylinder length is the reciprocal of *q*ₙ (*q*ₙ + *q*ₙ₋₁), so Lemma 1 yields *b*^*m*ₙ < *b*ⁿ⁺¹ and *m*ₙ ≤ *n*. The case *n* = 0 is the interval (1, 2), whose fractional depth is 0.

For the third clause, take *n* = 3. The convergents give the endpoints 17/12 and 24/17, and the fractional interval is (7/17, 5/12), of length 1/204. Then

81 · (7/17) = 567/17 = 33 + 6/17,    81 · (5/12) = 135/4 = 33 + 3/4,

so the interval lies in [33/81, 34/81) and *m*₃ ≥ 4. It does not lie in a single cylinder of length 3⁻⁵, because

243 · (7/17) = 1701/17 = 100 + 1/17,    243 · (5/12) = 405/4 = 101 + 1/4

cross 101. Thus *m*₃ = 4 > 3. The two sides of 101/243 carry ternary digits 1 and 2 in place 5, since both sides have parent digit block 33 at scale 81 and the child integers are 100 and 101.

So a continued-fraction prefix of √2 can buy more than one ternary digit per quotient. It still does not buy the next digit: place 5 is free on *D*₃.

## The factorial enclosure of *e*

Let *s*ₙ = ∑₀≤*k*≤*n* 1/*k*! and, for *n* ≥ 2,

*J*ₙ = ( *s*ₙ + 1/(*n* + 1)! ,  *s*ₙ + 1/(*n* · *n*!) ).

**Lemma 3.** The number *e* lies in *J*ₙ, the width of *J*ₙ is 1/(*n* · *n*! · (*n* + 1)), and *J*ₙ₊₁ ⊂ *J*ₙ. The common depth *m*ₙ of *J*ₙ tends to infinity with *n*, for every fixed integer base *b* ≥ 2.

The tail after *s*ₙ is

*r*ₙ = ∑_{*j*≥1} 1/(*n* + *j*)! = 1/(*n* + 1)! · (1 + 1/(*n* + 2) + 1/((*n* + 2)(*n* + 3)) + ⋯).

The series in parentheses is larger than 1 and smaller than the geometric series ∑_{*t*≥0} 1/(*n* + 1)ᵗ = (*n* + 1)/*n*. Hence

1/(*n* + 1)! < *r*ₙ < 1/(*n* · *n*!),

which is the statement *e* ∈ *J*ₙ. The width is the difference of the endpoints. For the nesting, *s*ₙ₊₁ = *s*ₙ + 1/(*n* + 1)!, so the left endpoint of *J*ₙ₊₁ is already to the right of the left endpoint of *J*ₙ. The right endpoint of *J*ₙ₊₁ is

*s*ₙ + 1/(*n* + 1)! · (1 + 1/(*n* + 1)²).

It lies to the left of *s*ₙ + 1/(*n* · *n*!) because

1/(*n* + 1) + 1/(*n* + 1)³ < 1/*n*,

which rearranges to 1/(*n* + 1)² < 1/*n*, or *n* < (*n* + 1)². The widths tend to zero and both endpoints tend to *e*. The number *e* is not a base-*b* rational, so it lies at a positive distance from the boundary of its depth-*m* digit cylinder. Eventually *J*ₙ is inside that cylinder, and *m*ₙ ≥ *m*. Thus *m*ₙ → ∞: the nested inequalities are a correct digit algorithm.

They are not, at any finite stage, a name for the next digit.

**Theorem 3.** Fix an integer *b* ≥ 2 and an integer *n* ≥ 2. The greedy base-*b* digit in place *m*ₙ + 1 takes at least two values on *J*ₙ. The two values are attained by rational points of *J*ₙ. Those rationals satisfy the same tail inequalities as *e* relative to *s*ₙ. A stable leading digit of the tail interval (1/(*n* + 1)!, 1/(*n* · *n*!)) does not remove the split.

The split is Lemma 1. The witnesses are the midpoints of the two pieces of *J*ₙ on either side of the unique grid point that *J*ₙ crosses at scale *b*^*m*ₙ⁺¹. Both lie in *J*ₙ, so both obey

1/(*n* + 1)! < *x* − *s*ₙ < 1/(*n* · *n*!).

Any deduction that uses only those two inequalities, the value of *s*ₙ, and the base *b* applies to both rationals, which disagree on the digit.

The last clause is the case *n* = 3 and *b* = 3, where the tail’s leading digit happens to be unique and the partial sum even terminates. One has *s*₃ = 8/3 and

*J*₃ = (65/24, 49/18).

The tail interval is (1/24, 1/18). Multiplication by 27 sends it to (9/8, 3/2), which lies in [1, 3) and has leading ternary digit 1, so every positive number between the tail bounds has the same leading digit. Nevertheless *J*₃ crosses a grid point at scale 81:

81 · (65/24) = 1755/8 = 219 + 3/8,    81 · (49/18) = 441/2 = 220 + 1/2,

and 220/81 lies strictly between the endpoints because 65 · 81 = 5265 < 5280 = 220 · 24 and 49 · 81 = 3969 > 3960 = 220 · 18. The midpoints are 3515/1296 and 881/324. At scale 81 they fall at 219 + 11/16 and 220 + 1/4. At scale 27 they both fall in the cylinder of 73, so their ternary digits in the first unstable place are

219 − 3 · 73 = 0,    220 − 3 · 73 = 1.

Thus the enclosure forces a finite prefix, including the stable leading digit of the tail, and still leaves the next digit free. The same split persists after termination has been lost. For *n* = 4 the reduced denominator of *s*₄ is 24, which is divisible by 2, so *s*₄ is not a finite base-3 expansion, while the tail interval still has a unique leading ternary digit and *J*₄ still meets two child cylinders. Unique leading digits of the tail are not a zero-field into which a digit of *e* can be copied, and they do not freeze place *m*ₙ + 1.

## What the two tests rule out

The two mechanisms are different. One uses the series tail of *e*. The other uses the continued-fraction cylinder of a quadratic, with no series and no carry recurrence.

For *e*, the first uncertain implication was that the inequalities 1/(*n* + 1)! < *r*ₙ < 1/(*n* · *n*!) name the base-*b* digit at the first place they do not already share. Theorem 3 says that place is exactly where the implication fails. Passing to a later index only repeats the situation one cylinder deeper: Lemma 3 says the depth tends to infinity, and Theorem 3 says that at every finite index the next digit still splits. The exact series ∑_{*j*≥1} 1/(*n* + *j*)! selects one point of *J*ₙ and thereby computes a digit, but that selection is the expansion of *e* itself. It is not an extra arithmetic constraint.

For *φ*, the first uncertain implication was that the partial quotients, all equal to 1, name a fresh base-*b* digit at every prefix, or at least name the digit in the first undecided place. Theorem 1 says both fail in every base *b* ≥ 3. The prefixes that do add a digit add a piece of the true expansion of *φ*; which symbol appears there is the location of the cylinder, not a symbol fixed by the partial quotients. On the first twelve all-ones prefixes in base 3, the newly determined blocks are 1, then 2, then 1, then 2 0, then 0, then 1. All three ternary digits occur in that finite list. That is a computation of a prefix, not a rule that would force one of them to return forever.

For √2 the counting obstruction is narrower. Theorem 2 keeps the split in every base, keeps the strict shortage of digits when *b* ≥ 6, and shows that the shortage is false in base 3 as early as four partial quotients. The finite certificate also records the same surplus in base 4 at 41 quotients (depth 50) and in base 5 at 41 quotients (depth 43), and records that the inequality *m* ≤ *N* − 1 still holds through 26 quotients in bases 6, 8, 10, and 16. Those range checks are checks of the certificate, not a replacement for the proof of the case *b* ≥ 6.

Nothing in either mechanism reaches ln 2 or *π*. No multiplier, no BBP head, and no base-4 or base-16 orbit was used.

## Scope

The theorems do not say that any digit of these constants occurs only finitely often. They do not say that *φ* or *e* fails to be normal, and they do not bound a discrepancy. A finite prefix in which a digit appears, including the ternary blocks listed above, is a finite occurrence only.

The datum a counterexample is allowed to vary, while keeping the hypotheses, is the following.

- On *C*ₙ, vary the complete quotient *α* > 1. Every such point has the same initial partial quotients. The two sides of the first crossed grid point have different digits in place *m*ₙ + 1.
- On *J*ₙ, vary the tail inside (1/(*n* + 1)!, 1/(*n* · *n*!)). Every such point satisfies the factorial inequalities. The two sides of the first crossed grid point have different digits in place *m*ₙ + 1.

The exact golden continued fraction, continued forever, and the exact factorial series, summed forever, each pick out one point and remove that freedom. What they do not supply is a second relation that would reject one of the two children at every scale. Longer prefixes of the same kind move the undecided place; they do not close it.

This is not the factorial-window barrier for binary changes of *e*, and it is not a run-length bound coming from |*φ* − *p*/*q*| ≫ 1/*q*². Those control equal-digit runs in the true expansion, or Padé denominators. The statements here concern only the common digits of an entire hypothesis cylinder.

## Certificate

The file `checks.py` uses integer and rational arithmetic only. It checks the golden deficit through 41 prefixes in bases 3, 4, 5, 8, 10, and 16; the square-root split, the base-3, 4, and 5 surpluses, and the deficit through 26 prefixes in bases 6, 8, 10, and 16; and the factorial split through *n* = 25 in bases 3, 4, and 10, including reduced denominators and tail leading digits in base 3. The hand examples of Theorems 2 and 3 are asserted there as well.

The [Hail replay](../V/standalone.log) runs the exact checker twice, with and without optimization. The packaged checker writes the certificate to stdout only.

## Inputs

The reading baseline for established results is repository commit `5a7a92ca5f713123fd7196a62b4ff2a7c9c1a0cd`. The Phase 66 archive used as a separate input has ZIP SHA-256 `970cdccb57b0037640f78ed8df5292dc5a457160e556ac0908d4660017ce8244`, and the file `SHA256SUMS` has SHA-256 `6f5f7e44eb91b855d81acd4de3f65a96874ca6237b2b43f155bb8b2aa7628a5d`. All 65 files listed in that manifest match it. None of those inputs was modified.

## Resume

The strongest surviving facts are Theorems 1 through 3. The next step that could name a digit has to reject, at infinitely many scales, one child of the cylinder while keeping the other. For *e* that means a relation false for at least one of the two rationals in *J*ₙ and true for the factorial series. For *φ* and for √2 in base at least 6, another all-ones or all-twos prefix does not do this: it adds at most a bounded block and leaves the following place split.
