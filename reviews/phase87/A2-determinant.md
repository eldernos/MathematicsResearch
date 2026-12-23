# Phase 87 A2 · Determinant and initialized waits

**Verdict — proved as written for the stated shift indices.** For $x=\log 2$,
$y_n=\|2^n x\|$ and $V(N)$ counting integers $0\le n<N$ with
$y_n\ge106/257$, I obtain, for all sufficiently large integers $N$,

~~~math
 \#\{\lceil\sqrt N\rceil\le n<N:y_n\ge106/257\}
 \gg \frac{(\log N)^{5/4}}{(\log\log N)^{3/4}}.
~~~

This gives the claimed bound on $V(N)$ and every fixed log exponent
$1+\eta$ with $0<\eta<1/4$. **Paper proof.** I find no dependence
of this bound on an unrefereed theorem. It gives neither power growth
in $N$ nor positive lower density, normality or ternary recurrence.

Independent rederivation by a separate review agent with the proposed
proof visible, 22 December 2026. Cross-model review is not independent
human peer review. No kernel check or priority judgment. Base
`2b308f095e7949a5dc0570e58d09eab41dcfa628` ([dispatch A2](../../docs/phase87-dispatch.md)),
reviewed by git show at `44b4727df41ecee2ff5b1748b2daaaff4daee764`,
[Frequency.md](../../notes/phase87/Visits/Frequency.md) blob
`4b46cffc535a4a1afce2871fb9dcd3f9884b630d`. The two commits are on
different branches. The dispatch, AGENTS and Phase 86 logarithm notes
agree. Equation numbers below are those of the reviewed blob.

| Obligation | Result | What it supplies |
| --- | --- | --- |
| §§1–2 | Passed | Obstruction, exact gap criteria and initialized run approximants |
| §3 | Passed | Full jet rank for arbitrarily large heights with the stated spacing |
| §4 | Passed | Exclusion of a separated tuple, uniformly in the cofactor |
| §5 | Passed | Total exceptional logarithmic length, gap tail and count |
| §§6–7 | Passed | Signed identities and limited consequences |
| §8 | Passed within range | Finite certificate only |
| S | Conditional | Separate fixed-prime comparison only |

**Notation to tighten.** Write $v\in\mathbb Z_{\ge1}$ inside the
definition of $\mathcal E_d(D)$, as specified by “shift indices” in §4
and used throughout. The real-variable reading would be false for
every $d,D$ by taking $v=\log_2(k/(D x))$ for arbitrarily large
integers $k$. The interval cover bounds neither cardinality per
interval nor the location of the last exception.

## Interpolation input and independence

I used §3 only after fixing the entire proposed tuple. Over $\mathbb C$
I need all local coefficients of weight strictly below $H$ at the $K$
centres from (9), from columns of weight at most $H$. The first coordinates
$2^j$ are distinct and nonzero, even when some other coordinates agree.
No rank assertion uniform in the height onset is needed.

* In (5) choose a general smooth point off the other components. A
  coordinate slice complementary to the tangent space gives an isolated
  zero. The flow times for the second normal basis restrict to coordinates
  there. Substitution of the varying starting point into Taylor coefficients
  cannot restore a low-weight term since each such coefficient vanishes
  along the component. The monomial ideal of weight at least $\delta$
  contains the restricted equations, giving the lower length bound by
  floors in the simplex. For the upper bound $k$ generic combinations
  cut down dimension successively, enlarging the local quotient. The
  pure power substitution is finite free of rank $\prod_A(a w_i)$ and
  keeps the origin isolated. The ordinary degree bound upstairs is $aT$.
  This gives (5) with exactly one factorial.
* For varying $Y$, positive directions span modulo the tangent space.
  A nonzero normal $D_0$ permits one replacement, with ratio
  $\theta^{k-1} w_i/v_0$. If tangent, its flow preserves the smooth
  locus locally. Apply exponential independence to **every polynomial
  vanishing on the component** (clear Laurent denominators). The
  diagonal translation in the positive variables then preserves it,
  so the positive images sum to zero. At least one nonbasis image has
  a nonzero basis coefficient, since a basis cannot sum to zero.
  Orient the exchange to obtain $\theta^k w_{\rm larger}/w_{\rm smaller}$.
  Either ratio exceeds $C_*$ under (3), contrary to (5). This avoids the
  general subset comparison of [Liu, Jiang and Zhang, v3, (6)](https://arxiv.org/pdf/2610.10192v3#page=5).
* For a hypothetical violating curve the strict volume inequality gives
  a polynomial of local order at least $(1+3\sigma)T$. The fields in
  (4) preserve the global bound and spend at most their local weights.
  Derivatives through cost $\sigma T$ vanish on the curve by the zero
  versus pole count on its normalization. Nested components containing it
  have dimensions in $[1,m]$. Equality at adjacent levels gives exactly
  the extra derivative margin $\sigma T/(m+2)$ for (5). The exchange
  forces constant $Y$, where one nonconstant coordinate already gives
  the factor $1/\theta>1+\sigma$ because at most one centre occurs.
* In the projective closure, the constant and pure powers certify degree
  $R d_W$ branch by branch. Truncating the logarithm modulo $t^{R/v_0}$
  preserves the ideal, including after pullback to each branch, with order
  $R h_P$. Thus (6) tests all noncontracted curves meeting the centres.
  Infinity misses them and $-E$ is relatively ample. For $b>1$ large,
  $A-E$ is the sum of $A-(1+\sigma)E$ and $bA-E$ with respective
  coefficients $(b-1)/(b(1+\sigma)-1)$ and $\sigma/(b(1+\sigma)-1)$.
  The second class is ample. High powers therefore have vanishing first
  cohomology. The Rees algebra is Noetherian and generated in degree one
  over each affine base. Thus the pushforward is the ordinary $I^n$
  eventually. Leray in degree one gives the needed injection, and
  ambient Serre vanishing lifts sections. Since $I^n$ has order at
  least $nR$, prescribing modulo it suffices. Multiples $H=nR$ suffice.

I checked the classical clauses in [Verschelde, slide 5](https://homepages.math.uic.edu/~jan/Talks/uwo.pdf#page=5)
(isolated complex zeros with multiplicities, a statement with proof
sketch, applied to a square local complete intersection),
[Lazarsfeld, Corollary 1.4.10](https://www.math.stonybrook.edu/~roblaz/Reprints/Laz.PAG.Chapt1.pdf#page=49)
(nef plus positive ample on a projective scheme), and Stacks
[§31.33](https://stacks.math.columbia.edu/tag/01OF) and
[Lemma 30.14.3](https://stacks.math.columbia.edu/tag/01YR)
(sign of the exceptional twist and eventual graded-piece identification).
The preprint methods are acknowledged in the note. No result on a
logarithm's irrationality exponent or preprint interpolation theorem
enters this chain.

## Determinant from scratch

Write $t=t_0$, $X=A(1-\eta)$ and $\nu=1+100t$. I get exactly

~~~math
 X-\theta=t-7t^2+5t^3-4t^4,\qquad
 \nu(X-\theta)-(1-X)=92t^2-694t^3+496t^4-400t^5.
~~~

The required comparison is between two negative log bounds. The second
expression is the lower bound minus the upper before losses. With
$S=A+2t^2$ the four deficits from one in the order of (8)'s explanation
are $t^2/S$, $(1+C)t^2/(S+Ct^2)$, $2t^2/S$, $t^2/B$.
All exceed $t^2/2$ eventually. Raising the ratios to $m$ therefore
gives at most $t^{50}$, including the bounds on $K/w_0$ and $1/v_0$
since $C^m/2\le K\le C^m$. The volume product is
$(1+3\sigma)^{m+1}/2<1$, and $\sigma=o(t)$ handles the second
condition. All weights are rational. The factorial contributes
$O(m\log m)$ to $\log L_*$ and the other factors in $U_d$ fit this
budget. Rounding costs less than one per positive coordinate unit.
The factor ten in (7) leaves a ratio at least $5\log 2$ times the
required successive spacing. The first weight also clears (3) and
absorbs $(1+\log D+\log K)$ with relative cost $O(t^{10})$.

The local translation by the log remainder and its inverse preserve
the weight filtration since $T_i v_0\ge Fw_i>w_i/\theta$.
Hence the rank survives. With parameters fixed, the ratio $M/(H N_A)$
tends to $(B/A)^m/(2(m+1))$. This yields the two limits of (10),
the first bounded by $2(m+1)t^{50}=o(\eta)$ and the second at least
$t^{-46}/(2(m+1))\to\infty$. The independent column count presents
no obstruction since the row to full column ratio tends to $1/2$.

**Arithmetic.** Expand each scaled row before taking the determinant.
The coefficient of the integer vector labelled $(j,a,l)$ contains
$q^{a-\beta}$ times an integer. Indeed $a_i-\beta_i\le H/w_i$
and the truncation denominators divide $L_i$. The binomial valuation
at each newly occurring prime power gives the lcm recursion in §4,
so $\log D_H\le4HFm/v_0$. Repeated vector labels kill a term by
alternation. At most $K(1+\lfloor H/w_0\rfloor)N_A$ distinct labels
are light. Each other label contributes $e(a)\log 2\ge AH-H/w_*$.
Subtract the full row sum of $e(\beta)\log 2$ before taking the
common divisibility. This bound survives addition even with signs.
Undoing the scaling restores that exact sum and adds the nonnegative
row contribution from $D$. Each column costs at most
$H+H\log D/w_*$. Thus (11) follows even for even $D$ and unreduced
numerators. The power of two is common to determinant terms after
multilinear expansion, which is essential to this step.

**Analytic.** For a series variable $T$, put $z=jx+\log(1+T)$.
Exactly $e^z=2^j(1+T)$ and the other factors have base
$z+j(p_i/q_i-x)+(G_i-\log(1+T))$. Choosing the latter two errors
and $u_i$ a total of $a_i$ times leaves the vector-valued function
$f_a$ in the note. The log remainders selected $\gamma_i$ times
spend $\sum T_i\gamma_i\le s$, so they lose at most $\nu H/F$
from the approximation exponent. The rational error has magnitude
at most $K\exp(\nu-\nu w_i)/D$. Dropping $1/D$, allowing
$4^{|a|}$ and using the radius $1/2$ for the tails gives exactly
the scalar cost in §4. The second radius-$1/2$ estimate costs
another $H\log 2/v_0$. On $|z|=4K$, the column binomial is at
most $2^{|\alpha|}$, giving $4HK/w_0+H\log(8K)/w_*$ in the log.
Since $|z_j|\le K\log 2$ on the small circle, the factor $2^{-l}$
is conservative. The coefficient vectors now depend only on $(a,l)$,
even across different $j$. Keeping $j$ as a label here would lose
the collision bound.

If at least $(1-\eta)M$ labels are heavy, summing $w\cdot\beta$
costs at most $\theta MH$, giving $-\nu(X-\theta)MH$. Otherwise
distinct nonnegative degrees for each light $a$ cost at least
$(\eta^2 M^2/N_A-M)/2$ in total degree. Half the decay then saves
at least $(\log 2)(100-1/H)MH/4>2MH$. The remaining half sums
absolutely. All finite per-row choices have polynomial growth in
$H$ at fixed dimension and $\log M!=O(M\log H)$. This checks (12),
including $\log(4K)+\log(8K)=\log(32K^2)$. Combined losses per
$MH$, after passage along the unbounded rank heights, are bounded by

~~~math
 O(t^3+t^{10}+(1+t^{-3}m)t^{50})=o(t^2).
~~~

The positive margin survives. First fix any sufficiently large $d$,
then any $D$ and alleged tuple, then send $H$ to infinity. No height
threshold has to be chosen uniformly over those tuples. The subsequent
uniform estimates exclude even one such tuple for each $D$.

## From actual starts to a count

At depth $i$ the returning left value lies above
$\ell=1/2-(b-1)(h_{b^2}(k-1)-1/2)/(b+1)>1/(b+1)$.
On $(\ell,b/(b+1)]$ the next value is at least $b/(b+1)$
and the next retained value lies in the same interval whenever present
by the strict upper bound on the intervening value. The affine coordinate
in §2 conjugates the two steps to $F_{b^2}$ on both branches.
A midpoint maps to $b/2\ge1$ and can only be terminal. A depth-zero
right sample is also terminal. The first retained sample is the return
itself, so nonempty runs advance consecutively until the final clipping.
An empty run contributes nothing. A singleton costs at most unit
distance from its branch fixed point, and backward expansion gives
$b^{1-a}$ for length $a$. The inverse contractions and final halving
have denominators dividing $D=2\prod_{i=0}^r(2^{2^i}+1)$, including
the final fixed point. The actual nearest integer and sign give (2)
at the **original** shift. In particular $D=131070$ at depth three.
At a hit $3y_n\in[318/257,3/2]$ gives the triple threshold exactly.

Put $b'=ua$. The long-piece condition is exactly what allows at least
$z=v$ in

~~~math
 v\le z\le h=\left\lfloor\frac{v+b'-u-\log_2 D}{1+1/d}\right\rfloor .
~~~

Indeed multiply the same error by $D2^z$ and use the integer
$2^{z-v}P$. Dropping $\log_2D$ could introduce false exceptions.
All these integers are above the cutoff, including nonsampled indices.
Since $u+\log_2D\le v/d$, we have
$v+b'<(1+1/d)(h+1)+v/d\le 2h+3/2\le4h$.
Greedy half-open covering stops at most at $m-1$ intervals since
an uncovered right endpoint is eligible for the next separated start.
Dilating each right endpoint by four covers every unit through $h$
and the remaining tail up to $4h$. They cover **all** the long pieces
for this $d,D$ together. Integrating $dz/z$ over disjoint clipped
pieces costs at most $m\log(4R_d)=O(m^2\log m)=O(d^4\log^3 d)$.
There is no bound on the sum of their ordinary lengths here.

Every short piece costs at most $2/d$ in log length. A finite segment
of a hypothetical infinite miss tail would cost at most the global
budget plus $16/d$ at depth three, a contradiction as its end grows.
For a fixed $d$ this also bounds individual log gaps. Charge the hit
unit at most $1/d$, then eight possible short runs. All portions before
the cutoff cost at most $\log P$ together, including the gap straddling
$P$, whose remaining misses can be decomposed afresh at $P$. This gives
(14) since $\log P=O(m\log m)$ at fixed depth. Taking $d=\lceil100/e\rceil$
for small $e$ leaves at least $(1/2-17/100)e$ per gap with $g_j>e n_j$.
Hence $B_J(e)\ll e^{-5}\log^3(2/e)$ uniformly in $J$, extending through
$e=1$ by monotonicity. Thus each fixed relative threshold is exceeded
only finitely often. There is no effective last index here.

The two means in §2 telescope and testing $N=n_{J+1}$ gives necessity.
Between such endpoints the count stays constant, giving sufficiency.
The bounded log gaps justify the converse from negligible frequency of
each fixed relative size to vanishing mean. With $L=\log N$ and
$d=\lfloor\lambda L^{1/4}/(\log L)^{3/4}\rfloor$, the global budget
is $O(\lambda^4 L)$ and $\log U_d=O(\sqrt{L\log L})$. On
$[\lceil\sqrt N\rceil,N)$ the available length is $L/2+o(1)$.
Choose $\lambda$ small. For $H_r$ hits, at most $H_r+1$ miss intervals
including both ends cost at most $4(r+1)(H_r+1)/d$ outside the global
budget, plus hit cost $H_r/\lceil\sqrt N\rceil$. This proves the stated
interval result and the uniform bound $\gg dL/(r+1)$ for
$2^r\le L^a$ with fixed $a>0$. The product bound in
[Moving](../../notes/phase86/Logarithm/Moving.md) then gives the
stated log-log loss for polynomial tolerance. Transition directions
alternate among all binary changes, giving both bit lower bounds
after allowing one endpoint.

### Clarify the last sentence of §5

The **same rate** at exponentially small tolerance does not follow
by this substitution. A weaker divergent count does follow. This is
an additional deduction for separate review, beyond the pinned claim.
For any fixed $0<\delta<\rho<1$ take the first $2^r\ge1+N^\delta$
and $P=\lceil N^\rho\rceil$. Then $\log D=O(N^\delta)$ and both
cutoffs are at most $N^{\delta+o(1)}$. The same argument has
$(1-\rho)L+o(1)$ available, so choose $\lambda$ small in terms of
$\rho$. Now $r+1=O(L)$, whence $H_r\gg_{\delta,\rho} d$ even
after subtracting one. Since the limiting height minus $c_r$ is
less than $2^{-2\cdot 2^r}$, these hits clear the limiting height
minus $2^{-N^\delta}$. Overshoots count. No assertion at $\delta=1$
or at the limit itself is needed.

## Controls, comparisons and scope

* For Kempner the next one at $D$ gives a hit eventually just at
  $D-1$, since away from it the main term is at most $1/4$ and
  the tail is uniformly $o(1)$. Thus the count is $\log_2 N+O_c(1)$
  for the specified fixed levels. For the separate truncation choice
  $4Q<2^D\le16Q^2$, the odd numerator precludes equality and the
  tail uses less than half the $1/(Q2^D)$ separation. This gives
  $1/(32Q^3)$ strictly. [Shallit, Theorem 11 and example on PDF p. 8](https://cs.uwaterloo.ca/~shallit/Papers/scf.pdf#page=8)
  explicitly treats $2\kappa$. Bounded partial quotients there give
  $\|Q\kappa\|\ge\|2Q\kappa\|/2\ge1/(8Q)$. The weaker obstruction
  already beats [Marcovecchio, Acta Arith. 139 (2009), Theorem 1.1(1)](https://www.impan.pl/shop/publication/transaction/download/product/82234#page=1)
  eventually. That theorem is on PDF page **1**, so change the page
  fragment in §1. No moving-target optimality follows.
* I checked [Krisman, Hexagon 2612.00426v1, Theorem 1.2, p. 2](https://hexagonmath.org/pdf/2612.00426v1#page=2)
  against the separate application. The statement covers $(u,s,v)=(1,2,0)$,
  any fixed finite prime support, all integer numerators and sufficiently
  large smooth denominators without reduction. With support from $2D$
  and excess $1/(2d)$ the long-run error divided by the asserted lower
  bound is at most $D^{-1+1/(2d)}2^{-v/(2d)}$ by (2). Fixed $r,d$
  therefore suffice. Letting $d$ increase after the eventual statement
  gives vanishing relative gaps and arbitrarily many hits by fixed
  subdivision. This remains **Conditional** on S and gives no stated
  rate. Source checks here concern statements and applications, without
  certifying preprint proofs or designating any preprint as refereed.
* The odd series is $2\operatorname{arctanh}(1/3)=\log 2$. Summing
  the geometric envelopes of the tails gives the factors $1$ and
  $1/4$ in §6. The numerator updates add exactly the next terms.
  In (15) the two head errors leave the head difference with negative
  sign, so the positive update cancels it. The first error pays $2^h$.
  Sparse truncations give increment $D$ (unit for $D=1$), a half
  shift cancels, and the common floor shift misses by less than
  $D2^{v-T}$. None preserves the initialized exponential identity
  at $j=1$ for a nonzero shift. Laurent terms with index $-i$ carry
  $2^i$, and the absolute coefficient sum is at most $6^s$.
  Substituting $Z_{s,v}=Q_vL_s I_s-L_s A_s e_v$ cancels the error
  at equal starts and gives the **positive** increment term at separate
  starts as stated. At $s=v$, the PNT gives exponential base
  $2e(3-2\sqrt2)<1$ for the integral term with fixed $D$. No gain
  over the adjacent subtraction follows.
* For §7, the first $J$ characters cost at most $4\pi\delta(2^J-1)$
  by Lipschitz comparison. Each subsequent term costs at most two.
  Since $1-\cos(2\pi c)>1$, $b\le V(J)/4$ retains a positive multiple
  for large $J$. The head deficit needs only one comparison and later
  deficits are nonnegative. The defect alone has bounded deficit at
  $b=1$. Demodulating gives exactly the real deficit of $x$ on
  $[J+1,J^2)$, covered by the interval theorem minus one possible hit.
  The literal tails are $o(2^{-M})$ and $c_4-c>0$ absorbs both
  multipliers. Finally $3^n\rho_3(s)<3^{-6n}$ at the stated odd cut.
  The eventual $Q^{-6}$ bound from [Literal §1](../../notes/phase86/Logarithm/Literal.md)
  at $Q=3^{n+1}$ gives the reverse margin $3^{-5n-6}$ after scaling.
  This proves the trit criterion, with unbounded passes still open.

## Hail replay and adversarial endpoint check

Clean base, isolated Linux x86_64 scratch copy from the reviewed commit,
CPython 3.14.4, GCC 15.2.0. Export the two files with `git -c core.autocrlf=false archive 44b4727d:notes/phase87/Visits frequency.py frequency_expected.txt`
and extract on Hail. The initial Windows archive with automatic CRLF
conversion gave a mismatch at byte 81. I reproduced both transformed
hashes by LF to CRLF conversion alone. The corrected replay used exact
Git blob bytes, checked against git show.

~~~sh
sha256sum frequency.py frequency_expected.txt
python3 -I -B frequency.py > natural
python3 -I -B -O frequency.py > optimized
cmp natural frequency_expected.txt
cmp optimized frequency_expected.txt
sha256sum frequency.py frequency_expected.txt natural optimized
~~~

Both runs completed with exit zero (0.050 and 0.110 seconds), both
comparisons passed and inputs remained unchanged. SHA-256 for
[frequency.py](../../notes/phase87/Visits/frequency.py) was
`63fb4904d10ee9c74add4d51c9cbecf7802f8bf341454fc2da8f5a87064050e5`.
The [expected output](../../notes/phase87/Visits/frequency_expected.txt)
and both outputs gave
`46a5d396675331af59bfc134ab61621c3a2f7c17d1b0e52aa2cd135214b4df92`.

I inspected the exact Fraction and integer checks with explicit exceptions.
The loops visit 448 binary and 128 odd terms through 255, five sparse
pairs times three offsets times two histories, 60 cross-order tests,
144 entries and 36 length grids. The linked tests use rounded numerators,
which need not be the run centres. The sparse increment is checked
separately on truncations. The rectangular matrix is block upper triangular
in the three indicated indices. Each diagonal block is cubic Hermite
evaluation at 1 and 2 with the last derivative doubled, hence determinant
$2(2-1)^4=2$, explaining the absolute determinant 8. This does not
test the asymptotic rank or the analytic collision estimate.

I independently scanned the endpoint powers without the checker's
bit-length formula for the floor. The following on Hail via
`python3 -I -B -O -` printed `7697 296 7401 143` (all, short, long,
last admissible at exact equality), exit zero.

~~~python
from itertools import product
n = small = large = eq = 0
for D,d,u in product((1,6,131070),(2,5,17),(1,2,4,8)):
    v = d*(u+D.bit_length())+3
    for b in range(u,6*v+1,u):
        n += 1
        cap = 2**(d*(v+b-u))
        val = D**d * 2**((d+1)*v)
        if val > cap:
            small += 1
            if d*b >= 2*v: raise ValueError
            continue
        large += 1
        z = v
        while val*2**(d+1) <= cap:
            z += 1
            val *= 2**(d+1)
        eq += val == cap
        if v+b >= 4*z: raise ValueError
print(n,small,large,eq)
~~~

The certificate is finite. The count rests on the uniform proof above.
