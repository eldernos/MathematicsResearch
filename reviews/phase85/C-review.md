# Phase 85 C · Common labels and the C/D interface

**Verdict — incomplete as written.** The central marginal theorem passes as a
**Paper proof** with integer tests. Fix a compact real set of upper box
dimension zero and a nondecreasing positive integer schedule tending to infinity under Common (S_C)
before drawing the permutations. Almost surely one labelling serves all three
signed or unsigned series. After the draw choose, separately per source, any
bounded nonconstant **integer** pattern and any translate in the prescribed
set or zero. The resulting numbers are each normal in every integer base.
Convergence is uniform over that set and one fixed disagreement stratum for
each fixed base and nonzero integer character. No endpoint result follows.

The first failed implication in the extension is the monotonicity assertion
in Corollary 4.3. The proposed minimum can decrease when a radix enters.
There are also missing restrictions in §5 and Proposition 7.1, and the
precision rule imported in §7 does not bound every assigned clock. Hold
those statements for the repairs below. **The C/D law interface passes.**
Mixed already supplies the stronger random theorem and a separate
zero-background algorithm. Its proof does not depend on accepting C §7.

## Scope and evidence

I reviewed clean HEAD `7e1bd0b80828521b041e8f3f13ef420e5974786b`,
tree `3b62471a46a0632d52359216348ae2328b105f2f`. The following directory
trees agree exactly with the originals, including the checker fixtures.

| Source | Original revision | Directory tree at both revisions |
| --- | --- | --- |
| [Common](../../notes/phase85/Common/README.md) | 12056beda8569cbd242cf9d53b4fb98d3bb521a2 | 8ab0353eabc870a5f33497542a020df9145f1dc6 |
| [Mixed](../../notes/phase85/Mixed/README.md) | 9dea859cafe5d8442c7c99f82aa9d8fa44fb6918 | bf9544e92b5faee89239919ee02f9b78efb57589 |

Common's builder started at 8d5b57da and introduced the proof at 0a5ce449
(integrated as 3c07d532). I compared the actual Mixed §§1–6, including the
selector revision d3ed4abe and the scope and control revision 9dea859c.
This is an independent AI review by OpenAI Codex of the Anthropic build
with a comparison against the OpenAI Mixed proof. Cross-model review is
not independent human peer review. No Lean verification, new benchmark
status or C bit-complexity verdict is claimed. The latter has a separate
reviewer.

| Obligation | Finding |
| --- | --- |
| C1, §§1–2 | Passed for the stated triple. Correct the stride remark and specify integer cuts. |
| C2, Lemma 3.1 | Passed with the printed constants. Make the cell convention explicit. |
| C3, Theorem 4.1 | Passed for integer bases, characters and heights. |
| C4, Corollaries 4.2–4.3 | Finite and zero-background conclusions pass. Compact countable construction fails as written. Mixed §1 supplies a compatible schedule. |
| C5, §5 | Correct only with the LS-42 integer columns, fixed field, prescribed translations and event restriction below. |
| C6, §6 | Mixed proves joint cancellation independently. Several dependency and schedule comparisons are false. |
| C7, §7 | Centering mechanism passes. Universal restoration is false. Combined selectors need specification and a precision repair. |
| C8, §8 | Endpoint, thinness and rate exclusions stand. Update the review and open-step history. |
| §9 | Finite replay passed. Several printed interpretations exceed the checks. |

## 1. Reconstruction of the marginal estimate

The dependence is deterministic geometry → oscillation → conditional
sampling, and independently geometry → concentration over restrictions.
Intersect the latter events, insert the actual restrictions, restore the
means and tails, and sum shell prefixes. Only then use descent. The finite
checker is outside this proof chain.

**Geometry.** From the geometric tail over all integer indices above
integer $t\ge0$ one gets $T_q q^{-t}/(t+1)$. At the lower cut use
$q^s\le N\le l+1$, and at the upper cut use $N\le u+1$.
The full Machin pair has one owner and stays in every head. For a faster
radix $j>q$, multiplying by $b^n=q^{s+\theta+l+2K}$ gives exactly
$T_j q^2 q^{2K}(q/j)^l$ as an upper bound before multiplying by the
column norm. The secondary term in the active block has relative size
at most $(5/239)^N/4$. The sign is $(-1)^{B/2-1}(-1)^i$.

There are $N$ odd slots. Full blocks give one copy of every current
label and the remainder at most one. The split at $\lfloor r/2\rfloor$
gives Theorem 1.1, with the preceding shell supplying the lower order
for a fixed label. Interpret “raised to 3” in §1 as taking a maximum
with 3. Use 101 in place of the even example 100. Earlier remainders
are read in the head, only the current remainder is excluded. The first
available full block skips at most $w-1$ slots of the $K$ beginning
at $(l+1-N)/2$. Both edges together cost at most
$(s+3K+2+2s_r)/\alpha+2$ in any prefix. Once $s\ge K+2w$ the
upper edge costs zero.

The exact stride $p=\lceil(3K+2)/\alpha\rceil$ works even with skips.
Delete “only when α > ½” at lines 55, 79 and 278 and the corresponding
checker gloss. At $q=5,b=2,K=6$, $2^{48}>5^{20}$, so even the
sufficient test for $8K$ holds with $\alpha<1/2$. The same suffices
eventually whenever $8\alpha>3$. Keep the exact stride throughout.

### Lemma 3.1, including the coefficient 3 in part (d)

For $m=B-1-2i$, replacing $N/m$ by $N/x$ costs at most
$(s+2K+1)/N$. Dropping the secondary factor and summing the geometric
progression gives exactly $E_1$. The sign common to the block only
conjugates. The signed integer frequencies are distinct, giving squared
integral $|I|$ on one period and derivative bound $Uq^{2K}$.
The pigeonhole progression yields
$\Delta(1+|A'|)=\alpha k/N+|k\alpha-2a'|\le(\alpha+4)/\sqrt N$.
When $A'=0$ there is **one** smooth piece and no resets.

On each piece $1/(3q)<T<q^2$. Write $a=|A'|$.
For $a\ge4$, at most $a+2\le1.5a$ pieces cost at most
$12qD_\delta K/a$ each. For $a<4$ the single near-stationary
interval costs at most $18K^{3/2}$ since the log derivative increases
at speed at least $1/9$. Removing it leaves at most six monotone
pieces including all cuts at the at most four interior resets. Each costs
at most $3qD_\delta K^{3/2}$. Thus $C_1=18qD_\delta+18$ suffices.

At Common line 130 call the derivative integral **smooth variation**. Here is
the precise accounting that preserves $C_3$. For samples in $[1,3)$
use left-sampled half-open cells of length $\Delta$, clipping the last
at 3. Charge the uncovered initial gap at most $\Delta K^2$ and the
overweight of the last sample at most $\Delta K^2$. An empty grid has
interval length at most $\Delta$. For $a>0$ mark any cell containing
a reset in $[1,3)$, including its left endpoint. There are at most
$a+1$ such cells. A reset at the right endpoint has no effect on
the integral of the preceding cell. This also covers a negative slope
whose exact reset value differs from the right limit. Since
$0\le G\le K^2$, each marked cell costs at most $\Delta K^2$.
The other cells together cost at most $\Delta\int_{\rm smooth}|G'|$.
Consequently the error is at most

~~~math
\Delta\left[4Uq^2(1+\ln q)D_*(1+a)Kq^{2K}+(a+3)K^2\right].
~~~

Use $a+3\le3(1+a)$, $K\le q^{2K}$, and $q^{2K}\le\sqrt N$.
This gives exactly the printed additive term in $C_3$, even before
relaxing $K$ to $K^{3/2}$. Summing uses $k/\Delta=N/\alpha$.
For the moving interval, rounding loses at most $20K^{-1/8}$ per
observation after division by $w\ge K/5$. The rounded square is bounded
by the sum over all grid intervals. With at most $3N/\alpha$ starts,
Cauchy–Schwarz gives $15\sqrt3<26$ and the rounding coefficient 60.
These bounds are uniform in the scale and block choice for **one**
frequency per shell in the stated compact annulus. Replace “in the base
r” by “for each fixed observation base b”. The bound also holds pathwise
for a realized sequence of permissible intervals. Fresh permutation
sampling separately requires a rule preserving conditional uniformity.

### From the block to one event

Use $b,H$ positive integers with $b\ge2$, $h\in\mathbb Z\setminus\{0\}$, fixed labels $u\ne v$, and positive rational thresholds.
Say this explicitly in §§4.1–4.2. A mode has multiplicity at least
$w/(2H+1)$. Pick one different label once for the whole restriction.
Exposing the others gives a uniform subset of size $d$ consisting of
the mode copies and witness. The second moment of its mean is
$|M|^2+(w-d)(1-|M|^2)/(d(w-1))$ by the two inclusion probabilities.
Average over exposures before taking the square-root bound. The resulting
frequency is fixed across the shell. If retaining the pointwise maximum
in (4.1), bound its sum by a sum over the finitely many differences.
Lemma 3.1 alone cannot exchange a maximum and sum with unit constant.

Each progression has at most $2N/(3K+2)+1\le N/K$ terms on late
shells. A signed component has conditional moment at most
$\cosh(2t)\le e^{2t^2}$, hence tail $\exp(-s^2/(8j))$ at step
$j$. Substitution of $\epsilon N/(\sqrt2 p)$ proves (4.2).
Each endpoint belongs to exactly one progression. The entropy is
$H_r+w\log(2H+1)+O_b(r)=o(N/K)$. The internal net exists by
choosing points from a cover at half radius. Moving a translate costs
at most $2\pi |h|5^{-N}$ per phase. Uniform control for finite
restrictions precedes insertion of a post-selected pattern. Tail union
bounds, countable intersection, then $\sum_{r\le R}3^r\le3\alpha M/2$
for shells started by horizon $M$ give the claimed means. Trigonometric
approximation and continuous bounds on word boxes give word frequencies.

These derivations agree with [Phase 81 B review](../phase81/B-review.md)
lines 74 and 88 on the external Azuma and Weyl inputs. Mixed §§4–5 give
the conditional moment and kernel arguments internally. I used those
arguments and the repository's checked locators, without a fresh external
source fetch. For the negative uniformities in Common §8 distinguish
late label disagreement, simultaneous approximation for unbounded heights
or characters, and polynomial equidistribution for varying bases as in
[Phase 81 §5](../../notes/phase81/Partitions/README.md).

## 2. Extensions and required restrictions

**Finite radices, line 194.** The proof needs $q^{4K}\le N$ eventually
for each assigned radix, with constants depending on $q,b$. Keep the
net and entropy at the same radius. Two incidental bounds in Lemma 2.1
do not extend verbatim. Equality $\beta=1$ means $q^s=3^r$, for
example $q=9$ and even $r$. Keep $\lfloor(3K+2)/\alpha\rfloor+1$
in place of $9K$. At $q=16,b=2,r=64,K=6,w=2$ the full block
starting at $m=N+400$ is affected at **72** retained starts, exceeding
54. Indeed $B$ runs over the even integers in $[m-K+1,m+2K+1)$
with eight observations each. Neither incidental bound enters the
marginal proof. For a logarithm at 5 set $c=2,\sigma=1,\rho=0$.

**Countably many radices, line 198.** For $C=\{0\}$ start the list
with $2,3,5,81$ and choose $r_1,r_2,r_3,r_4=8,12,18,64$,
respectively. These meet the entry thresholds and can be continued.
The first three envelopes at 63 equal $24,15,10$. At 64 the four
equal $25,16,10,4$. Thus $K$ falls from 10 to 4 and $w$ from
3 to 1. A restriction to the current labels omits earlier labels 1
and 2. This refutes the claimed monotonicity even in the simplest
compact case. Each envelope being nondecreasing does not control the
minimum over a growing set.

Replace the displayed $K_r$ by $\max(3,J(r))$, setting $J=0$
before $r_1$. Once $J\ge\max(i,3)$ it is bounded by $e_{q_i}(r)$.
This proves both required bounds for each fixed radix, including
$K_r(H_r(q_i)+r+1)=o(N)$. Alternatively use Mixed §1 directly,
the preferable common choice. Cap the tail infimum by $j^{1/3}$
inside the infimum. For each fixed $Q$ choose a fixed offset $d$
with $5^{3^d}\ge Q$. Then $K_r H_r(Q)\le K_{r+d}H_{r+d}(5)=o(N)$.
Also $K=o(r)$ handles every fixed integer radix. Countably many
events suffice. The separate zero-background cube-root proof passes.

**Rational images, lines 206–223.** Import the full hypotheses of
[LS-42](../../notes/phase84/Transfer/README.md) explicitly. Fix the
countable real field containing all three totals before the event,
take $v_i\in[-H,H]^d\cap\mathbb Z^d$, $X_q=\sum_i v_i W_{q,i}$,
and $y\in C\cup\{0\}$. Real columns as literally allowed at line 219
break the conclusion. At radix 2 put $v_0=W_{2,1}$,
$v_1=-W_{2,0}$, others zero. Both class sums are positive and bounded
by 2. The affine space is the line but $X_2=0$, so the identity
test fails at zero background. Unrestricted translations would also
allow $y=-f(X_q)$.

With those restrictions the transfer passes. Use $R=X_{N-1}$ and
the tail beginning **at** $N$, hence $DT_q q^{1-N}/N$.
Multiplying by the scaled increment gives Hessian error at most
$JD^2T_q^2 q^{3-N}q^{2K}/N$ in turns before the character.
Keep $f(X_l)$ exact and freeze only $\nabla f(R)$. A fixed positive
separation gives a modal witness of at least one fourth that separation
for the whole shell. Use the countable total templates on this law,
including the spliced quotients, with **vector** restriction cost
$dw\log(2H+1)$ in (4.2). Intersect these centered estimates before
choosing columns. Events for the old LS-42 sample spaces cannot be
intersected directly here.

A basis of column differences has a rational left inverse. In these
coordinates a least-degree polynomial relation would have a nonzero
formal partial of smaller degree, nonvanishing at the point by minimality.
The lifted derivative along the basis difference then forces cancellation
at base 2 and translate zero, contradicting the identically unit phases.
Rank zero leaves no nonconstant test. Nonzero restricted denominators
therefore stay nonzero. In characteristic zero a reduced nonconstant
fraction has some nonzero partial by coprimality and degree. Its numerator
stays nonzero by the preceding argument. Choose a dyadic cutoff strictly
below the denominator modulus. The splice $3z-3z^3+z^5$ has jets
$(\pm1,-1,\pm2)$ at the seams, so this is a total test agreeing
locally with the quotient.

Replace “whatever the partition” in §5.2 by “on the common event for
nonempty complementary unions”. Joint uniformity implies endpoint
normality for any partition by the equal rows. The converse needs
cancellation of every unequal row, supplied here by Theorem 4.1.

## 3. The actual Mixed interface

**Law and event.** At the same $K_r$ both proofs use index 1 with
label zero, identical slots, one shared permutation per full block,
the same deterministic remainder, and full revelation at the first
slot. Cuts, scale, retained starts and stride agree for $L=K$.
The zero-background schedules agree at every stage. For general compact
sets choose the same schedule explicitly. The cap $r/6$ is strictly
stronger than $r\log3/(4\log5)$ as an upper bound. For example
$\lfloor0.17r\rfloor$ eventually meets the latter and exceeds the
former. The sample prescriptions need not produce identical widths.
Intersect probability-one events only after identifying the law.

**Correct §§5.3, 6 and 8.** The [blind challenge](D-independent.md)
predates the builder and identified a missing premise at dispatch.
Common supplies it for one block. Mixed §3 already proves (2), including
the filtered periodic version. Neither version is open in D. For fixed
period and $M$, $L=MK$, the same rounding allows all residue
filters and $w\asymp_M L$. Each of the $M$ fresh factors loses
at most $1-1/p$ plus errors summing to $o(N)$ over starts.
The product bound follows by telescoping with factors bounded by one.
Take a limsup for each fixed $M$ before sending $M$ to infinity
on the same true sums. This requires $K=o(r)$ for those mesh bounds
at arbitrary fixed $M$. The linear-in-$r$ schedule of C §7.3
does not supply it. D chooses blocks deterministically.

**Five blind objections.** Mixed §§2–5 remove formally absent variables
after affine restriction and reduction, so $(x_2x_3)/x_2$ uses clock
3 off its pole. A zero derivative at one point does not drop $x_2^2$
from $x_2^2+x_5$. The joint restriction counts every source, the
intercept includes all faster heads through $l$, and constant rows
remain exact translations in the field. The row $(1,-1,1)$ costs
at most $4\cdot2^{2K}((2/3)^l+4(2/5)^l)$ for the two faster unit
tails. A zero first entry switches this example to clock 3. Repeated
coordinates can yield the zero character value and unit phases.
Mixed's product lift and surjection onto the sum space preserve the
descent above. Coefficients in $F(C)$ use finitely many compact
parameters after clearing denominators. The templates are countable
before specialization, with the net cost multiplied by the fixed
parameter dimension. Thus D covers the marginal cases and genuinely
mixed characters, including a shared proper union.

**[D-review](D-review.md) R1–R5.** At 9dea859c §1 fixes the finite
list with the schedule and states the all-lists condition. Section 4
counts every endpoint once. The checker at lines 82–84 now changes
the owner at 89 in source 3 alone and requires inequality. The earlier
identity is labelled consistency. Section 6 distinguishes the derivative
and grid bounds, and §1 records the trivial widths through 215 and
separate radix 239 entering at $239^3$. These objections no longer
block the interface. The ordinary paired weight needs no radix-239
input. This comparison checks the repaired D source, without treating
the earlier review as a replay of that version.

## 4. Deterministic selection is a separate claim

**Proposition 7.1 fails for the stated domain.** Take the zero restriction
and center zero. Every truncated phase and lower mean equals 1, so every
centered sum is zero while the sum of moduli is asymptotic to
$2N/\alpha$. Even a nonconstant infinite pattern can be constant on
the current labels. Restrict restoration to fixed $q,b,h,H$, nonzero
integer $h$, and a current scalar restriction with a witnessed
disagreement. The mode and witness fixed for the shell then give the
single-frequency bound printed at line 261. For infinite patterns apply
it eventually in each fixed stratum. Nonlinear tests need §5 separation,
and mixed tests require Mixed §§2–5 at the minimum surviving radix.
Constant tests may remain in the centered list. Do not claim cancellation
for every listed test or uniformity over patterns with arbitrarily late
first disagreement.

**Propositions 7.2–7.3 need a total scoring rule.** The eight hidden
blocks and $9K$ affected starts per ordinary test for the triple pass.
For the latter use $\alpha\ge\log_5 2>3/7$ and $K\ge3$.
Resampling the entire lower average, including trial choices after the
lower cut, gives centered forecasts. The mean-zero change cancels the
cross term, giving $36K$ per pair, $1296T'K^2$ per step and
$6480NT'K$ overall. These calculations concern the chosen surrogates.
They do not by themselves approximate the intended phases.

* Specify zero as sole center, the minimum assigned radix as clock, exact
  power cuts and the actual template syntax. The inherited
  [LS-39 §2](../../notes/phase84/Computable/README.md) and
  [A §2](../../notes/phase85/Efficient/README.md) use the single endpoint
  argument $\ell=\ln2$, a box of radius $r$ or $K$ for inputs,
  and $3^{3N}$ to amplify its approximation error. On clock 5 even
  $b=5,n=3N-1$ eventually gives a retained start with
  $b^n>3^{3N}$. A constant height-$H$ input at 5 already exceeds
  $H$ in magnitude at the first slot. The imported error proof fails.
* For the advertised linear marginals the simplest repair is projection
  tests alone, one source per test, with exact rational turns and the
  inherited angle rounding. For the full list use Mixed §6's endpoint
  codes and total splice rule on a box of radius $16H$ for stage
  height $H$. Allow $r5^{3N}$ in place of $K^{3N}$ in the endpoint
  precision inequality for the triple with a separate $|h|\le r$.
  Keep the rational norm rounding in exhaustive search. With error
  $13/D$ per phase and at most $5N$ starts this costs at most
  $131/D$ per normalized score, hence $262/D<1/r$ for minimization
  at $D\ge4096r$. Compare the **rounded** minimizer with a good tuple.
  Exact real minimization is not supplied by LS-39.
* To justify “from stage 18” in §7.3 with one center, an asymptotic
  little-oh after a finite scan is insufficient. An elementary bound
  for the printed count is
  $\log P_r\le\log48+2r\log3+4\log r+r^3/72<r^3/40$
  for $r\ge18$. Use $w\le r/18$, $\log(2r+1)\le r/4$
  and bound the first three terms by $3.2r$ at 18 and thereafter by
  decreasing ratios. Also $240\cdot3^{18}>2600\cdot18^6$ and
  $3^r/r^6$ increases there, so $r^3/40<N/(2600Kr^2)$.
  The exponent constant follows from $3/7<\alpha_{\min}$.
  For §7.4 the subexponential count suffices for eventual convergence.
  Give a separate tail inequality if claiming every stage beyond 2000.

**One algorithm.** Use Mixed §6 itself for the integrated zero-background
claim over its generated field. Every fixed marginal test needed for the
theorem is eventually representable after absorbing integer frequencies,
encoding endpoints and omitting inactive inputs. Its ordinary list,
periodic windows, prefix grid, multiplicities, precision and forecasts
define its own scores. In particular $L=MK$ may meet 27 fresh blocks
in the example there. C's eight-block estimate cannot be imported.
The centers, heights, grids and schedules in C §§7.3–7.4 also do not
define the same finite list. A's original list targets radix 3.
Delete the partition-inequality conclusions at lines 17, 270 and 306.
Different objectives can have the same minimizer. No differing actual
label has been exhibited. The [A method review](A-review.md) now exists.
No assertion about the bit cost of a repaired C selector is made here.

## 5. Isolated Hail replay and next checks

From the reviewed commit I read the two LF blobs with git show. For
each mode I supplied the checker verbatim to Python on standard input
over SSH with BatchMode enabled, in a separate empty directory created
by mktemp with umask 077 and removed on exit. No checkout, uploaded
artifact or fixture was needed on Hail. I compared stdout as bytes with
the local committed expected output. Hail reported Python 3.14.4.

| Hail command | Exit | Standard error | Result |
| --- | --- | --- | --- |
| python3 -I -B - | 0 | empty | 591,604 checks, 0 failures, 3,152 bytes identical |
| python3 -I -B -O - | 0 | empty | 591,604 checks, 0 failures, 3,152 bytes identical |

* Checker SHA-256 (29,545 bytes) `0fa26122810a1462e6e669442fb9b84201b0c3d6709235b602477125c83365fc`
* Expected and both actual SHA-256 `70df03d555d774533f22eb3d7876797b153e43ca5af1bd83cc91c0303c843360`

I independently checked the envelope drop, radix-16 count, stride
example, budget base case and the tail sizes with integer
powers and rational arithmetic on Hail. These are finite controls.

**Repair the printed evidence before re-recording it.**

1. In [checker.py](../../notes/phase85/Common/checker.py) part_beta
   tests $q^{n-m}$. Its printed weight identity omits $1-\rho_m$
   for Machin. Print the power identity or include the correction and
   test the rational weights. In part_weights the tolerance is tail
   plus $10^{-70}$. All three printed decimal residuals exceed
   the tails at 261, respectively about $2.06\,10^{-81}$,
   $1.13\,10^{-127}$ and $5.66\,10^{-185}$. Remove “all below the
   certified tail bound”. Decimal rounding is separate from truncation.
2. The 144 geometry cases use exactly $(r,K)=(5,3),(5,6),(5,9),(6,12)$,
   three sources and twelve bases. The 67,023 retained starts test the
   cuts and block geometry. The lower-cut and faster-tail estimates
   are not numerical consequences of the upper-cut comparison.
   The 135 decimal mesh examples and 24 midpoint measurements do not
   certify the quadrature inequality or all frequencies.
3. The 64-leaf toy uses six free blocks, floating complex phases and
   a tolerance $10^{-9}(1+\Phi_0)$ in the child comparison, where
   $\Phi_0$ denotes the first child's score. Report three tolerance
   ties. Exact equality at the first binary decision also follows
   separately because the two centered child forecasts are negatives.
   The identity is numerically checked at 63 internal nodes for CD.
   The output does not certify exact minimizers of the actual algorithms.

**Next recheck.** Pin a revised Common tree, exercise the stage 63→64
transition, the zero restriction, the radix-16 block and the clock-5
endpoint cutoff. Replay both modes against corrected output. For a
retained full-list selector compare rational forecasts on a miniature
with exhaustive averages including both straddlers. Until then use
the restricted marginal paper proof and Mixed's existing joint route.

**Repository check.** The local documentation check `python -B scripts/portal.py check`
exited 1 with inherited registry warnings and four phase membership
errors. Phase85Mesh, Phase85Normality, Phase85Patterns and Phase85Potential
are absent from the phase map at the reviewed revision. Integration owns
that map. This report changes no Lean or registry files.
