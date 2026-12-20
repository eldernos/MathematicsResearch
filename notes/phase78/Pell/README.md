# Joint Pell controls and the missing update

**Paper proof.** On the actual scales there is **one sequence** on the exact denominator grids with a uniform residue marginal within each parity, every nonexceptional projection law, the two-coefficient multiplicative inequality and the three-coordinate short-prefix property, yet no sufficiently late row hits the middle third at offset 0 (fractional place $j+1$). It preserves the fixed congruences of [Controls §1](../../phase71/Pell/Controls.md) and can agree with any prescribed finite initial segment of the true rows. It violates the consecutive update even with error tending to zero. The construction uses small integer multiples of the initialized residue and a sieve (§§3–4).

The improvement over [BA-308](../../../docs/barriers.md#ba-308) is simultaneous control of projections and separation on the same grid sequence with the prescribed marginals. There are two different restrictions on extending this conclusion. The fixed representative convention in Controls §1 obstructs avoidance one place earlier (§5). With a different lift one can avoid at both covering cuts in every late row, still with the same separation and marginal laws. But with **one common tape** even without grids, short prefixes and avoidance at both cuts preclude a uniform parity marginal (§6). Neither statement assumes that the actual marginal is uniform.

**Open.** No unconditional arbitrarily late success on a genuine coordinate was earned here. The [two-phase decision](../../../docs/research-roadmap.md) remains due after Phase 79. Cross-model review is not independent human peer review.

## 1. Reader and tests

Let $x=\sqrt2$, $p+qx=(1+x)^\ell$, $P=pq$, $A=p^2+2q^2$, $\epsilon=(-1)^\ell$, $j=\lfloor\log_3 P\rfloor$, $t=3^j$ and $\tau=t/P$. Take integer rows $\ell\ge2$ and earlier offsets $0\le d\le j$. Set $s=t/3^d$, $a_d=\{sp/q\}$, $a=a_0$, $z_d=\{2a_d-\epsilon s/P\}$ and $z=z_0$. Braces mean fractional part, residues are least nonnegative, trits are ordinary (terminate with zeros when possible), and $\|v\|$ is distance to the nearest integer. A hit means $z_d\in[1/3,2/3)$, by default at $d=0$.

**Inherited, Kernel-verified.** [GF-571](../../../NormalityChecker/Phase71Pell.lean#L610) and [GF-576](../../../NormalityChecker/Phase72Parity.lean#L188) give the exact reader. Indeed $p^2-2q^2=\epsilon$, $A^2-8P^2=1$, and with $u=sp\bmod q$,

$$
 r=sA\bmod P=(2pu-\epsilon s)\bmod P,\qquad z_d=r/P,\qquad
 r\equiv\epsilon s\bmod q,\quad r\equiv-\epsilon s\bmod p.
$$

Both coprime factors $p,q$ exceed one, so $P\nmid 3s$, and $A$ is a unit modulo $P$. Thus neither endpoint is possible. The rational $sA/P$ exceeds $2sx$ by $E_s=s/[P(A+2xP)]<1/(3P)$. At multipliers 1 and 3 this cannot change the floor since the rational is nonintegral on the $1/P$ grid. Hence the hit is precisely $P<3r<2P$, a 1 at fractional place $j-d+1$ of **$2\sqrt2$**. At row 1 the rational trit is 0 and the true one 2. The recurrence $(p,q)\mapsto(p+2q,p+q)$ gives $P_{\ell+1}=3P+A\in(3P,6P]$, so the gaps in $j$ are 1 or 2. Offsets 0 and 1 cover all late absolute cuts. Infinitely many row hits suffice for both outer trits of $x$ by [GF-569 and the parity argument](../../phase72/Quadratic.md#1-which-parity-matters). A 1 in $x$ is a separate question.

For a surrogate use $b_d$ in place of $a_d$, $b=b_0$, $w_d=\{2b_d-\epsilon s/P\}$ and $w=w_0$. We distinguish these tests.

* **Marginals and projections.** Use arbitrary consecutive row blocks with lengths tending to infinity. The residue marginal tested is Lebesgue within either parity, without restricting scale. For [GF-573](../../phase71/Projection.md) fix any real $c\ne1/2$ first. Every weak limit of $\{b-c\epsilon\tau\}$ must annihilate every Borel set of Hausdorff dimension below one. One may select either parity and any fixed interval of positive length in $[1/3,1]$, normalizing by retained count. No moving window or slope is intended.
* **Separation.** In [GF-574](../../phase71/Pell/Separation.md), fix a finite prime set $S$ containing 3 and write $B_*$ for $|B|$ stripped of $S$-factors, $0_*=1$. For each $C,\delta>0$ eventually for all integer $|B|,|D|\le P^C$ the test is

$$
 Bb+D\tau\in\mathbb Z\quad\text{or}\quad B_*D_*\,\|Bb+D\tau\|>P^{-\delta}.
 \tag{1}
$$

* **Prefixes.** For every fixed $C>0$ the maximum common prefix or digitwise complementary prefix among distinct pairs (label, offset) in $(b,\tau,w)$ at integer offsets $0\le m\le Cj$ must be $o(j)$. Overlaps count. This requires care with both exact zeros and the cost of a difference of two powers.
* **Update.** Write $K=t_{\ell+1}/t_\ell$. Require $b_{\ell+1}\equiv K b_\ell-\epsilon t_{\ell+1}/(q_\ell q_{\ell+1})\pmod1$ from the neighboring determinant. The initial value is $a_0$ at row 2, namely $1/2$. Subtracting $t(p/q-x)$ conjugates this update to multiplication by $K$.

| Observation | True rows | Controls §1, analytic / rounded | Controls §2, changed tape | Joint sequence J (§3) |
|---|---|---|---|---|
| True scales and parity | Yes, §2 | Same | Same | Same |
| Uniform residue within parity | Conjectural | Yes, §2 | No, §6 | Yes, §2 |
| GF-573 | Inherited | Yes, even at 1/2, §2 | Yes, §6 | Yes, even at 1/2 |
| Fixed unreduced numerator congruences | Identities | No numerator / yes for rounding | No (irrational $y$; random tapes a.s.) | Yes, §3 |
| Exact reduced denominators | §1 | Irrational / yes after rounding | No (irrational $y$; random tapes a.s.) | Yes at every offset, §3 |
| Both CRT signs for corrected numerator | Yes | No integer / sign modulo $q$ not imposed | No integer almost surely | Modulo $p$ only (every offset), §4 |
| Within-row tripling | Yes | Lifts unspecified / extendible, §5 | Yes | Yes, all offsets |
| Consecutive update | Yes | Fails, §4 | Yes | Fails, §4 |
| Exact initial circle value | Yes | No for analytic / can splice | Almost surely no | Yes by finite splice |
| (1) | Inherited | Unproved for either | Unproved | Yes, §4 |
| Short prefixes | Inherited | Unproved for either | Almost surely yes | Yes, §4 |
| Eventual misses at 0 | Open | Yes | Yes for the avoiding tapes | Yes |
| Eventual misses at both 0 and 1 | Open | Unspecified / incompatible with §5 lift and marginal | Yes for the avoiding tapes | No, §5 gives a separate variant |

The assertion about irrationality in the analytic column follows since rational $\log_3(3t/P)$ would make $3t/P$ an integral power of three by unique factorization. For the old rounding the prescribed gcd ensures $g=\gcd(t,q)$ divides its numerator $u$, so solve $tV\equiv u\bmod q$ and take $\{sV/q\}$ for earlier shifts. Its congruence $u\equiv tp\bmod g\lfloor\sqrt\ell\rfloor!$ compares a chosen representative to an unreduced integer. True rows have the unreduced numerator $tp$ itself, with no such assertion about its remainder. For the random column take independent fair 0 and 2 trits after a fixed prefix as in Controls §2. Each specified rational grid value or initial value fixes a countable set of tapes, of probability zero. Statements about the random version do not assign every deterministic avoiding tape its short-prefix property.

## 2. The analytic law survives all fixed projections

**Paper proof.** The scale computation in [GF-573 §1](../../phase71/Projection.md#1-selection-by-a-rotation) gives $U=\log_3(3\tau)$ uniform in $[0,1]$ on growing blocks within each class modulo four. Indeed with $\lambda=(1+x)^2$,

$$
 \log_3 P=\ell\log_3\lambda-\log_3(4x)+\log_3(1-\lambda^{-2\ell}).
$$

The slope is irrational by field norms. Each fixed nonconstant Fourier average on a progression tends uniformly in its start to zero by geometric summation. The vanishing perturbation affects interval tests only near endpoints, whose limiting proportions shrink to zero with the neighborhood. Thus each parity has weight $1/2$ and conditional scale law $d\tau/(\tau\log 3)$.

Use the target of Controls §1,

$$
 f=\frac{\{\epsilon(U+1/6)\}+\beta}{2},\qquad
 \beta=\lfloor\ell/2\rfloor\bmod2.
$$

Each branch fills a half interval uniformly before conditioning on scale. Within parity the two halves have equal weight. The corrected double is congruent to $\epsilon(U-\tau+1/6)$. Concavity gives $U-\tau\ge-1/3$ by the endpoint chord and $\log\tau\le\tau-1$ gives $U-\tau\le1-1/\log3<1/6$ ($1<\log3<6/5$ by the exponential series). Thus its distance from the middle third has a uniform positive lower bound.

On each branch split at the fractional-part jump, the derivative of $f-c\epsilon\tau$ in $U$ is

$$
 \epsilon(1/2-c(\log3)3^{U-1}).
$$

It has at most one zero for any fixed $c$, including $1/2$. Delete this point and the branch endpoints, all null even after the allowed conditioning. Exhaust the remaining open pieces by compact intervals with derivative bounded away from zero. Inverse maps there are Lipschitz, and reduction modulo one takes countably many translates of any null test set in the inverse image. The limiting pushforward is therefore absolutely continuous. The piecewise continuous pushforward indeed gives the block limit by the preceding rotation argument, since the discontinuities have zero measure. In particular all sets of dimension below one are null. This does not assert uniformity after projection or scale selection. Every $b=f+o(1)$ has the same limits and eventual misses by uniform continuity of circle test functions and the fixed margin. This covers the rounding in Controls §1 and the next construction.

## 3. A sieve for a prescribed lift

**Paper proof.** The following freedom is useful precisely because the multiplier costs only $P^{o(1)}$ in separation estimates. For any positive integers $M=P^{o(1)}$, any residues $R\bmod M$ and any ordinary subintervals $I\subset[0,1)$ of length $P^{-o(1)}$ (all may vary with the row), there exist on every sufficiently late row integers

$$
 k=1+Mn>1,\qquad k=P^{o(1)},\qquad
 \gcd(k(2k-1),q)=1,\qquad
 F=\lfloor ktp/q\rfloor\equiv R\bmod M,\quad \{ktp/q\}\in I.
 \tag{2}
$$

To prove this fix $0<\eta<1/4$ and take $1\le n\le H=\lfloor P^\eta\rfloor$. The last two conditions say that $\{tp/(qM)+na\}$ belongs to $(R+I)/M$ with $0\le R<M$. Use a periodic triangular tent supported inside that interval, of height 1 and half-width $v=|I|/(4M)$. Its mean is $v$ and its Fourier coefficients at $h\ne0$ have absolute value at most $\min(v,1/(v h^2))$ by convolving two intervals of length $v$ and dividing by $v$. The absolutely convergent series equals the tent by Fourier uniqueness (or by the approximate identity of the Fejér means).

Sieve the primes dividing $q$ but not $M$; any prime $\pi\mid\gcd(q,M)$ is already excluded automatically since $k=1+Mn\equiv1\pmod\pi$ implies $k(2k-1)\equiv1\pmod\pi$ (covering $\pi=2,3$ once they divide $M$). Each sieved prime excludes at most two classes of $n$ and at 2 at most one. If there are $r$ primes, $r!\le q$ gives $r=o(\log P)$. Inclusion-exclusion with CRT gives at most $3^r=P^{o(1)}$ signed progression sums. Replacing each progression count of modulus $d$ by $H/d$ in the constant term yields

$$
 vH\prod_{\pi}(1-\nu_\pi/\pi)\ \ge\ vH\,3^{-r},
$$

where $\nu_\pi$ counts the excluded classes. The total rounding cost is at most $v3^r$.

For $d>P^{\eta/4}$ the whole deviation from the constant term on one progression is bounded by $2(H/d+1)$. Otherwise truncate at $L=\lfloor P^{\eta/4}\rfloor$ with tail cost $O(H/(vL))$. For $1\le h\le L$ the step $hd\,a$ is nonintegral since the reduced denominator $q'=q/\gcd(q,t)=P^{1/2+o(1)}$ by [GF-574 §1](../../phase71/Pell/Separation.md#1-unit-coordinates). Its distance to the integers exceeds $P^{-\eta/8}/(hd)$ by (1) on the true row. The geometric sum has magnitude at most $P^{5\eta/8}$, uniformly in the progression start. Even bounding each coefficient by 1, both signs cost at most $2P^{7\eta/8}$. Summing errors over the sieve gives $o(vH3^{-r})$. The positive weighted count proves existence. Taking the **least** admissible $n\ge1$ gives the same choice for every fixed $\eta$ bound eventually, hence (2). No effective onset is needed.

**Sequence J.** Use $g=\gcd(q,t)$, $M=g\lfloor\sqrt\ell\rfloor!$, $R=0$, and $I=[0,1)\cap(f-1/\ell,f+1/\ell)$. By the unit lemma of [GF-574 §1](../../phase71/Pell/Separation.md#1-unit-coordinates), $g=P^{o(1)}$, so $M=P^{o(1)}$. Take (2), using $k=1$ on any desired finite initial segment and any exceptional early rows. Set for every $d$

$$
 b_d=\{ksp/q\},\qquad u_d=ksp\bmod q,\qquad
 r_d=(2pu_d-\epsilon s)\bmod P=s(2kp^2-\epsilon)\bmod P.
$$

Then $w_d=r_d/P$, $\{3b_{d+1}\}=b_d$ and $\{3w_{d+1}\}=w_d$ for $d<j$. The three reduced denominators of $b_d,s/P,w_d$ are $q/\gcd(q,s),P/\gcd(P,s),P/\gcd(P,s)$ respectively. Indeed $2kp^2-\epsilon$ is $-\epsilon$ modulo $p$ and $\epsilon(2k-1)$ modulo $q$, both units. Before reduction $ksp$ and $s(2kp^2-\epsilon)$ agree with $sp,sA$ modulo $M$ at every offset. At $d=0$ even $u_0=ktp-qF$ and $2pu_0-\epsilon t$ agree with $tp,tA$ modulo $M$. This is exactly the representative convention of Controls §1. Every fixed modulus eventually divides $M$.

There is a distinct reading of “fixed congruences”. If agreement of $u_0$ with the **actual reduced** $tp\bmod q$ is wanted, take $R=\lfloor tp/q\rfloor\bmod M$ instead. Then the same proof gives that agreement modulo $M$, including true floor lifts at each fixed depth eventually. Neither convention promises agreement of $r_0$ with $tA\bmod P$ modulo arbitrary fixed integers after reduction. The proof needs $o(1)$ proximity to $f$, and makes no claim to the finer rounding error in Controls §1.

## 4. Separation, exact zeros and the update

**Paper proof.** For J the form $Bb+D\tau$ is congruent to $kB a+D\tau$. Apply true (1) with $C+1,\delta/2$ and use $(kB)_*\le kB_*$, also when $B=0$. This proves (1). The exact-zero lattice becomes

$$
 p'\mid D,\quad q'\mid \epsilon kB+D,\qquad
 p'=p/\gcd(p,t),\quad q'=q/\gcd(q,t).
$$

It follows by splitting $P\mid t(kBp^2+D)$ at its coprime factors. Thus the numerical lower bound survives with a **changed** exact lattice. Prescribing the original lattice itself forces $b=a$ on the $q$-grid. Indeed the original relation $(B,D)=(1,-p^2)$ already gives $b\equiv p^2\tau$.

For two prefixes, a match or complement of length $h$ implies $\|3^m v\mp3^n v'\|\le3^{-h}$, where $v,v'$ are the specified labels. This follows from ternary cylinder length, also for complements by reflection. On $(a,\tau)$ split each term into pure axes with coefficients from

$$
 (k3^m,0),\qquad (0,3^m),\qquad (2k3^m,-\epsilon3^m)
$$

and likewise at $n$. Use the [sum version of GF-574 §§2–3](../../phase71/Pell/Separation.md#2-exceptional-relations-and-the-actual-denominator) on at most four fixed axis vectors, allowing repeated copies. The product of stripped parts is at most $4k^2=P^{o(1)}$, and coefficients are bounded by $P^{C+1}$ eventually. This proves a lower bound $>P^{-\delta}$ for every fixed $\delta>0$ eventually unless the form is integral. The same reasoning proves the sum inequality for fixed lists of **pure axes**. It does not establish the single-cost rule for arbitrary repeated mixed vectors on J, since splitting a mixed vector can charge a moving stripped factor twice.

Here are all integral exceptions. Both $p',q'$ are eventually coprime to 3 and $P^{1/2+o(1)}$ by the unit lemma. For $b$ against either other label $D$ is a signed power of 3, impossible modulo $p'$. For $\tau$ against $w$, if $m=n$ then either $D$ is twice a signed power of 3 or $D=0$ and $q'\mid 2k3^n$, impossible. If $m\ne n$, $p'\mid 3^{2|m-n|}-1$ would be necessary. Within one label at distinct offsets, the reduced denominator forces $q'\mid 3^{2|m-n|}-1$.

For clarity, the order argument of [GF-574 §4](../../phase71/Pell/Separation.md#4-no-linear-length-collisions-including-overlaps) works for **either** divisor. Put $Z=(p+qx)^2$. It reduces to $\epsilon$ modulo $q$ and $-\epsilon$ modulo $p$. For $1\le r\le 2Cj$, $Z^2$ and $3^r$ are units outside infinity and primes over 3 in $\mathbb Q(x)$, of logarithmic heights $O_C(\ell)$. Every pair $(Z^2,3^r)$ is multiplicatively independent by norms ($Z^{2u}=3^{rv}$ forces $v=0$ via norm $1$ against $9^{rv}$, hence $u=0$), so none lies in any one-dimensional multiplicative subgroup $u^p=v^q$. In Corvaja–Zannier's inequality (2.8), the sum ranges over all places of $\mathbb Q(x)$ with every summand nonpositive. If either reduced divisor divides $3^r-1$, the common ideal divisibility with $Z^2-1$ contributes at least the log of that divisor to the negative-log sum in absolute value (normalized places over a rational prime have local weights summing to one). This is $\gg\ell$, leaving only finitely many pairs uniformly in $r\le 2Cj$ by Corvaja–Zannier Proposition 2 (since the exceptional set consists of finitely many subgroups $u^p=v^q$, none of which contains any pair). Thus $h\log 3<\delta\log P$ eventually for every $\delta>0$, uniformly over all the pairs, without excluding overlaps.

**Rigidity.** Both CRT signs determine $r$ in $[0,P)$ uniquely. For J the sign modulo $q$ would require $q'\mid 2(k-1)$, impossible eventually by (2). For a general $u$ the signs only determine $2u\bmod q$. When $q$ is even the half-turn $u\mapsto u+q/2\bmod q$ preserves $r$, a hostile test of any stronger uniqueness assertion. The event itself has no such ambiguity.

As [Controls §3](../../phase71/Pell/Controls.md#3-why-the-exact-grid-matters) shows, exact grids on two consecutive rows and update error strictly below $1/(q_\ell q_{\ell+1})$ force equality with the true second residue. The error lies on the product grid, then the difference at the second row has denominator dividing both coprime neighbors. Even **vanishing** update error fails for every $b=f+o(1)$. It would imply $w_{\ell+1}\equiv K w_\ell+o(1)$ by the true identity $z=2tx+E_t\bmod1$ and subtraction. Along rows with $U\to0$, $w_\ell$ tends modulo one to $-\epsilon/6$ up to vanishing error. Both $K=3$ and $9$ send it to $1/2$, contradicting the uniform margin on the next row.

## 5. The earlier lift matters

**Paper proof.** Write $H=\lfloor2b-\epsilon\tau\rfloor$. With $F$ as in (2),

$$
 b_d=\frac{b+(F\bmod 3^d)}{3^d},\qquad
 w_d=\frac{w+((H+2F)\bmod3^d)}{3^d}.
$$

The first formula is exact division before reduction. The second follows by doubling and correcting. In particular a hit at $d=1$ is equivalent to $H+2F\equiv1\bmod3$.

There is an obstruction independent of the sieve. On odd rows $3\nmid q$ by $p^2-2q^2=-1$ modulo 3. If $u_0\equiv tp\bmod3$ and the earlier lift is on the $q$-grid, $3u_1=u_0+Lq$ with $0\le L\le2$ forces $L=0$. For every $1/3<b<1/2$ on such rows, $1<2b+\tau<2$, hence $w_1$ is middle. Uniformity within odd rows forces at least relative lower density $1/6$ of these earlier hits. This includes J (eventually, once $3\mid M$) and any such lifted rounding in Controls §1. The congruence with **unreduced** $tp$ is artificial here. The true remainder need not satisfy it.

**Variant with both offsets.** Set $D_0=\lfloor\sqrt\ell\rfloor$, enlarge $M$ by a factor $3^{D_0}$, and split $I$ at changes of $\lfloor2b-\epsilon\tau\rfloor$, retaining the interior of a longest piece. Its length is still $P^{-o(1)}$. With $H$ now constant on that piece, take any $R$ satisfying $2R\equiv-H\bmod3^{D_0}$ and $R\equiv0$ modulo the prime-to-3 part of $M$. Formula (2) applies. Then $w_d=w/3^d$ for $1\le d\le D_0$ on all sufficiently late rows. This avoids at offsets 0 and 1 and indeed every fixed earlier offset eventually. Both formulas use the actual lifts for this multiplier. All results of §§2–4 on margins at 0, denominators, projections, separation and prefixes remain valid. The unreduced products still agree at every fixed modulus, but $u_0\equiv tp$ is retained only away from 3 in general. The row tests cover all late cuts **as indices**. Different rows need not give compatible digits at the same absolute cut.

## 6. One common tape cannot do this

**Paper proof.** Suppose one real $y$ supplies both offsets on every sufficiently late row by

$$
 b_d=\{s(y/2+p/q-x)\},\qquad w_d=\{sy+E_s\}\qquad(d=0,1).
$$

This is exactly the changed-initial-point form, also forced by an exact update on a tail with coherent earlier lifts from the conjugate orbit. For example at a starting row choose $y/2$ solving $t(y/2+p/q-x)\equiv b$ and iterate. A bare update at 0 does not specify an independently supplied earlier lift. For these tapes [GF-573 §§1–3](../../phase71/Projection.md) applies verbatim with the digit sequence of $y/2$. Indeed $b-c\epsilon\tau\equiv t(y/2)+(1/2-c)\epsilon\tau+E_t/2$, the rotation and selections are unchanged and the stationary-process estimate there takes an arbitrary digit tape. Thus the changed point supplies the projections.

Suppose now that the prefix test holds and both offsets miss eventually. The ordinary tape of $y$ must eventually omit 1. Otherwise at arbitrarily late covered cuts $s=3^i$ a true middle tail, changed to a miss by positive $E_s$, must be within $E_s$ below $2/3$. Tripling once for $d=1$ puts $w$ within $3E_s$ of zero, and for $d=0$ it is already within $E_s$ of $2/3$. In either case $\|3w\|\le9E_s<3/P$. Thus the ordinary expansion after offset 1 starts with at least $j-2$ equal trits (zeros or twos), giving a linear match at offsets 1 and 2. This contradicts the prefix test even for this single label. This step prevents small correction errors near a boundary from being mistaken for equality of digits.

Now $\lfloor 3^i y\rfloor$ has constant parity $e$ eventually since it updates by tripling and adding 0 or 2. Using the exact identity $2tp/q-\epsilon\tau=tA/P=2tx+E_t$, we have $2b\equiv ty+\epsilon\tau+E_t\pmod2$, so on even rows

$$
 2b\equiv e+\{ty\}+\tau+E_t\pmod2 .
$$

The last three terms belong to $(1/3,2+o(1))$. For $e=0$ this excludes eventually any fixed compact subinterval of $(0,1/6)$ in the $b$ coordinate. For $e=1$ it similarly excludes compact subintervals of $(1/2,2/3)$. Either contradicts uniformity within even rows. This sharpens the forced-arc argument of [GF-571 §3](../../phase71/Pell/README.md#3-two-scalar-tests-with-no-accumulated-leakage) to an incompatibility without the prescribed grid. It does **not** replace the two-offset hypothesis by avoidance at 0 alone.

For the actual avoiding tapes of [Controls §2](../../phase71/Pell/Controls.md#2-every-consecutive-update-and-every-fixed-earlier-shift) the constant parity is immediate, so uniformity fails even without the prefix hypothesis. In the random case the same source proves eventual avoidance and short prefixes almost surely. Briefly, initial 0 followed by $\lfloor i/2\rfloor$ twos has summable probability, ruling out inward errors at $1/3$. Starting with 2 remains safe even on wrapping. Conditional on the digits through $j$, a comparison involving $b$ or $w$ at distinct pairs has a nonzero integer coefficient on $b$ since $3^m\ne2\cdot3^n$. Its random part is half that coefficient times a fair Cantor tail. Conditioning on enough more digits rescales its magnitude into $[1/3,1]$. A circle interval of length $\rho$ then costs $O(\rho^{\log_3 2})$ by covering with a bounded number of comparable ternary cells. Summing over $O_C(j^2)$ pairs with $\rho=2\cdot3^{-\delta j}$ and then intersecting over positive rational $\delta$ and integer $C$ gives the assertion. Scale-only comparisons are inherited. Arbitrary finite prefix agreement does not restore the initial circle value.

Consequently the conjectural uniform parity law on **true** rows would force arbitrarily late hits in the union of the two offsets. This is a conditional consequence, already accessible from the two forced arcs. J shows why dropping the update while retaining extensive single-row information is insufficient.

## 7. A genuine sign at the earlier cut

**Paper proof.** Take the plus sign of [GF-576 §2](../../phase72/Quadratic.md#2-two-harmonics-on-a-shifted-cut), $i=j-3$ for $\ell\ge3$, $Y=\sin(2\pi a_3)$ and

$$
 T=7Y+4\cos(4\pi a_3),\qquad T-3=(1-Y)(8Y+1).
$$

Here $a_3$ is reduced **after** changing the power. At $i=0$ the test is defined. Equality is allowed and gives no strict success. Arbitrarily late $T<3$ force recurring 2 in $x$. If 2 eventually disappears, then $\{3^i x\}<1/2$ eventually by the all-ones bound and irrationality. Thus $\lfloor 2\cdot3^ix\rfloor$ is even, and the reader gives $2a_3\equiv z_3+\epsilon\tau/27\bmod2$. Hence $Y\ge-\sin(\pi/27)>-1/8$.

Two consequences on this same genuine sign distinguish exclusion of an equality from control of the sign.

1. By GF-574 applied to $B=4,D=0$, $4a$ is nonintegral eventually and $\|4a_3\|\ge\|4a\|/27>P^{-\delta}/108$ for every fixed $\delta>0$ eventually. Also $1-Y\ge8\|a_3-1/4\|^2\ge\|4a_3\|^2/2$ by the sine chord bound. Thus under eventual omission $T-3>P^{-\eta}$ for every fixed $\eta>0$ eventually, by taking $\delta<\eta/2$. The second factor is bounded below by $1-8\sin(\pi/27)>0$ under this hypothesis.
2. In fact if $T<3$ occurs only finitely often, **all sufficiently long row intervals have mean $T$ bounded away from 3 on the high side**, with a common positive but ineffective gap. Otherwise select growing intervals with limiting mean at most 3 and a weak limit of $a_3$. It is supported where $T\ge3$, hence concentrated on the finite zero set of $T-3$. Multiplication by 27 would give a finitely supported limit of $a$, contrary to GF-573 at $c=0$. Thus a sequence of growing intervals with limiting mean at most 3 suffices, including approach from above. GF-576 permits strict tests even on singletons. The non-strict limiting criterion here requires lengths tending to infinity.

**Using GF-519 at these cuts.** Write $L_h=\lfloor3^h x\rfloor$ and $N_h=2\cdot9^h-L_h^2$. Take the last two nonzero digit positions $m<n\le i$ (for large $i$), and $v=L_n\bmod3$. By [GF-519, return proof §§1–3](../../phase59/w2-ex-ternary-a1c2-astra.md) for $d=2$ and $v=1,2$, both $i-n$ and $n-m$ are $o(i)$ (apply the gap bound also to the next nonzero position). We get on the actual signed cut

$$
 L_i=3^{i-n}L_n,\quad N_i=9^{i-n}N_n,\qquad
 \gcd(N_m,N_i)=\gcd(N_m,N_n)=3^{o(i)}.
$$

Indeed $3\nmid N_m$, and $9^{n-m}N_m-N_n=v(2L_n-v)$. The fixed nonzero return value is essential. Under omission of 2 one must take $v=1$ eventually, **not** assume cofinal returns to 2. The cited proof covers 1 as well. The same gcd conclusion holds for both values. Applying the return bound across an all-zero block instead would be false since then the earlier norm divides the later. Neither this bound nor the separation of $4a_3$ supplies a contradiction to the even floor or a small enough mean. No rational abc assumption enters.

**Open next test.** On growing intervals with the true $3^{j-3}p\bmod q$ and both neighboring denominators, seek a subsequence with mean $T$ tending to at most 3. The new ingredient would have to control a signed average across rows. [GF-583 §2](../../phase74/Results.md#2-two-cuts-of-a-selected-pell-row) instead needs a parity mismatch at two selected cuts and the canonical CRT lift. The two tests do not share a proved sign estimate. No new estimate here survives at the original half-logarithm cuts or supplies the [GF-587](../../../docs/results.md#gf-587) packet hypothesis.

## 8. Dependencies and finite replay

**External input.** The number-theoretic estimates used through GF-574 and GF-519 rely on H. P. Schlickewei's subspace theorem in [Yuri Bilu, The Many Faces of the Subspace Theorem, v1, Theorem 2.3, p. 4](https://arxiv.org/pdf/0907.2098v1#page=4). The cited proofs use integer vectors and independent algebraic forms at infinity and finitely many primes, with fixed dimension before taking the infinite subsequence. In §3 the moving modulus enters only as an integer coefficient in the already uniform GF-574 estimate. The order step uses [Pietro Corvaja and Umberto Zannier, A lower bound for the height of a rational function at S-unit points, v2, Proposition 2, (2.8), p. 7](https://arxiv.org/pdf/math/0311030v2#page=7), with the units, places and independence checked in §4. The projection theorem in §6 is used in its [arbitrary stationary tape form](../../phase71/Projection.md#2-the-information-estimate), including its probability inputs. The new projection argument for J only needs the elementary rotation computation.

**Finite certificate.** [check.py](check.py) takes [rows.txt](rows.txt) as its default bounds. From this folder run both commands and compare stdout with [expected.txt](expected.txt).

~~~sh
python -I -B check.py
python -I -B -O check.py
~~~

The Hail equivalents from PowerShell in this folder use the same bounds and stream the source without a shared checkout.

~~~powershell
Get-Content -Raw check.py | ssh hail 'python3 -I -B - 24 96'
Get-Content -Raw check.py | ssh hail 'python3 -I -B -O - 24 96'
~~~

All four exit 0 with the following output.

~~~text
true rows 2..96: cuts=7366 row_hits=38 half_turns=48
mode=0 rows=24..96 max_n=3088 hits_d0=0 hits_d1=26 max_prefix=15
mode=1 rows=24..96 max_n=4611 hits_d0=0 hits_d1=0 max_prefix=15
~~~

The checker compares every earlier reader with integer square roots, includes row 1 separately and tests the half-turn ambiguity. For a small finite analogue use $M=6$, the midpoint of one of 48 exact logarithmic bins (by powering), tolerance $1/48$ in the resulting target, and the first $1\le n\le100000$ meeting the displayed grid, coprimality, miss and failed-CRT checks in the script. Mode 0 prescribes $F\equiv0\bmod6$ and mode 1 prescribes $F\equiv4H\bmod6$, so $H+2F\equiv0\bmod3$ in mode 1. The former is a negative control for the earlier test. In the summary lines `hits_d0=0` reflects the explicit miss filter in `surrogate` rather than a separate tally, and `-O` behaves identically because checks use `require(...)` rather than `assert`. Sorting the shifted coordinates and their negatives through $2j$ suffices, since a shared prefix is an interval and a change of pair label inside it occurs between neighbors. These nonterminating rational expansions have no ambiguity under complementation. The measurements do not certify any limiting claim.
