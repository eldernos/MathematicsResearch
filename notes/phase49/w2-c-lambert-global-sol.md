# Phase 49 · Lane C · Rational Lambert frequencies and powers of two

Let $E=((1/2,5/8)\cap\mathbb Q)\setminus\mathcal S$. For every fixed $e\ge0$, only finitely many members of $E$ have reduced denominator $q$ with $v_2(q)\le e$. The proof gives an effective bound on $q$ and an adaptive construction for every input above that bound. In particular, every odd-denominator rational in the frequency interval is attained. For $v_2(q)\le4$, the exact exclusions are

\[
\frac{25}{48},\quad \frac{13}{24},\quad \frac9{16},\quad \frac7{12},\quad
\frac{199}{336},\quad \frac{997}{1680},\quad \frac{29}{48}.
\]

The positive-state strata at budgets 2 and 3 have 102 and 118 members, respectively. The budget-3 list adds 19 exclusions to the 99 previously certified. All 118 computed certificates are positive-state trees ending by level 4, within the kernel-verified positivity range $U_4, U_8, U_{12}, U_{16}$. Kőnig's lemma establishes that every excluded rational also has a finite signed certificate. Each fixed-depth positive-state, pure signed, and hybrid stratum is finite, with an effective bound, for every $k\ge0$. The inclusion and finiteness arguments use a single constructed positive path at each input, without assuming global positivity of arbitrary chains. Whether $E$ is finite is **Open**. It is infinite exactly when the denominator valuations of its members are unbounded.

**Evidence by claim.**

- **Kernel-verified.** The five exclusions $9/16$, $7/12$, $19/32$, $13/24$, and $29/48$ are the public Lean theorems `nine_sixteenths_not_mem`, `seven_twelfths_not_mem`, `nineteen_thirty_seconds_not_mem`, `thirteen_twenty_fourths_not_mem`, and `twenty_nine_forty_eighths_not_mem`. [Lean exclusions](../../NormalityChecker/LambertDivisibilitySpectrum.lean#L1596)
- **Lean-supported paper proof.** Odd-denominator attainment, effective finiteness at bounded $v_2(q)$, and finiteness of fixed-budget positive-state strata use the Lean block identities and carry laws. Soundness for positive-state exclusions inside the positivity horizon also uses the Phase 48 paper obstruction for denominators dividing 24. Through level 4, the positivity itself is kernel-verified. [Lean block recursion and bounds](../../NormalityChecker/LambertDivisibilitySpectrum.lean#L738) · [Phase 48 divisor obstruction](../phase48/w1-b3-lambert-landscape-neon.md#3-negative-escape-lemma-stabilized-denominator-laws-and-exact-boundary-family-classifications)
- **Paper proof.** Existence of finite signed certificates, the signed and hybrid stratum bounds, and computable enumerability of $E$ follow from the bounded-preimage and finite-branching arguments in §2.
- **Finite certificate.** The exact small-valuation classification and all 118 positive-state exclusions use exhaustive finite checks with the paper proofs of candidate completeness and sound pruning. The remaining 113 exclusions rely on this evidence, including the 19 new roots. [Exact replay](../../scripts/phase49_c_lambert_global_sol.py)

Cross-provider AI review is not independent human peer review. [Cross-provider review](r-c-global-review-sonnet.md)

## 1. A positive adaptive construction with strict floors

Use $u_r=U_{4r}$, $c=c_r$, $b=m_{4r}$, $p=m_{4r+1}m_{4r+2}$ and $j=m_{4r+3}$. Write an incoming residual as $x$ and its output as $v$. Set $z=bx-1$ and $h=1-pz$. The identities are

\[
v=c-jh=bpj x+c-j(p+1),\qquad
u_1=2-j_0(1-p_0(2f-1)),
\]

where $p_0=m_1m_2$ and $j_0=m_3$. The carry is determined before choosing the block. It equals 1 at odd indices, is at least 2 at even indices, and satisfies $c_r\le4r+2$. The carry at level 2 for $m_1=2$ is 3. A bounded prescribed residual sequence satisfying the identities realizes the prescribed frequency. Indeed the error after prescribing the first $R$ subsequent blocks is $u_{R+1}/a_{4R+4}$, and $a_{4R+4}$ grows at least geometrically. The same telescoping applies to a tail after an arbitrary prefix. [Phase 48 identities and convergence](../phase48/w1-b2-lambert-constructions-sol.md#1-block-identities-and-convergence) · [Phase 48 carry classes](../phase48/w1-b3-lambert-landscape-neon.md#1-exact-2-adic-reachability-and-the-global-positivity-horizon)

For real $y$, let $[y]_{<}=\lceil y\rceil-1$. If $d>0$ and $j=[c/d]_{<}$, then $0<c-jd\le d$ and $c-jd\le c/(j+1)$. The second inequality follows from $d\ge c/(j+1)$, and equality there requires $d=c/(j+1)$. For $0<z<1/4$, take $p=2[1/(2z)]_{<}$. Then $p\ge4$ is even, $pz<1\le(p+2)z$, and

\[
0<h=1-pz\le\frac{2}{p+2}\le\frac13,\qquad h\le2z.
\]

The following paper proof adapts the public Lean theorem `irrational_two_block_cover` to rational inputs. Its helpers `cover_carry_one`, `cover_carry_two`, and `cover_large_carry` are `private` and cover irrational inputs. The rational exceptions come from exact divisions in the two strict floors. [Lean two-block cover](../../NormalityChecker/LambertDivisibilitySpectrum.lean#L1139)

**Initial step.** Apply the even-product rule to $z=2f-1$ and use the ordered factorization $(2,p_0/2)$. Take $j_0=[2/h]_{<}$. If $h=1/3$, then $p_0=4$, $2f-1=1/6$ and $f=7/12$. Otherwise $j_0\ge6$ and $0<u_1\le2/7<5/16$. Its denominator divides $q/\gcd(q,4)$ because the coefficient of $f$ is $2p_0j_0$. For every subsequent block the output denominator is $B/\gcd(B,bpj)$ when $B$ is the incoming reduced denominator. Every rule below uses even $p$. Each subsequent step therefore reduces $v_2(B)$ by at least one whenever $B$ is even. A positive output below $5/8$ of an odd-denominator input still has odd denominator.

**Carry 1.** Take $0<x<5/16$, excluding $x=1/4$. For $x<1/4$ set $b=\lfloor1/x\rfloor+1$, so $0<z\le x$ and $z<1/4$, including when $1/x$ is an integer. For $x>1/4$ take $b=4$. Use the even-product rule and $j=[1/h]_{<}$. The output is in $(0,1/4)$ unless $h=1/3$ or $h=1/4$. In the first case the output is $1/3$, and $x=7/(6b)$. In the second it is $1/4$, and $x=19/(16b)$ or $9/(8b)$ according as $p=4$ or $6$. All these inputs have even reduced denominator. In the first case $4\le b\le7$, since a reciprocal choice has $z=1/6\le x$. In the second the reduced denominator has $v_2\ge3$.

**Carry 2.** Take $0<x<1/4$, use $b=\lfloor1/x\rfloor+1$, the even-product rule and $j=[2/h]_{<}$. With $h=1/3$ the output is $1/3$ and the same even-denominator input $7/(6b)$ is required. Otherwise the output is positive and at most $2/7$. To enter the carry-1 interval, the only additional point to avoid is $v=1/4$.

**Carry $c\ge3$.** Take $0<x<1/4$. Use these intervals, with each endpoint treated below.

| Interval for $x$ | Choice of $b$ | Rule |
|---|---:|---|
| $(0,1/6)$ | $\lfloor1/x\rfloor+1$ | Even-product rule with $0<z<1/6$ |
| $(1/6,59/320)$ | 6 | Even-product rule with $0<z<1/6$ |
| $(59/320,25/128)$ | 5 | Negative $z$ |
| $(25/128,1/5)$ | 6 | $p=4$ |
| $(1/5,59/256)$ | 5 | Even-product rule with $0<z<1/6$ |
| $(59/256,1/4)$ | 4 | Negative $z$ |

For the even-product rows $p\ge6$, hence $0<h\le1/4$. In the $p=4$ row $11/64<z<1/4$, so $0<h<5/16$. In both cases use $j=[c/h]_{<}$ and obtain $0<v\le h<5/16$. In the negative-$z$ rows $-5/64<z<0$. Put $s=-4z$, $t=[(c-2)/s]_{<}$, $p=2t$, $j=2$. Then $t\ge3$ and $v=c-2-ts\in(0,s]\subset(0,5/16)$. At $1/5$ use $(b,m_{4r+1},m_{4r+2},j)=(6,2,2,5c-1)$, which fixes $1/5$. The remaining interior cut points $1/6,59/320,25/128,59/256$ have even denominator and are treated as stopping points in this construction. For valid outputs in this paragraph the sole further point to avoid is $v=1/4$.

**Odd-denominator tail invariant.** At odd levels the input lies in $(0,5/16)\setminus\{1/4\}$ and the next residual lies in $(0,1/4)$. At even levels the input lies in $(0,1/4)$ and the next residual lies in $(0,5/16)\setminus\{1/4\}$. The possible failures of the canonical choice, including the boundary $1/4$ at odd levels, are as follows.

| Carry | Failure | Restriction on the input |
|---|---|---|
| 1 | $x=1/4$ | This point has even denominator |
| 1 or 2 | $v=1/3$ | $h=1/3$ and $x=7/(6b)$ |
| 1 | $v=1/4$ | $h=1/4$ and $x=19/(16b)$ or $9/(8b)$ |
| 2 or greater, positive-$z$ rule | $v=1/4$ | $h=(c-1/4)/j$, so $x=(4jp+4j-4c+1)/(4jpb)$ |
| 3 or greater, negative-$z$ rule | $v=1/4$ | $s=(c-2-1/4)/t$, so $x=(16t-4c+9)/(16tb)$ |
| 3 or greater | Input cut | $x\in\{1/6,59/320,25/128,59/256\}$ |

The row conditions from the carry rules still apply. Every listed input has even reduced denominator, including the inputs giving the odd-denominator output $1/3$. The formulas preserve odd denominators, so an odd-denominator input in the required interval propagates the invariant indefinitely. The multipliers are at least 2 and the bounded residuals telescope to the prescribed frequency for the actual prefix. The initial rule reaches this tail for all $v_2(q)\le2$ except $7/12$, which is excluded.

**Exact one-block landing criterion.** For reduced $x=A/B$ and a proposed reduced $a/d\in(0,5/8)$, first require $d\mid B$. For a selected $b\ge2$ and composite $p$, put $H=B-p(bA-B)$. The landing occurs precisely when $H>0$ and $cB-(B/d)a$ is a positive multiple of $H$ with quotient at least 2. This follows from $Bj h=cB-Bv$ and is valid at every actual carry. For example, all positive landings at $1/5$ require $5\mid B$. Divisibility of $B$ by a viable denominator does not suffice. The $7/30$ example in §3 has divisor 5, but its only positive next denominator is 3. For odd $B$ the carry rules provide an infinite chain without any requirement that the denominator strictly decrease.

## 2. Effective bounds and the signed continuation tree

**Bounded-preimage lemma.** Fix $D\ge4$ and $1\le c\le C$. If a raw block prescribed in §1 outputs a rational $v>0$ of reduced denominator at most $D$, then its input denominator is at most $6CD^4$.

- In an even-product row, $1/D\le v\le h\le2/(p+2)$ and $j<c/h$ give $p\le2D-2$ and $j<cD$. A reciprocal row has $v\le h\le2z\le2x$, so $b\le2D+1$. The other positive rows have $b\le6$, and the $p=4$ row also has $j<cD$. The slope $bpj$ is at most $(2D+1)2D\,cD\le6cD^3$.
- In a negative-$z$ row, $s\ge v$ gives $t\le(c-2)D$. With $b\le5$, $p=2t$ and $j=2$, this gives $bpj\le20cD$. The fixed $1/5$ rule has slope $24(5c-1)\le120c$. Both slopes are at most $6cD^3$ for $D\ge4$.

The incoming denominator divides the output denominator times the slope. For the initial rule, $p_0\le2D$ and $j_0\le2D$ give $q\le8D^3$ from the slope $2p_0 j_0$. The independent review checked the per-row bounds and denominator identity on 440,922 input-carry pairs with no violations. [Bounded-preimage review](r-c-global-review-sonnet.md#33-bounded-preimage-lemma-checked-numerically)

**All fixed depths.** Count the initial block as reaching level 1, and a budget $k$ as allowing $k$ further block expansions. Let $G=(1/24)\mathbb Z$ and $C=4k+6$. Set $D_0=1536C$ and $D_{i+1}=6CD_i^4$. For $f\ne7/12$, the initial rule starts in the carry-1 interval apart from possible arrival at $1/4$. Any obstruction through level $k+1$ to the prescribed positive path outside $G$ is one of the following.

- A state in $G$, an input $1/4$ at carry 1, or one of the four even-denominator cuts at carry at least 3. These have denominator at most 320.
- A raw chosen block with output $1/3$ or $1/4$ that fails the required interval. Its input denominator is at most $6C\cdot4^4=D_0$ by the bounded-preimage estimate.

Starting from the obstructed state, each backward block step replaces a denominator bound $D_i$ by $D_{i+1}$. At most $k$ such steps precede the initial step, giving $q\le Q(k)=8D_k^3$. This also covers the separate root $7/12$. Thus any rational frequency with $q>Q(k)$ has a prescribed path through level $k+1$ in the positive strip and outside $G$. For $v_2(q)\le e$, use $k=\max(0,e-2)$. If the path survives this long, the denominator at level $k+1$ is odd, and the tail theorem applies. Consequently $q\le Q(\max(0,e-2))$ for every member of $E$ with $v_2(q)\le e$.

The general bound grows doubly exponentially in $k$. The first values and the sharper results from §3 show its scale.

| Valuation cap $e$ | General bound $Q(\max(0,e-2))$ | Exact result for the cap |
|---|---:|---|
| 0 or 1 | $6{,}262{,}062{,}317{,}568$ | No exclusions |
| 2 | $6{,}262{,}062{,}317{,}568$ | Only $7/12$, so the sharp bound is $q\le12$ |
| 3 | $\approx2.98\cdot10^{56}$ | Two exclusions, with sharp bound $q\le24$ |
| 4 | $\approx5.35\cdot10^{237}$ | Seven exclusions, with sharp bound $q\le1680$ |

**Globally sound signed search.** Actual residuals satisfy $-(4r+1)\le u_r<5/8$. The lower bound is the Phase 48 paper estimate B3.0(1), obtained by summing $|1-t_k|\le k$ against the geometric doubling of $a_k$. The upper bound follows from the public Lean theorem `blockTail_upper`. In each tree retain the full ordered prefix for the carry. The grid $G=(1/24)\mathbb Z$ denotes the set of residuals whose denominators divide 24. A *grid leaf* is a state pruned by the Phase 48 stabilized-denominator obstruction B3.1 because its residual belongs to $G$. A positive unit residual $1/B$ with $B\nmid24$ always admits an infinite continuation. Choose a divisor $d$ of $B$ that is 9, 16 or a prime at least 5. Then $d-1$ is composite. Use $b=B+1$, $p=(B/d)(d-1)$, $j=cd-1$ to reach $1/d$. The same formula at $B=d$ then fixes $1/d$ forever. Mark viable units and universal fixed residuals as included, using the finite arithmetic tests for these witnesses. [Global signed bound and divisor-of-24 obstruction](../phase48/w1-b3-lambert-landscape-neon.md#3-negative-escape-lemma-stabilized-denominator-laws-and-exact-boundary-family-classifications) · [Negative-state counterexample](../phase48/r-b-inf-review-astra.md)

For an unpruned state $x\ne0$, enumerate signed successors $v\in[-L,5/8)$ with $L=4(r+1)+1$. If $x>0$, the inverse identity with $c-v>0$ gives $b<5/(4x)$. If $x<0$, then $c-v=j(1+p(1+b|x|))\ge2(5+4b|x|)$, so $b\le(c+L)/(8|x|)$. The case $z=bx-1=0$ has already been absorbed as a unit state. For each other $z$, $h>0$ forces $p<1/z$ if $z>0$, and $j\ge2$ forces $p\le((c+L)/2-1)/|z|$ if $z<0$. Finally $2\le j\le(c+L)/h$. Enumerate all ordered factorizations of the composite $p$. The root is finite because $p_0<1/(2f-1)$ and $j_0<2/(1-p_0(2f-1))$. These bounds give finite branching without any multiplier cap. Every actual continuation is retained unless an inclusion witness already decides the root. Conversely every infinite branch is a genuine continuation by telescoping, since the signed enclosure grows only linearly in the level.

**The three strata.** Fix the root, pruning, and witness rules above. A root belongs to a budget-$k$ stratum if all its branches are killed after expanding levels $1,\ldots,k$ and testing the grid obstruction and inclusion witnesses at the terminal level $k+1$. A surviving branch or an inclusion witness keeps the root out of the stratum. The strata differ by the residual bounds applied before pruning.

- $E^{(k)}_{\rm pos}$, also written $E^{(k)}$ for the Phase 48 positive search, requires $0<u_r<5/8$ at every level.
- $E^{(k)}_{\rm signed}$ uses $-(4r+1)\le u_r<5/8$ at every level after the positive initial residual $u_1$. This is the pure signed stratum with no further positivity restriction.
- $E^{(k)}_{\rm hybrid}$ uses $0<u_r<5/8$ through level 425 and the signed bounds thereafter. Its soundness uses the Phase 48 paper positivity horizon. Within the kernel-verified horizon one can also use the corresponding hybrid rule with cutoff 4.

The §1 path for $q>Q(k)$ survives through level $k+1$ in all three trees, so each stratum is finite for every $k\ge0$. This extends the finiteness of the positive-state strata beyond $k=424$. The positive-state strata certify exclusion for $k\le3$ by kernel-verified positivity and for $k\le424$ by the Phase 48 paper positivity horizon. Beyond that horizon, finiteness of the positive-state stratum still holds, while a positive-state death alone does not certify exclusion. The signed strata and the hybrid strata with a certified cutoff are sound for all $k$. [Phase 49 bounded-depth proof and positivity horizon](w1-c-bounded-depth-referee-sonnet.md#26-repaired-proof-complete)

**Existence of signed certificates.** An excluded rational has no inclusion witness and no infinite path in its pure signed tree. Kőnig's lemma and finite branching therefore give a finite signed tree. In particular $E=\bigcup_{k\ge0}E^{(k)}_{\rm signed}$, and enumerating rational roots and signed budgets in parallel gives a semidecision procedure for exclusion. This is a paper existence theorem. The replay computes positive-state trees through level 4 for the 118 roots. It does not compute their pure signed death depths. The independent review found that all 19 new roots still have surviving branches in the pure signed tree at the budgets that certify them in the positive-state tree. [Signed versus positive replay](r-c-global-review-sonnet.md#44-what-the-strata-mean--and-what-they-do-not-f1)

## 3. Exact low-valuation classification and the forced window

For $v_2(q)\le4$, the canonical initial residual has $v_2(\operatorname{den}(u_1))\le2$. Besides $f=7/12$, the first possible failures are $u_1=1/4$ and $u_1=7/30,7/36,1/6$ from the carry-1 $h=1/3$ case. If the first block succeeds, its output $u_2$ has denominator valuation at most 1. The canonical seed uses $m_1=2$, hence $c_2=3$. Only the cut $u_2=1/6$ can then cause failure. If it is avoided, $u_3$ has odd denominator and the tail theorem applies. This gives a finite candidate set by direct inversion.

For an initial target $u>0$, enumerate even $4\le p_0\le2/u-2$ and $2\le j_0\le(2-u)/u$, put $h=(2-u)/j_0$, keep $h\le2/(p_0+2)$, and solve $f=1/2+(1-h)/(2p_0)$. The two inequalities $u\le h$ and $h\le2/(p_0+2)$ are precisely the strict-floor requirements. For the carry-1 target $v=1/6$, use the same inequalities with $h=(1-v)/j$. For each resulting $p,h$, put $z=(1-h)/p$. Take $b=4$ or enumerate the reciprocal branch with $b>4(1+z)$ and $b\le1+1/z$ and solve $u_1=(1+z)/b$. This yields 35 preimages of $1/6$ and 54 distinct frequency candidates with the required valuation. Each candidate is excluded by a complete positive tree through budget 2 or has a stem reaching an odd-denominator tail, a universal fixed residual, or a viable unit residual. The first two levels used for exclusion have certified positivity. The seven exclusions are those listed at the start. At valuation at most 3 the only exclusions are $13/24$ and $7/12$.

In $W_7=(341/576,19/32)$ the required stem is $(2,2,7)$ and $w=56f-33\in(11/72,1/4)$. If $w$ has odd denominator the odd-block theorem applies. If its denominator has valuation 1, the carry-1 rule either reaches an odd denominator or encounters $1/6$ or $7/30$. The former is in $G$. For the latter $b=5$ is forced for a positive child, $p=4$, and $j=2$ yields $1/3\in G$. Thus these two are the entire dead set in the window at residual valuation at most 1. They pull back to $199/336$ and $997/1680$. For any infinite family in $E$, the denominator valuations and the minimum signed death budgets must both be unbounded by §2. In $W_7$, the first of these conditions also requires unbounded $v_2(\operatorname{den}w)$, since $f=(w+33)/56$. [Phase 48 forced-window proof](../phase48/w1-b3-lambert-landscape-neon.md#6-solo-branch-pullbacks-non-3-smooth--depth-3-exclusions-and-the-open-infiniteness-problem)

## 4. Exact exclusion strata at budgets 2 and 3

For the positive-state budgets of Phase 48, the replay gives $|E^{(2)}_{\rm pos}|=102$ and $|E^{(3)}_{\rm pos}|=118$. The maximum reduced denominators are 221184 at budget 2 and 5308416 at budget 3. The exported Lean lemmas `blockTail_four_bounds`, `blockTail_eight_lower`, and `blockTail_twelve_bounds` give positivity of $U_4$, $U_8$, and $U_{12}$. The kernel also checks $U_{16}>0$ in `blockTail_four_pos`, which is `private`. The public `blockTail_upper` gives the strict upper enclosure, and its corollary `blockTail_lt_five_eighths` is `private`. All 19 new exclusions terminate by level 4 inside this kernel-verified range. The divisor-of-24 pruning separately uses the Phase 48 paper proof B3.1. The following finite inversion proves that the candidate lists cover all roots, without any denominator cutoff. [Lean upper enclosure](../../NormalityChecker/LambertDivisibilitySpectrum.lean#L743) · [Lean positivity lemmas](../../NormalityChecker/LambertDivisibilitySpectrum.lean#L806)

At the end of a canonical path, a state in the carry-1 interval can cause exclusion only if it is in $G$ (including the forbidden point $1/4$). The canonical initial pair starts with $m_1=2$, hence the carries used for inversion are exactly 1, 3, 1. A failed carry-1 choice has output $1/4$ or $1/3$ in $G$. At carry 3 the only exceptional inputs are the four cuts in §1, and any exceptional output is $1/4\in G$. Start with the points of $G$ in the relevant interval. Propagate possible failures backward, including each failed-step output and each failed-choice cut at its appropriate stage. At each stage discard a proposed input if the actual positive tree at that stage has a surviving path through the remaining budget. This filtering retains every input from a budget-excluded root following the canonical prefix, because any surviving branch there is also a surviving branch at the root. The full check at the root tests all admissible initial factorizations, with their actual carries.

The carry-1 and initial inversions are those in §3. At carry 3, for each positive even-product row and target $v>0$, enumerate even $6\le p\le2/v-2$ and integers $j\ge2$ satisfying $v\le h=(3-v)/j\le2/(p+2)$. Recover $z=(1-h)/p$ and test the fixed bases 5 and 6 or the reciprocal bases $b>(1+z)/(1/6)$ and $b\le1+1/z$. For the $p=4$ row only $b=6$ is needed with $j\le(3-v)/v$. In the negative rows $s=(1-v)/t$ where $2\le t\le(1-v)/v$ and $z=-s/4$. Try $b=4,5$. Each generated $x=(1+z)/b$ must pass the original canonical rule for its interval. Include the fixed preimage of $1/5$. These finite lists exhaust the preimages because every canonical output satisfies $v\le h$ or $v\le s$, respectively.

At budget 2 this produces 7 terminal candidates, 10 retained inputs at carry 3, 65 at the first carry 1, and 927 frequency candidates. At budget 3 the corresponding counts are 41 retained inputs at the last carry 1, 19 at carry 3, 77 at the first carry 1, and 959 frequency candidates. The final exact checks give the profile $12,59,31,16$ by minimum budget. The eight additions at budget 2 are

- $97445/165888$, $66001/110592$, $33001/55296$, $132005/221184$, $44003/73728$, $88009/147456$, $44005/73728$, $18343/30720$.

The eleven further additions at budget 3 are

- $389785/663552$, $2338775/3981312$, $129935/221184$, $458905/774144$, $2753495/4644864$, $382873/645120$, $2297303/3870720$, $528025/884736$, $3168215/5308416$, $176015/294912$, $58675/98304$.

The script prints the complete lists with `--budget-two` and `--budget-three` and cross-checks the smaller strata. These classifications prove $|E|\ge118$. The denominator valuations of these 118 exclusions cover every integer from 2 to 16, compared with the range 2 to 13 in the 99 prior exclusions. The largest reduced denominator is $5308416=2^{16}\cdot81$. Exclusions at larger minimum budgets in the positive-state search within the sound horizon remain open.

## 5. Census of the previous exclusions

Replaying the 95 Phase 48 exclusions and four Phase 49 additions gives budget counts $12,59,23,5$ at depths 0 through 3. Among the 28 roots needing budget 2 or 3, the ordered-prefix trees end at 752 occurrences of divisor-of-24 leaves and 27 range-failure leaves. The deeper budgets occur because at least one non-pruned positive prefix survives each smaller budget. The `--trees` option prints every ordered prefix, residual, carry or leaf label, and prime factorization. Across the 99 frequencies the prime support is $\{2,3,5,7,11\}$, and the denominator valuations range from 2 to 13. The odd parts are $1,3,7,9,15,21,27,35,49,63,77,81,105,147,189,231,315$. This census alone gives no bound on the prime support of $E$.

All four additions lie above $W_7$, outside both forced windows. Each exceeds $7/12$, so the only first two multipliers are $(2,2)$. The following are the possible third multipliers and first residuals in the positive strip.

| Frequency | Third multiplier and first residual |
|---|---|
| $10999/18432$ | $7\mapsto961/2304$ (range failure), $8\mapsto55/288$ |
| $22001/36864$ | $7\mapsto1943/4608$ (range failure), $8\mapsto113/576$ |
| $22003/36864$ | $7\mapsto1957/4608$ (range failure), $8\mapsto115/576$ |
| $17863/29568$ | $9\mapsto613/1232$, $10\mapsto611/1848$ (both range failures), $11\mapsto55/336$ |

For each remaining residual all carry-1 successors are in $G$. The replay also reconstructs the signed counterexample $u_{425}=711/1280$, $u_{426}=-9/80$, $u_{427}=1/5$, with frequency denominator $25\cdot2^{1707}$. The negative edge is generated by the signed bounds but absent from the positive search. [Phase 48 exclusion roster](../phase48/w2-b-lambert-deep-sonnet.md#64-the-roster-of-certified-excluded-rationals-95-delta-in-parentheses) · [Phase 49 additions](w1-c-bounded-depth-referee-sonnet.md#34-the-exact-set)

## 6. Replay receipts

From the repository root, run `python scripts/phase49_c_lambert_global_sol.py` and repeat with `python -O`. Each mode below exited with code 0, produced empty stderr, and gave byte-identical stdout in both interpreters. The verifier uses integer and `Fraction` arithmetic. A syntax-tree check found zero floating-point literals and zero `assert` statements.

The constructive replay checks the rational block identities and causal carries. Its short inclusion checks supply a verified prefix and a residual to which the paper tail theorem applies. The independent review also recomputed the partial frequency sum from the word recursion and checked the exact telescoping remainder on 20,504 odd-denominator inputs. That end-to-end check belongs to the review harness. [Independent frequency replay](r-c-global-review-sonnet.md#23-exact-replay-of-the-infinite-construction-independent-code)

The comparison with prior work reads the 95 Phase 48 fractions and their budgets from the formatted §6.4 roster and checks the expected count before adding the four Phase 49 fractions. Reformatting that roster may require adapting the parser. The hard-coded new sets serve as regression expectations checked against the independently recomputed budget lists. [Prior roster](../phase48/w2-b-lambert-deep-sonnet.md#64-the-roster-of-certified-excluded-rationals-95-delta-in-parentheses)

- Default, 913 bytes, SHA-256 `5b32340e600a06af8ac0a5b1de2ccac3fb24ff62ab2a0eb3448cfe97b7acd01e`. Replayed 1248 odd blocks, 6979 even blocks, 792 unit blocks, 9108 causal frequency prefixes, the 99 prior exclusion trees and the signed control.
- `--trees`, 70953 bytes, SHA-256 `d56b0671b6126d646ab9cc77fdeb435f8bd8e746c06fde3aad8685aed3ea3ae3`.
- `--budget-two`, 1373 bytes, SHA-256 `bf1d434c64b29aae59394af8fbd5627abf354a6d51cc56fe17136f0b39cebf8b`.
- `--budget-three`, 1784 bytes, SHA-256 `894f271ac17c087dad3d9bf21bf6e950558850416a10757f8f8c1957fc7c9d59`.
