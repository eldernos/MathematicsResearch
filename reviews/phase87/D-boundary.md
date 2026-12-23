# Phase 87 D · Binary waiting times at exponent two

**Verdict — incomplete at one local step.** For $y_n=\|2^nx\|$, let
$T=t+1$ be the exclusive end of an interval of misses $y_n<c_r$ starting
at $p$. The two quadratic bounds on $T$ pass. The proof of the
**Conditional** $2^{-\kappa N}$ refinement contains a false comparison
in [ShortDenominator, lines 115–120](../../notes/phase87/Transfer/ShortDenominator.md#conditional-refinement-with-the-two-part-of-the-denominator).
The one-step identity in [A-blind, lines 96–112](A-blind.md#terminal-sample-and-induction)
repairs it with the same constants and every fixed $0<\kappa<1$.
[Boundary, lines 194–196](../../notes/phase87/Transfer/Boundary.md#controls-and-limits)
also needs to retire the open question answered by the companion note.

Fresh model review at `0d62e6fb2b7bf6bdf2f5fff4044364d8a59d0a2b` using
[AGENTS](../../AGENTS.md), [dispatch D and A1](../../docs/phase87-dispatch.md),
the two notes, [Phase87Visits](../../NormalityChecker/Phase87Visits.lean)
and the A reviews. Cross-model review is not independent human peer review.

## Failed terminal inference and exact replacement

Use the short note's $u=2^i$, $b=2^u$, $f=b/(b+1)$, $d=(b-1)/(b+1)$,
$D_i$, $L_i$, and $h=h_b(r-i)$. For $i<r$ one has
$2c_r>2c_i=1-D_{i+1}$, the reverse of the inequality used there.
A terminal right sample $w$ at $l<t$ can even be **below** $f$.

Take $r=2$, $p=0$, $t=2$, $x=29/73$. The folded samples
$58/73,30/73,60/73$ all lie below $14/17$. At depth one the singleton
at $l=1$ is $w=2-3(30/73)=56/73<4/5$. This is a counterexample to
the geometric step only. Equality is possible too, with $x=2/5$ on
the same interval. This is the first possible configuration by depth
and length, since $l<t$ requires $u>1$ and the final depth cannot skip
a surviving successor.

**Replace the inference as follows.** For right $w$, folding **one
original step** gives
~~~math
2y_{l+1}=1-2D_i(w-1/2)=L_i(F_b(w)).
~~~
Both affine expressions on the right have slope $-2D_i$ and agree
at $f$. If $l<t$, strict survival and $L_i(h)=2c_r$ give $F_b(w)<h$
by positive slope of $L_i$. At $i=r$ this contradicts $w<h=f$.
Otherwise $h-f=d\,h_{b^2}(r-i-1)/b<d/b$. Since
$F_b(w)-f=-b(w-f)$ and $w<h$,
~~~math
-d/b^2<w-f<d/b.
~~~
Thus $|w-f|<1/b$ as required. For $l=t$, use $|w-f|\le d/2$.
Together these give $|w-f|\le d\,2^{-(T-l)}$ because $1\le T-l\le u$.
This last upper bound on the remaining duration matters for odd gaps.
No extra sample at $l+u$ has been assumed.

**Finite check only.** On Hail with `python3 -I -B -O` and exact
`Fraction` arithmetic, the odd denominators $3\le q\le55$ from A-blind
gave 534 equal and 82 above among the 616 cases $l<t$. All denominators
$3\le q\le73$ gave 11 below, 2198 equal and 288 above. The corrected
bounds passed. To reproduce, count representations $x=a/q$,
$1\le a\le\lfloor(q-1)/2\rfloor$, $0\le t\le20$, $0\le r\le4$.
Form the folded list through $t$ by rounding each $2^jx$ independently,
discard nonsurvivors and strip the root left prefix. In a nonempty
list take the maximal initial right run of length $m$. If it exhausts
the list, compare the last value with $f$ when $l<t$. Otherwise advance
$v$ by $mu$, transform entries $m,m+2,\ldots$ (zero-based) by
$(f-w)/d$, double $u$ and repeat. No arithmetic premise follows from
this grid.

## Short denominator and duration

**Passed, Paper proof.** Assume $|x-P/Q|\ge c/Q^2$ for all integer
$P$, integers $Q\ge Q_0$, $0<c\le1/2$, $2^p\ge Q_0$.
The right predecessor exists for every retained parent, including
the first return. Undoing those predecessors subtracts
$1+2+\cdots+2^{i-1}=u-1$ (zero at the root), so $q=v-u+1\ge p$.
The inverse changes fix $1/2$ with slopes $-d$ and the predecessor
maps have slopes $d/b$. Consequently $L_i'=2D_i/b$ and
$L_i(f)=2c_i=1-D_{i+1}$. With $T_i=\prod_{j<i}(2^{2^j}-1)$ odd,
$D_{i+1}=T_i/(b+1)$ and $(b+1)c_i$ is integral. Keeping the actual
sign at $q$ gives exactly
~~~math
Q=2^q(b+1)=2^v(2+2/b),\qquad |x-P/Q|=2^{-v-1}D_i|z-f|.
~~~
Keep this representation even if reducible. Its two-adic valuation
is exactly $q$.

Write $a=\log_2(1/c)$, $B=\log_2(9/(2c))$, $A=2p+a+B$.
Root doubling gives $v_0+1\le2p+a$ or, if all left, $T+1<2p+a$.
At a return use $m$ expanding steps, at the last sample of a terminal
run use $m-1$. Comparing with $c\,2^{-2v}/9$ gives respectively
$v_{i+1}\le2v_i+B$ and $l\le2v_i+B$. Hence $v_i\le2^i A-B$.
At early termination $T\le l+u\le2^{i+1}A-B+2^i$ for $i<r$.
At full depth the singleton gives $T\le v_r+2^r$. Both imply
~~~math
T\le 2^r(A+1),\qquad T-p\le 2^r(A+1)-p.
~~~
The first is a bound on the end index. For an integer hit deadline
with this weak inequality use $\lfloor2^r(A+1)\rfloor+1$ as exclusive
end. This part never uses the failed terminal inference.

For $\sqrt2$, the nonzero integer $2Q^2-P^2$ and
$|\sqrt2+P/Q|<4$ for errors below one give $c=1/4$, $Q_0=1$.
At $p=0$, $A+1=3+\log_2 18<8$. For $N\ge8$ the largest dyadic
$s\le N/8$ gives $T<8s\le N$ and $2s>N/8$, including $N=8$.
The strict tail estimate and $\|3\cdot2^nx\|=3y_n-1$ on the closed
interval $[1/3,1/2]$ give both strict targets. This particular example
already has $y_0=\sqrt2-1>\theta$ since
$\theta<106/257+2^{-16}<\sqrt2-1$. The substantive result is the
uniform bound for arbitrary admissible $p,c$. For any fixed such $p$
take the largest dyadic $s\le N/K$ with $K>A+1$, giving tolerance
$2^{-N/K}$ for $N\ge K$. Replace Boundary's open claim with a link
here and retain the distinction from a growing lower bound on $n$.

## Conditional application after the correction

For each fixed $0<\eta<1$ assume
$|x-P/Q|>2^{v_2(Q)}Q^{-2-\eta}$ eventually for all representations.
Take $\lambda=1+\eta$ and fix $p$ with $2^p$ beyond that cutoff.
At the root $v_0+1<\lambda p$ or $T+1<\lambda p$ if all left.
At a return the exact denominator gives
~~~math
v+um<\lambda v+u+(2+\eta)\log_2 3-2.
~~~
For a terminal block the corrected deviation gives this same bound
with $T$ in place of $v+um$. Even charging one more unit at $l=t$
leaves the additive constant below 5. At depth $r$ take $T=v_r+1$.
Padding the increasing recursion from $\lambda p$ gives explicitly
~~~math
T\le\lambda^{r+1}p+5\frac{\lambda^r-1}{\lambda-1}
 +\frac{2^r-\lambda^r}{2-\lambda}+1.
~~~
For fixed $0<\kappa<1$, first choose $0<\eta<1-\kappa$.
The least dyadic $s\ge\kappa N/2$ has $s<\kappa N$ eventually and
$\lambda^r=o(N)$. Thus $T<N$ for large $N$. Equality $2s=\kappa N$
is harmless by the strict product gap. Neither $\eta=0$ nor
$\kappa=1$ follows.

On 22 December 2026 I checked the statements in [Krisman v1, Theorem 1.1, p. 2](https://hexagonmath.org/pdf/2612.00577v1#page=2)
for $x=u\ln s+v$ with rational $s>0$, $s\ne1$, rational $u\ne0,v$,
and [Yu v1, Theorem 1.1, p. 3](https://arxiv.org/pdf/2612.11441v1#page=3)
for $\pi$ separately. Take denominator prime set $\{2\}$ and Yu's
numerator set empty. Yu omits $P=0$, immediate for $\pi$. Both allow
unreduced inputs with arbitrary odd part. Fixed smooth support alone
misses the pairwise coprime factors $2^{2^i}+1$. These applications
remain **Conditional**. I did not reprove the preprints, replay their
formalizations or extract effective onsets.

## Direct recurrence, thresholds and formal scope

**Passed, Kernel-verified.** In [Phase87Visits](../../NormalityChecker/Phase87Visits.lean)
`root_trail` supplies the folded dynamics and integer encoding.
`split_run` takes the first change or exhaustion. A midpoint is right
and cannot survive another sample, and equality at the ceiling is a
hit (already $x=1/3$ at depth zero). `Trail.return_trail` keeps the
actual return, whose transformed coordinate is strictly right.
`right_wait` needs no further left charge. Empty intervals, an empty
first run, singleton returns and exhaustion between grid points are
covered. At zero remaining depth a right successor would exceed $f$.

`run_error` counts steps, one fewer than the number $m$ of samples.
It uses $Q=2^{v+1}(2^{2u}-1)$, the longer of the two denominators.
`Measure x a L p` requires $|x-P/Q|Q^a2^L\ge1$ for every integer
numerator and natural $Q\ge2^p$. The strict size bound
$Q<2^{v+1+2u}$ gives $v+um<av+(2a+1)u+a+L$ even with weak measure.
Zero or one sample also works directly for $a\ge2$, $L\ge0$.

* At $a=2$, after the left charge start at $V_0=2p+7+L$.
  For $V_{i+1}=2V_i+5\cdot2^i+2+L$, the normalized increment of
  $(V_i+2+L)/2^i$ is exactly $5/2$. Thus `quadratic_wait` gives
  $T<(4p+23+4L+5r)2^r-(2+L)$ after $r+1$ right charges. The ceiling
  works even at integral equality. For $\sqrt2$, `sqrt_two_measure`
  discharges $L=2$, giving $(4p+31+5r)2^r-4$ in `sqrt_two_visit`.
* At $a=\nu>2$, $L=0$, put $D=3\nu+1$. The potential
  $v+Du/(\nu-2)$ grows by at most $\nu$ per right charge.
  `power_wait` gives $T<\nu^{r+2}(p+C_\nu)$ with
  $C_\nu=D(\nu-1)/[\nu(\nu-2)]$, $C_6=95/24$, $C_8=175/48$.
  This expression is singular at two. `sixth_wait` still assumes
  `Measure`. No specific logarithm is supplied.
* `finite_product` and `threshold_product` identify $c_r$ and
  $\theta$. `threshold_error` gives the weak upper gap $2^{-2s}$
  for $s=2^r$, so `power_visit` gives a weak one-sided hit.
  For $h=\lfloor\log_2 N\rfloor$, $N\ge2048$, $23+4L\le3h$,
  choose maximal $s$ with $12hs\le N$. Then $r\le h$,
  $N<24hs$, so $2s>N/(12h)$ supplies strict slack.
  `quadratic_moving` takes the measure from $2^h$ and gives
  $h\le n<N$ with $y_n>\theta-2^{-N/(12h)}$.
  `sqrt_two_moving` needs only $N\ge2048$ since $31\le33$.

**Passed, paper deductions.** With $H=\log_2 N$, least dyadic
$s\ge N/(10H)$ eventually gives $s<N/(5H)$ and
$r<H-\log_2(5H)$. Then $4p+23+4L\le5\log_2(5H)$ suffices, including
$p=\lfloor\log_2 H\rfloor$ eventually. This gives Boundary's $1/5$
asymptotic coefficient. For an irrational quadratic root subtracting
the two polynomial values gives the stated constant since the rational
argument cannot be the other root. The triple identity, this asymptotic
deduction and both short-denominator estimates are outside the module.

For fixed $\nu>2$, the unit-coefficient conversion gives
$0<\delta<1/\log_2\nu$ since $s=O(N^\delta)$. Equality needs extra
slack. A strict bound $\mu(x)<M$ with $M>2$ allows an intermediate
$\max(2,\mu(x))<\nu<M$ and hence includes $\delta=1/\log_2 M$.
A mere $\mu(x)\le M$ gives every smaller positive $\delta$ by taking
$M<\nu<2^{1/\delta}$. Thus $\nu=8$ alone gives $\delta<1/3$,
$\nu=6$ alone gives $\delta<\log_6 2$, and $3.57455391<4$ permits
$\delta=1/2$ given that input. Exponent two in the sense $\mu=2$
allows each fixed $0<\delta<1$ by choosing $\nu$ afterwards. It
supplies neither uniform $c/Q^2$ nor the denominator gain.

## Cross-checks and replay

* [A-sharp R1 and R2](A-sharp-review.md#11-required-repairs) overstate
  two issues in [A-blind](A-blind.md). At six, $C_i<A_i+1$ suffices.
  In particular $8<2^{C_2}=4259571/524288<16$, so an integer time
  strictly below $6v+C_2$ is **at most** $6v+3$, even at depth two.
  This works for $T$, a return and $l+u$ alike when their respective
  bounds apply. The modulus four then removes that excess for a
  return at $v=E_2$. The bounds $6p-1$, $36p-5$ and
  $6^{r-2}(216p-32)+1$ for $r\ge2$ stand. The real envelope alone
  does not give $T<6^{r+1}p$. Also $\sum_{m\ge1}z^{2m}$ is a valid
  **majorant** for $\sum_{m\ge1}z^{2^m}$ on $0<z\le1/2$.
  The unused half margin is valid. A-blind assumes $p\ge2$ and
  strict error, whereas the short quadratic proof handles $p=0$
  directly. Its use of the two identities imports no PNT or logarithm
  estimate. Keep A-blind's PNT specialization separate.
* [GF-28](../../notes/phase22/classical-targets-and-recon.md#32-kempners-number)
  supplies $L=3$ as **External input**. A precise route is
  [Shallit, Theorem 11 and example, p. 8](https://cs.uwaterloo.ca/~shallit/Papers/scf.pdf#page=8),
  stated without proof there. The partial quotients of twice the
  Kempner number are at most two, so the standard continued fraction
  bound gives $2\|q\kappa\|\ge\|2q\kappa\|\ge1/(4q)$.
  Theorems 8–9 at base four plus translation alone need care with
  the constant. For a fixed threshold in $[1/3,1/2)$ only the position
  immediately before each sufficiently late one qualifies. This gives
  $\log_2 N+O(1)$, excluding a universal positive density claim.
  It gives no sharpness assertion for moving targets.
* **Hail replay passed.** Extracted the pinned `git archive` of
  `lean-toolchain`, `lakefile.toml`, `lake-manifest.json` and the
  module in isolated scratch with a private copy of the prepared
  dependency cache. Ran the three [Boundary replay commands](../../notes/phase87/Transfer/Boundary.md#exact-formal-scope-and-replay)
  with Lean 4.36.0 (`611c117b`). Fatal-warning compilation was silent.
  All 15 public theorem reports listed only `propext`, `Classical.choice`
  and `Quot.sound`. `lake env leanchecker -v NormalityChecker.Phase87Visits`
  exited zero. Module SHA-256
  `07bac6aa8c488613eeae859f110b7992e0698e741dbe19158ef1a5971d9102a2`.
  The full repository suite was outside this review.
