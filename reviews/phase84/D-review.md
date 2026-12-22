# Phase 84 D · Independent adversarial review

**ACCEPT WITH MINOR REVISIONS · PAUSE.** At each fixed level and cap, the
inequality in §3 characterizes absence of light words on the full last-update
coset. The four numbered arguments survive review, with positions counted
modulo the period in Theorem 3. None proves eventual exclusion for the
initialized seed. Correct the scope claims below before integration.

Reviewed commit `13f299f1c130b7f6fe34581fdc7c6b3696c76ccb`, tree
`a3dde845a66f7aa6c224757d60237b427c074927`. Both matched before editing.
The initial checkout was clean. Independent OpenAI Astra High review under
[dispatch §D](../../docs/phase84-dispatch.md#d--ternary-stoneham-lead-fixed-input-experiment)
of the [note](../../notes/phase84/Stoneham/README.md),
[checker](../../notes/phase84/Stoneham/check.py) and
[reference output](../../notes/phase84/Stoneham/expected_output.txt).
Cross-model review is not independent human peer review.

## Findings for Wave 3

1. **REVISE §1, first unsupported inference.** After the shifted-start table
   the note gives limits for the lengths of the leading zero runs. For depths
   1 and 2, [GF-606 D3](../../notes/phase82/Joint/README.md#failure-on-clipped-prefixes-survives-fixed-depth-initialization)
   proves those limits for **guaranteed prefixes**. The selected positive
   residue is less than 8 Qₖ/Qₖ₋ₜ. This gives a lower bound on its run length,
   with no matching upper bound from that estimate. The measured maximal
   runs at five levels do not supply one. State a liminf lower bound for the
   maximal runs, or give the limits for the guaranteed lengths below.
   The clipped-prefix obstruction survives. State the perturbation equality
   modulo Qₖ, since least residues can wrap.
2. **REVISE §§3, 8, scope of item 2.** An argument can ignore the exact
   antecedent yet use its class modulo eight. At k = 3, C = 12, the minimum
   on that class is 16 (A′ = 329, e = 209), while A′ = 232 gives e = 40
   and weight 12 on the full coset. Thus even a uniform class-one proof
   need not imply item 4. Restrict the claimed equivalence to bounds for
   **all integer antecedents** with just the final update imposed. This
   example tests the general assertion, with a cap different from C₃ = 0.
3. **REVISE §§1, 3, 5, 7, 8, quantifiers.** The displayed word count and
   exceptional fractions permit a singleton. A bound below one point would
   exclude it. Drop the claims about *any* density bound and the impossibility
   of counting. A single light point disproves the uniform inequality at
   that level. Refuting the eventual version needs unboundedly many failing
   levels. Refuting the initialized two-level test needs unboundedly many
   consecutive light pairs on that path. Call that test sufficient for
   GF-606, which permits other gaps and thresholds. A necessary list test
   alone supplies no converse. The relaxed example does not disprove a
   separate implication at the specified caps. Use “the equivalent
   conditions hold” for the open hypothesis. The equivalence itself is proved.
4. **ACCEPT WITH MINOR REVISIONS §§3–6.** Mark residue equalities as
   congruences, count positions per period, qualify the finite coverage in
   the ledger, and replace or remove the memory citation as detailed below.
   No checker or reference-output change is needed for the finite claims.

## Reconstruction of the paper proofs

**Setting and Lemma 1 · ACCEPT.** Write N = Qₖ, T = 3^Lₖ, S = 3^mₖ.
Then N/3 < S < N, Qₖ₊₁ = N³ and T = 3·3^mₖ₊₁/S, so N² < T < 9N².
Putting the partial sums over a common denominator gives A₁ = 1 and
Aₖ₊₁ = 1 + 3N²Aₖ. All starts and subsequent centered remainders are odd,
whereas N/2 is even. The digit recurrence telescopes to Ty = NB + eₖ
with |eₖ| < N/2, giving unique nearest rounding. The next phase before
centering is eₖ/N + τ with τ = 3^mₖ₊₁/N³ in (1/3,1), so only z = 0,1
are possible. The initial increment τ/T < 1/N cannot cross the center
boundary since |y| ≤ N/2 − 1. Also m₁ = 1, so even the first exponent
mₖ − 1 in the double start is legal.

Multiplication first by T and then by V = 3^Lₖ₊₁ gives the integer
V(Bₖ + zₖ) + Bₖ₊₁ plus eₖ₊₁/Qₖ₊₁ of magnitude below 1/2.
The low code fits in Lₖ₊₁ places. In fact
|Bₖ| < T/2 − T/N + 1/2 < (T−1)/2, so even z = 1 fits above it.
The apparent extreme (T−1)/2 cannot occur. For an unrestricted all-ones
word, adding one replaces every 1 by −1 and raises the implicit leading
zero to 1. In general the first non-1 becomes 0 from −1 or 1 from 0,
also for negative integers. Thus the change is exactly ±1 for z = 1,
zero otherwise, and reducing the signed digits modulo two gives weight
parity. For example y₁ = 3, B₁ = 91, e₁ = 1, z₁ = 1 and y₂ = −205.
Use the two subwords and carry for the two caps. A total weight alone
does not test the separate caps.

**Theorem 2 · ACCEPT.** For k ≥ 2 set q = Qₖ₋₁, so N = q³.
For every integer C ≥ 0 the following witness correspondence is exact.

* The start for A′ is congruent to S + q²e modulo N with
  e ≡ 3S A′ modulo q. Multiplication by 3S permutes all q residues.
  This is surjectivity for arbitrary A′, not for the initialized path.
  The actual preceding remainder has this residue since Mₖ₋₁ = mₖ + 1.
  The first display in §3 needs “≡ modulo Qₖ” for Rₖ.
* A light start has a unique centered lift y = S + q²e′ with e′ ≡ e
  modulo q. Its Lₖ signed digits give |B| ≤ (T−1)/2 and weight ≤ C.
  Telescoping gives |NB − TS − Tq²e′| < N/2.
* Conversely this strict inequality and |B| < T/2 imply
  |y|/N < ((T−1)/2 + 1/2)/T = 1/2 for y = S + q²e′.
  Thus no re-centering changes the word. Unique nearest rounding recovers
  B, and uniqueness of balanced digits recovers its weight, including
  leading zeros. The residual is odd and ±N/2 are even. For fixed B
  the spacing Tq² > N gives at most one integer e′. Uniqueness is per
  word, not across all witnesses.
* Dividing by Tq² gives |qB/T − S/q² − e′| < q/(2T).
  Taking the nearest integer and negating existence gives exactly
  ‖qB/T − S/q²‖ ≥ q/(2T) for every allowed B. No endpoint is lost.

**Theorem 3 and DW · ACCEPT WITH MINOR REVISIONS.** For n = 3ⁱ ≥ 3 put
Q = 2ⁿ and m = mᵢ₊₁. On 1 + 4ℤ₂ the logarithm preserves distances
by the leading term applied to a quotient. The exponential converges
on 4ℤ₂ and inverts it there. In particular λ = Log(9)/8 is a unit.
The first six terms of Σ (−8)^(j−1)/j sum to −23759/5, giving
47677 modulo 65536. For j ≥ 7 the valuation 3(j−1) − v₂(j) is at
least 16. At checker precision the first omitted j is 737 and
3j − floor(log₂ j) ≥ 2202 thereafter, sufficient before division by 8.

Factor out 3^m first. For w ≡ 3^(−m)e modulo Q the remaining unit
1 + Q²w has logarithm Q²w modulo Q³, since every higher term has
valuation ≥ 4n−1. The logarithm of 9^((Q²/8)u) is Q²λu. Isometry
therefore gives equivalence exactly when u ≡ λ⁻¹w modulo Q. The power
of 3 starts at Π = m + (Q²/4)u. For the true start w ≡ 3Aᵢ, so
uᵢ₊₁ ≡ 3λ⁻¹Aᵢ. Substituting the numerator update for i ≥ 2 gives
uᵢ₊₁ ≡ 3λ⁻¹ + 3Qᵢ₋₁²uᵢ modulo Qᵢ. Changing the lift of uᵢ adds a
multiple of Qᵢ after multiplication. At i = 1 take u₂ = 7, giving
Π₂ = 117 and 3^117 ≡ 307 modulo 512.

Successive squaring from 9 gives order Q³/4 for 3 modulo Q³.
The states determine the digits and the infinite digit tail recovers
its state by telescoping. Thus there are Q such positions **per period**
of 1/Q³, infinitely many absolute positions. Take 0 ≤ u < Q.
Distinct starts have distinct complete codes since T > N² at the
window level. This proves the window reformulation, with the prescribed
position only one of the Q choices.

**Proposition 4 · ACCEPT.** For k ≥ 2, Δ = NB − Ty is odd.
B = 0 makes Δ divisible by T > N with |Δ| < N/2, impossible.
For B = ε3^a, 0 ≤ a < Lₖ, ε = ±1, the odd integer δ = Δ/3^a
satisfies |δ| < N/(2·3^a) and δ ≡ εN modulo 3^(Lₖ−a).
The difference has magnitude < 3N/2. A modulus larger than 3N/2
forces equality to εN, impossible. Otherwise |δ| < 3N²/(4T) < 1,
also impossible. This covers equality in the split, both signs, both
end positions and the smallest q = 8.

**Weight two and size estimates · ACCEPT WITH MINOR REVISIONS.**
Make the omitted peeling explicit or omit its numerical constant.
For B = 3^a(ε + σ3^b), b ≥ 1, h = Lₖ−a−b ≥ 1, write
δ = εN + 3^b d with d = σN − 3^h y, an odd nonzero integer.
Then 3^b ≤ 3^b|d| < 3N/2, |d| < N/2, and 3^h ≤ 3^h|y| < 3N/2.
Hence |δ| < 9N³/(8T), even smaller than the stated approximate
envelope. This upper bound still exceeds N/8 ≥ q². Congruence to
−3^(Mₖ−a) modulo q² alone gives no contradiction from that bound.
This diagnoses this estimate only. No necessity of a particular next
method follows. The rational denominator gives 1/(Tq²) because the
numerator after subtracting an integer is odd, short by q³/2.
For p = 1/64, Stirling at the largest summand in Σ binom(L,j)2^j
for j ≤ pL gives exponent −p log₃(p/2) − (1−p)log₃(1−p) =
0.0831187… . Multiplying the count by q/T gives the stated model
means by linearity alone. The six printed exponents are heuristic
comparisons and impose no arithmetic condition on counterexamples.

## Hostile controls and finite evidence

* **Shifted starts · ACCEPT finite data, REVISE the limit as above.**
  The order N/4 exhausts the two classes 1,3 modulo 8. The t updates
  multiply an antecedent difference 8v by 3^t Qₖ/Qₖ₋ₜ before the
  final 3^mₖ factor. The odd multiplier gives every shift in the stated
  grid. The checker tests five pairs times four perturbations. For
  t = 0 take mₖ−3 digits, for fixed t ≥ 1 take mₖ₋ₜ−4. The bounds
  u ≤ 3 and u/N < 8/Qₖ₋ₜ respectively keep these prefixes zero.
  Since Lₖ = 2 log₃ N + O(1), the guaranteed proportions tend to
  1/(2·3^t). At level 9, 12417, 4137, 1377 are measured centered
  runs. The conservative 12415, 4135, 1375 in
  [BA-327](../../docs/barriers.md#ba-327) count guaranteed bad pair
  starts. This agrees with [BA-322](../../docs/barriers.md#ba-322).
  All fifteen shifted complete weights exceed their caps.
* **Rarity · ACCEPT with the stated qualification.** Zero through j
  digits means |y| < N/(2·3^j). At most N/3^j + 1 integers fit.
  Division by N/4 gives the stated bound, below 3^(−12415) at
  k = 9, j = 12417. The included point is R₉ mod 8, a fixed
  replacement. It is not evidence of exceptional behavior at R₉.
* **Relaxed lists · ACCEPT.** The same v is propagated through both
  levels, with all eight parameter tuples and empty individual lists
  matching [GF-611 §4](../../notes/phase83/Joint/README.md#4-recovering-an-initialized-stoneham-numerator-from-light-blocks).
  At k = 3, A₂ = 193 gives v* = 24. All 64 survive the relaxed
  lists, 15 meet both full caps. I separately rounded the scaled
  numerators directly, then extracted the low L balanced digits by
  repeated divmod(code + 1, 3) on Hail. Comparing max(103W₃,35W₄)
  gives 28 strictly below v*, with v = 5,24,28 tied at rank 29.
  The minimum is v = 23 with (16,53). This calculation also supplied
  the class-one counterexample and reproduced the full minima
  (weight,e) = (8,1) and (12,40) by varying A′ at k = 2,3.
* **Carries · ACCEPT.** The ordinary fractional part is
  (eₖ mod N)/N. Adding τ crosses one precisely at the stated threshold.
  Centering uses eₖ/N and the half boundary instead. The sequences
  11101110 and 00110001 agree only at k = 3. The high weight shifts
  are +1,+1,−1,0,+1,−1,−1,0. The step loop tests −9841 ≤ b < 9841,
  hence both words fit nine places. Use this endpoint in the ledger.

**Finite certificates · ACCEPT in the following ranges.** Integer floor
cuts and rational partial sums reproduce the nine lengths, weights and
caps. The forward coset check visits every e at k = 2,3. The reverse
search enumerates weights only through 6 and 3 respectively, both below
the minima. Its positive reverse cases are therefore vacuous. Replace
“full equivalence test” in the ledger with these ranges. The position
map is exhaustive at i = 1,2, with 64 deterministic probes per later
i through 7. Section 2 initializes the affine check, sections 3–8
test the transitions. Weight ≤ 1 is exhausted for k = 2,…,8.

At the actual caps the zero code suffices at k = 2,3 and 207 codes
at k = 4. At k = 5 any support of size ≤ 4 splits into two supports
of size ≤ 2 on the same 307 positions. There are 188499 choices
per part. The sorted interval search includes wraps and endpoints,
then the strict predicate filters them. Centering the sum leaves
every genuine decomposition unchanged.

For the full-coset block test take G = q, U = N/G, F = 3^(mₖ+a)
modulo N at offset a and D = 3^s > G. A genuine code c satisfies
|Nc − DF − DUh| < N/2 for h ≡ 3^a e modulo G. Since DU > N,
nearest rounding recovers h uniquely, including for negative codes.
The class-one version uses G = q/8 and GF-611's propagated F and
multiplier. Distinct offsets are counted once each. Of t disjoint
blocks at most floor(C/(w+1)) can exceed w. Ignoring the suffix
cannot discard a light point. At k = 4,5 the candidate counts are
0 and 1, the latter of weight 173. At k = 6 five length-154 blocks
force at least one of weight ≤ 2 for C = 14. All 111777 candidates
reach a 61st nonzero digit. Early exit proves > 60 for those candidates
and ≥ 15 for the entire 2²⁴³-point coset. No later cap is certified.

### Hail receipt

**Passed.** On 2026-12-22 UTC, 04:17:45–04:19:20, Linux x86_64,
Python 3.14.4, via `ssh -o BatchMode=yes hail`. I transferred the two
Git blobs from the reviewed commit without text conversion, used
`umask 077` and `mktemp -d /tmp/p84_Drev.XXXXXX`, and ran both
commands concurrently in `/tmp/p84_Drev.PwHNbc`. Both exits and all
three comparisons were zero. The EXIT trap confirmed cleanup.

~~~sh
python3 -I -B check.py >plain
python3 -I -B -O check.py >optimized
cmp plain optimized
cmp plain expected_output.txt
cmp optimized expected_output.txt
~~~

Input SHA-256 values were unchanged on exit. Explicit failures survive
optimization. Both outputs ended in `all checks passed`, 47 lines and
2782 bytes each.

| File | SHA-256 |
| --- | --- |
| check.py | `f6ded99be4cabfddf431be405fd22eab8088cf65201fc1545168cda1843aa3aa` |
| expected_output.txt, plain, optimized | `1c4a55437fce0092bb0f9974c179edec7881fbb1846f2823e99305ae8cff17f6` |

## Source check and disposition

**Stewart · REVISE citation, verified as context only.** I checked
C. L. Stewart, [On the representation of an integer in two different bases,
pp. 63–64, Theorem 1](https://uwaterloo.ca/pure-mathematics/sites/default/files/uploads/documents/j-reine-ange-math-1980.pdf#page=2),
J. reine angew. Math. 319 (1980), 63–72, on 2026-12-21 Chicago time.
For integer bases a,b > 1 with irrational log a/log b and integer n > 25,
choosing both distinguished digits zero gives a lower bound strictly
greater than (log log n)/(log log log n + C) − 1 for the **sum** of the
two canonical nonzero-digit counts, with effective positive C depending
on a,b. This supplies no direct lower bound for one balanced window.
Replace the recollection and ledger row with this precise background
reference or delete both. No numbered proof depends on Stewart.

**Conditional corollary and PAUSE · ACCEPT.** Integrality converts
Wᵢ > floor(Lᵢ/64) exactly into Wᵢ > Lᵢ/64. Eventual coset emptiness
gives H = 1, and eventual exclusion of consecutive light initialized
sections gives H = 2. Both give θ = 1/64 in
[GF-606 criterion 3](../../notes/phase82/Joint/README.md#the-bounded-gap-test-as-an-integer-weight).
Its complete-section energy lower bound Wᵢ/36, comparable preceding
lengths and sublinear accumulated transfer error give positive lower
density of starts outside {00,22}. Equivalently the upper density inside
that family is below one. Neither premise is established. The middle
pair bound, strict discrepancy by that route and ternary normality remain
open. [EOP-01](../../docs/benchmarks/open-problems.toml) stays Open and
[BC-49](../../docs/benchmarks/classical-constants.toml) retains its binary
normality status. These are paper proofs and finite certificates, with
no new Lean claim.

The dispatch permits stopping with a precise unresolved step. The exact
coset and window reductions supply one. A diagnostic next test is to
exclude weight two uniformly for all sufficiently large levels using
the two digit positions and the full congruence. Even that would leave
the linear caps open. The decisive missing estimate remains eventual
exclusion at the true pair of positions, or a stronger sufficient bound.
Further finite enumeration alone does not meet the restart criterion.
