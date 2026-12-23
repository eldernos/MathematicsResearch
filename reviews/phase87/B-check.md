# Phase 87 B1–B2 review · Natural-order reciprocal primes

**Verdict.** The paper argument and the finite certificate pass. For the
increasing-order decimal reciprocal-prime sum, the certificate excludes every
integer pair `1 ≤ h ≤ 4096`, `0 ≤ L ≤ 4,566,633 − h`. The source replay
instructions need a line-ending correction. Irrationality and normality remain
open. Cross-model review supplies automated evidence only. Independent human
peer review requires a human referee.

Dispatch and review base `df25a19b9bf5495e5684eb766ed42c0abd13fd7c`
(tree `c772c86368b0fd638b86408f51f7eb9ca1b67334`). Reviewed source
`21971bfce5383e51ff3f341626c56bda9d862f8f`
(tree `0962538dd83e36928eb9aa9b2fbe6dde81bad406`), restricted to
the `notes/phase87/Natural` subtree `6a5698279ea47651528661089bd8faf06a32205c`.

## What a period forces

Let *pᵢ* be the increasing primes, *kᵢ* their base-*b* digit lengths,
*Sᵢ* their cumulative lengths and *Aᵢ* = *b*<sup>*kᵢ*−1</sup>/*pᵢ*.
The partial sum *Vᵢ* uses terms *b*<sup>−*Sᵢ₋₁*</sup>*Aᵢ*,
and *U* is its limit. Set *Wᵢ* = *b*<sup>*Sᵢ*</sup>*Vᵢ*,
*Φᵢ* = {*Wᵢ*}, and *Tᵢ* = *b*<sup>*Sᵢ₋₁*</sup>(*U* − *Vᵢ₋₁*).
Fractional parts use terminating representations at endpoints. A period *h*
after *L* digits means that shifts at positions *s* and *s* + *h* have equal
fractional parts for every *s* ≥ *L*. Equivalently
(*b*<sup>*h*</sup> − 1)*b*<sup>*L*</sup>*U* is an integer. Neither
parameter needs to be minimal.

For two successive slots of length *k* with *h* dividing *k* and
*Sⱼ₋₁* ≥ *L*, put *B* = *b*<sup>*k*</sup>. The congruence of the shifts
at *Sⱼ₋₁* and *Sⱼ* gives *Δⱼ* = {*Φⱼ* − *Φⱼ₋₁*} = {*Dⱼ*},
where *Dⱼ* = *Tⱼ* − *Tⱼ₊₁*. The recurrence *Tᵢ* = *Aᵢ* +
*b*<sup>−*kᵢ*</sup>*Tᵢ₊₁* bounds *Tᵢ* strictly between 1/*b* and 2.
For *pᵢ* > *b*, each remaining prime *p* of length *m* satisfies

~~~math
\frac{b^{m-1}}p\le\frac{b^m}{b^m+b}<1-b^{-m}.
~~~

The last inequality follows from (*b* − 1)*b*<sup>*m*</sup> > *b* for
*m* ≥ 2. The right-hand expressions telescope after shifting, so
*Tᵢ* < 1. Strictness already comes from the first coefficient.

For a triple in the same class put *gⱼ* = *Aⱼ* − *Aⱼ₊₁*.
Then *Dⱼ* = *gⱼ* + (*Tⱼ₊₁* − *Tⱼ₊₂*)/*B*. The numerator of the
correction exceeds −2/*B* by expanding once more, and is below 2.
The strict bounds 1/(*bB*) < *gⱼ* < 1 − 1/*b* and *B* > 2*b*
keep the full resulting interval in (0, 1). Hence *Dⱼ* itself is the
fractional increment. Substituting the third slot gives the sharper bounds

~~~math
c_j=g_j+\frac{g_{j+1}}B+\frac{A_{j+2}}{B^2},
\qquad w=\frac{B-1}{B^3},
\qquad c_j-w<\Delta_j<c_j-\frac wb .
~~~

The signed lift is exactly *cⱼ* − *wTⱼ₊₃*. The lower endpoint is above
*gⱼ* − 2/*B*² since *w* < 1/*B*². The upper endpoint is below
*gⱼ* + 2/*B* since *gⱼ₊₁* < 1, *Aⱼ₊₂* ≤ 1 and *B* > 1.
The endpoints are the infimum and supremum over the free-tail range
1/*b* < *Tⱼ₊₃* < 1. Indeed, for any rational tail in that range an
artificial prefix can make the completed number terminate at the start
of the triple. Rational choices approaching either endpoint realize the
limiting increments in this local model. The actual prime continuation
fixes one tail and permits further refinement if more slots are used.

For a class indexed *j₀*, …, *j₁*, the eligible increment indices are a
contiguous run from a slot start at or beyond *L* through *j₁* − 2.
On any subrun *u*, …, *v*, the partial sums telescope and the total is
*Tᵤ* − *Tᵥ₊₁* < (1 − 1/*b*)(1 + 1/*B*) < 1. The bound uses
*Tᵤ₊₁*, *Tᵥ₊₂* ∈ (1/*b*, 1), and the total is positive by the
triple interval. Thus *Φᵤ₋₁*, …, *Φᵥ* have strictly increasing lifts
along that arc, even if the arc crosses zero. A slot that starts before
*L* and ends at or after *L* must be skipped.

At *j* = *j₁* − 1 the first two slots still have length *k* and
*Dⱼ* = *a* − *rTⱼ₊₂*, where *a* = *Aⱼ* − (1 − 1/*B*)*Aⱼ₊₁*
and *r* = (*B* − 1)/*B*². The open range is (*a* − *r*, *a* − *r*/*b*),
again with optimal endpoints over the free-tail range.
Here *Dⱼ* = *Aⱼ* − (1 − 1/*B*)*Tⱼ₊₁* lies in (−1, 1), so the
only possible lifts are *Δⱼ* and *Δⱼ* − 1. Testing both is valid.
Appending the unsigned increment to the positive travel is invalid.

## Residues, coverage and controls

The recurrence *Wⱼ* = *B*(*Wⱼ₋₁* + *Aⱼ*) and direct expansion of
*Wⱼ* − *Wⱼ₋₁* agree. At cut *S* = *Sⱼ₋₁*, each earlier prime *pᵢ*
contributes the signed difference between the residues of
*b*<sup>*S*−*Sᵢ₋₁*+*kᵢ*−1</sup> at the two shifts. If *r* is the
old residue, multiply it by *B*, subtract *r*, and reduce modulo *pᵢ*
to obtain its numerator for the enclosure. The current slot contributes
*b*<sup>2*k*−1</sup> mod *pⱼ*. All exponents are positive, including
for primes dividing *b*. Only the resulting sum needs a reduction
modulo one.

At scale *M* = 10³² each division of *M* times the reduced residue
by its prime contributes a quotient and a rounding remainder. Summing
quotients gives *N*. If *R* counts the nonzero remainders, the unreduced
sum lies in [*N*, *N* + *R*]/*M*. A residue can be nonzero with zero
rounding error. At base 2, length 7, cut 106, the earlier prime 5 has
residue 2 and its scaled contribution is exact. The increment docstring
should say one floor division per term and one error unit per nonzero
division remainder. The implementation already does this. Reduce *N*
modulo *M*, then split at one if the upper end reaches the cut. The valid
closed outer intervals are compared to open theorem windows. A shared
endpoint permits a disjointness decision only when the entire enclosure
lies outside the open window. Otherwise an undecided comparison stops the
check. Travel sums use real lifts and keep their integer part.

An independent odd-only sieve and reverse accumulation matched all 48
decimal rows, comprising 30 triple positions, 12 two-increment travel
tests and six last pairs. For each target I accumulated distance
backwards by including the current earlier slot length before evaluating
its residue. The new and old residues were subtracted before division.
For primes 2 and 5 the decimal powers vanish modulo the prime. For
other historical primes the exponent can be reduced modulo *p* − 1.
I recovered the expected prime tuples, counts and floors, and compared
both ends of each enclosure with the rational windows.

| *k* | First triple cut | First scaled increment | Terms / rounded | Last triple cut | Last pair cut | Eligible *h* |
|---:|---:|---:|:---|---:|---:|:---|
| 2 | 4 | 3376623376 | 5 / 2 | 40 | 42 | 1, 2 |
| 3 | 46 | 4585193648 | 26 / 22 | 466 | 469 | 1, 3 |
| 4 | 475 | 9225362906 | 169 / 164 | 4707 | 4711 | 1, 2, 4 |
| 5 | 4719 | 2141192417 | 1230 / 1225 | 46519 | 46524 | 1, 5 |
| 6 | 46534 | 1092689239 | 9593 / 9586 | 459952 | 459958 | 1, 2, 3, 6 |
| 7 | 459970 | 3307079266 | 78499 / 78494 | 4562516 | 4562523 | 1, 7 |

Each displayed cut *S* independently excludes the listed *h* for
0 ≤ *L* ≤ *S*. The last length-7 triple has 664,577 terms and
664,572 roundings. At the first length-7 cut the two-increment sum is
below one, while the penultimate and last triple increments together
exceed one. The latter travel test requires a start at least one slot
earlier than the single last-triple test. Similarly the first two
length-3 increments stay below one even though both local tests fail.

Trial division and unshifted exact rational prefixes gave 19, 15, 24,
6, 16 and 160 eligible triples in bases 2, 3, 5, 6, 9 and 10, with
length caps 7, 4, 3, 2, 2 and 3. The sharp-only cases in bases 2,
5, 6 and 9 all reproduced. The base-5 final triple at *S* = 70
has no following eligible increment. The binary lengths 3 and 4 each
have only two primes even though *B* > 2*b*. The first 20 decimal
slots end at prime 71 and cut 36. Both exact endpoints of the prefix
enclosure truncate to `53556787473329158140799188049858`.

For the synthetic controls I checked the onset via the powers of 2 and
5 in the reduced denominator and the minimal period via the order of
10 modulo the remaining denominator, with order 1 for a terminating
tail. I then computed each offset directly as a shift of the completed
rational minus its local tail. At (*h*, *L*) = (1, 4) and (2, 4)
both triples pass. At (2, 5) the first straddles the boundary and
fails, while the second passes. Adding 10⁻¹⁴ to either of the first
two constructions keeps the prefix and four local slots while changing
their remaining scaled tail from 1/2 to 51/100. The interval tests still
pass, but the period-2 congruence at *S* = 4 fails. For the (3, 4)
construction the last-pair increment exceeds 0.99, its negative lift
lies strictly in the last-pair window, and the unsigned sum exceeds one.

## The 4,128-digit certificate

The 664,579 primes below 10⁷ occupy *S* = 4,562,537 places. I used
integer arithmetic with scale 10⁴¹³⁸. I computed the contribution
of the next 520 primes by working backwards from zero, flooring each
scaled step (*Aᵢ* times the scale plus the previous scaled tail
divided by 10⁸). All 520 slots have length eight. The accumulated
flooring error is bounded by the geometric sum with ratio 10⁻⁸,
which is below two scale units. The omitted tail costs less than one
unit since 4,160 places were included. Each historical contribution
was reduced modulo its prime and rounded to the nearest scaled integer,
with error at most half a unit. After reduction modulo the scale the
whole enclosure with margin 332,293 scale units avoids wrap. Both
endpoints truncate to the same 4,128-digit word. It has SHA-256
`730ade8b30b9105a840e857b6ebeba4f7f69463c7ca7333c7046a759e124eb17`
and ends with `83309181645303619975194920696998`.

This independently bounded computation agrees with the main checker's
floor-division ledger of 665,097 terms and 665,095 rounded divisions.
The main checker includes 518 eight-digit slots for exactly 4,144 places.
Its two exact divisions come from historical primes 2 and 5. The second
shipped checker uses a binary scale and one exact rational sum for
1,242 future slots. Its allowance of one unit per historical division,
one for the rounded future prefix and one for the omitted tail suffices.

For *1 ≤ h ≤ 4096* the occurrence of the last 32 digits shifted back
by *h* fits in the word. Its first global digit is *S* + 4097 − *h*.
If *L* ≤ *S* + 4096 − *h*, that digit and every later one in the putative
copy lie after *L*, so periodicity would require equality throughout.
Comparing all 4,096 shifts found a mismatch for every *h*. The inequality
includes equality at the stated onset bound and applies also to overlapping
copies and terminating expansions. For *h* = 4096 it includes *L* = *S*.

The same word gives a small optional strengthening. Scanning backwards
from its last digit, the greatest number of consecutive equal positions
at any tested shift was four, attained at *h* = 1859 and 2046. If *rₕ*
denotes that number, the mismatched earlier position is
*S* + 4128 − *h* − *rₕ*. Thus this comparison excludes
*L* ≤ *S* + 4127 − *h* − *rₕ*, in particular every
*L* ≤ 4,566,660 − *h* for *1 ≤ h ≤ 4096*. This is an additional
finite observation from the independent check. The pinned certificate
states and proves its original, slightly smaller range.

## Hail replay and corrections

I exported the pinned subtree with `git archive` into a fresh Hail
directory (`/tmp/phase87-b-review.MxKhtPtD`). The tar SHA-256 was
`2fa2ab9c70364928a79142273aa5c82ec8c50c0591a32b799e81fb7425b13d14`.
Hail reported Linux x86-64, 16 logical CPUs and Python 3.14.4. Each
program used the standard library and deterministic arithmetic.

~~~sh
python3 -I -B checker.py > actual
python3 -I -B -O checker.py > optimized
cmp actual optimized
diff --strip-trailing-cr -u expected.txt actual
diff --strip-trailing-cr -u expected.txt optimized
python3 -I -B reverse.py > reverse.actual
python3 -I -B -O reverse.py > reverse.optimized
test ! -s reverse.actual
test ! -s reverse.optimized
~~~

The replay completed in both modes. The two stdout files for
`checker.py` matched byte for byte. The reverse check exited zero
and remained silent in both modes. The scripts use explicit exceptions
for failed conditions, which remain active under optimization. Wall
times were 11.96 and 8.92 seconds for the main checker and 2.86 and
2.72 seconds for the reverse checker.

**Required replay correction.** The archived `expected.txt` has CRLF
line endings. Python on Hail wrote LF, so the documented raw `cmp`
failed at byte 56 of line 1 even though the checker exited zero. Use
the line-ending-aware comparison above or store the checked-in expected
fixture with LF. The source archive was left intact. The rounded-term
docstring clarification above is editorial.

| Artifact | SHA-256 |
|:---|:---|
| `README.md` in archive | `f488ea7dbad5cab7f10253c54258236dbc8b45a90858a038b9892b76dc7213cb` |
| `checker.py` | `f9516ad2e4b751c3d2e4f6f034640b039ae36dbe4da3e3bf6255947560ee0eec` |
| `reverse.py` | `6f7c686b15c56f242e110871f846135e2b75c8e5e5cfe98d09a5383ab918062d` |
| Archived `expected.txt` | `66de511acbce1efa8a850b6078db82a2d7997c4041d8b7923ef24c9c85409531` |
| Main stdout in each mode | `e15ed2610b952a79868defe5a8bfa51fac54900098fa9aa23c95601d7b7bc3bb` |
| Reverse stdout in each mode | `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` |

Input hashes matched before and after the replay. The separate audit
script in the Hail scratch directory ran as `python3 -I -B audit.py`
and `python3 -I -B -O audit.py` in 9.85 and 10.23 seconds,
respectively. Its input hash was
`6de16715e0e709c5c85c1afbc8c280a935c232d2f954e89944100755503bded5`
and its identical stdout hash was
`c380d44bd7a1db7775d5f284782f6103500e26ecfe5069c76eb09028f55d473f`.
Both runs exited zero with explicit exception checks. The coverage is
the stated finite samples and all shifts in the stated range. To turn the
triple argument into an irrationality proof requires, for each fixed
*h*, obstructions at unbounded eligible cuts in classes whose lengths
are multiples of *h*.
