# What adjacent Pell rows force at the earlier cut

**Open.** For every integer $L$ is there an $\ell\ge\max(3,L)$ with $T_\ell<3$? Is there a sequence of consecutive integer intervals $I_r\subset[3,\infty)$ with $|I_r|\to\infty$ and limiting mean at most 3? Neither estimate is established. The second would imply the first. The digit in question is **2 in ternary $\sqrt2$** (BC-01).

**Paper proof.** There are two different gaps. If neither of two successive rows passes the strict test, their sum exceeds $6+1/400$. If the digit 2 eventually disappears, every sufficiently late block of $N$ rows satisfies

$$
\sum_{\ell\in I}(T_\ell-3)\ \ge\ \frac{33N-31}{64}.
$$

The [finite form](#finite-form-with-nine-trits-of-lookahead) also counts occurrences in an explicit window. The larger threshold suffices for the **digit** without inferring a strict row. A third result identifies the order of the error at which consecutive updates on the exact denominator grids force the true tail. All three proofs below are elementary. No limiting residue marginal is assumed.

**Decision.** Pause the recurrence route at Phase 79 close under the [dispatch rule](../../../docs/phase79-dispatch.md). No unconditional arbitrarily late success was obtained. The decision concerns package A alone.

## 1. Normalization and inherited implications

Write $x=\sqrt2$, $p+qx=(1+x)^\ell$, $P=pq$, $A=p^2+2q^2$, $\epsilon=(-1)^\ell=p^2-2q^2$, $j=\lfloor\log_3 P\rfloor$, $t=3^j$, $\tau=t/P$. For $\ell\ge3$ put $i=j-3$, $s=t/27=3^i$. Braces take fractional parts, residues are least nonnegative and digits are ordinary fractional trits. Use

$$
 a=a_3=\{sp/q\},\qquad Y=\sin(2\pi a),\qquad
 T=7Y+4\cos(4\pi a).
$$

Then $T-3=(1-Y)(8Y+1)$, so strict success is exactly $Y<-1/8$. At row 3, $i=0$ and $a=2/5$. Row 4 has $a=1/4$ and equality. Row 6 passes although the next trit of $x$ is 1.

**Kernel-verified, inherited.** [GF-576](../../../NormalityChecker/Phase72Parity.lean#L259) and its [signed reader](../../phase72/Quadratic.md#2-two-harmonics-on-a-shifted-cut) give $sA/P=F_i+z$ with $F_i=\lfloor2sx\rfloor$ and $0<z<1$. Since $2p^2=A+\epsilon$,

$$
 2a\equiv F_i+z+\epsilon\tau/27\pmod 2.
$$

Even $F_i$ gives $Y\ge-\sin(\pi/27)>-1/8$. Odd $F_i$ means $\{sx\}>1/2$ by irrationality. An all-0,1 future would be at most $1/2$. Thus a strict success forces a 2 somewhere later, and cofinal successes give recurrence by [two_of_plus](../../../NormalityChecker/Phase72Parity.lean#L451). The separate middle test for $2x$ uses $\{3^{j-d}A/P\}\in[1/3,2/3)$ at $d=0,1$ to cover the cuts. That recurrence would give **both** outer trits of $x$. [GF-583](../../phase74/Results.md#2-two-cuts-of-a-selected-pell-row) also compares different cuts, at a selected row and its double, using a canonical CRT representative. A half turn preserves the doubled circle coordinate but reverses $Y$.

**Paper proof, inherited.** At the pinned base [GF-588 §7](../../phase78/Pell/README.md#7-a-genuine-sign-at-the-earlier-cut) already treats a limit of 3, including approach from above. Suppose there are only finitely many strict successes. Their weight in growing blocks vanishes, regardless of starting indices. Any weak limit of the $a$ laws along blocks with mean tending to at most 3 is supported on $T\ge3$ and has integral at most 3 by continuity. It is therefore supported on the finite equality set $Y\in\{1,-1/8\}$. Multiplication by 27 on the circle would give a finite-support limit of $a_0=\{tp/q\}$, excluded by [GF-573 at slope zero](../../phase71/Projection.md). This uses no assertion of uniformity. The single-row separation bound in GF-588 under omission controls $1-Y$ from below. Its positive bound on $8Y+1$ uses the even floor already. A lower bound on an absolute distance alone leaves both signs possible.

## 2. The lift and the adjacent update

**Paper proof.** Put $u=sp\bmod q$, $u_0=tp\bmod q$ and $D=\lfloor tp/q\rfloor$. Division before reduction gives

$$
 27u=u_0+q(D\bmod 27).
$$

Thus replacing $a$ by $a_0/27$ silently prescribes a lift. At row 3 this would give $4/135$ instead of $2/5$.

Primes denote the next row. We have $p'=p+2q$, $q'=p+q$, $P'=3P+A$ and $p'q-pq'=-\epsilon$. Since $A^2=8P^2+1$, $3P<P'\le6P$, so $j'-j\in\{1,2\}$ and $K=s'/s\in\{3,9\}$. Subtract the full rational arguments with the **same** exponent $s'$ to get

$$
 a'=\{K u/q-\epsilon h\},\qquad h=\frac{s'}{qq'}.
$$

Equivalently $qu'-Kq'u+\epsilon s'\equiv0\bmod qq'$, with initial data $u_3=2$, $q_3=5$ (row indices here). The invariant range $7/5\le p/q\le3/2$ follows from row 3 and $r\mapsto(r+2)/(r+1)$. Hence

$$
 \frac{17}{405}<h\le\frac7{54},\qquad
 K=9\ \Longrightarrow\ h>\frac7{108}.
$$

Indeed $h=(p'/q)\tau'/27$ with $1/3<\tau'\le1$. For $K=9$ also use $h=(p/q')\tau/3$.

## 3. A gap for the strict test

**Paper proof.** For every row $\ell\ge3$,

$$
 \max(|T_\ell-3|,|T_{\ell+1}-3|)>1/400.
$$

If $|T-3|\le1/400$, the phase must lie in one of three closed intervals. In units of $1/10000$ these are

$$
 B=[2440,2560],\qquad C=[5198,5202],\qquad E=[9798,9802].
$$

Indeed $0\le Y\le1/2$ is impossible. For $Y>1/2$ one first gets $1-Y\le1/2000$, then $8Y+1>35/4$. With $d$ the circle distance to $1/4$, $1-Y=2\sin^2(\pi d)\ge8d^2$ gives $d<6/1000$. For negative $Y$, $|Y+1/8|\le1/3200$. On the negative half wave the distance to the nearer sine zero lies between $198/10000$ and $202/10000$. At the first endpoint $2\pi d<1/8-1/3200$, at the second $2\pi d-(2\pi d)^3/6>1/8+1/3200$, using $3.14<\pi<22/7$. This gives $C,E$.

Here is the entire interval exclusion. For centers $v,w$ of source and target in those units, allow error $K r_v+r_w$ about the distance of $Kv-w$ to $10000\mathbb Z$, where the radii are $60,2,2$. For $B$ to $B$ at $K=3$ the central distance is 5000, and at $K=9$ it is zero with error 600. For $C$ to $C$ or $E$ to $E$ it is 400 with error 8 at $K=3$ and 1600 with error 20 at $K=9$. Every cross distance is at least 2300 with error at most 600. None can equal $10000h$ by §2. This covers both determinant signs. The proof uses only the update, so it holds for any sequence obeying the exact circle update with the true jump $K$, sign $\epsilon$, and shift $h$.

**Conditional.** On a block with no strict success, disjoint pairs each contribute more than $1/400$ to the sum of $T-3$, and a possible singleton contributes at least zero. Finitely many exceptions cost $O(1)$ since $|T|\le11$. Thus a liminf of block means below $3+1/800$ on growing blocks forces arbitrarily late strict successes. This explicitly covers the old equality case. No assertion of a low value follows from the absolute gap itself.

## 4. A larger signed gap under digit omission

**Paper proof.** Suppose all trits of $x$ after cut $i$ are 0 or 1. Put $v=\{sx\}$. According to its first trit,

$$
 v\in[0,1/6]\cup[1/3,1/2],\qquad
 a\equiv v+\epsilon c\pmod 1,\qquad
 c=\frac{s}{q(p+xq)}<\frac1{52}.
$$

Indeed $c=(\tau/27)p/(p+xq)\le15/(29\cdot27)$ since $x>7/5$. The shifted arcs give $-\pi/26\le Y<15/16$. For the upper bound the distance to $1/4$ is at least $1/12-1/52=5/78$. Use $\cos(5\pi/39)\le\cos(5/13)<15/16$ by the degree-four Taylor upper bound.

Write $G=T-3$. Concavity of $(1-Y)(8Y+1)$ gives $G\ge17/32$ on $[-1/16,15/16]$. On the remaining part $Y<-1/16$, we still have $G\ge1-8\pi/26>1/32$. Such a row forces the next one to have $G'\ge1$.

* For $\epsilon=-1$ the only way to have this negative sine is $v<c$. In fact $v<1/100$, since $2\pi(1/52-1/100)<1/16$. Now $v'=Kv$ and the next shift is positive.
* For $\epsilon=1$ we must have $0\le1/2-v<1/100$ by the same estimate. As $K$ is odd, $v'=1/2-K(1/2-v)$ and the next shift is negative.

In either case $0\le Y'\le2\pi(9/100+1/52)<7/8$, giving $G'=1+Y'(7-8Y')\ge1$. Pair each row with $Y<-1/16$ with its successor inside the block. These pairs are disjoint. Each contributes more than $33/32$, each unpaired ordinary row at least $17/32$, and only the last row can be exceptional without a partner. Its deficit against $33/64$ is at most $31/64$. This proves the opening inequality on every block starting after omission, using both possible jumps and the original sign throughout.

### Finite form with nine trits of lookahead

**Paper proof.** For every integer interval $I=[m,n]$ with $3\le m\le n$, let $N=n-m+1$ and let $C$ count **distinct positions** carrying a 2 from fractional place $i_m+1$ through $i_n+9$, inclusive. Then

$$
 64\sum_{\ell\in I}(T_\ell-3)\ \ge\ 33N-31-8361C.
$$

Call a row clean when the next nine digits from its cut contain no 2. On clean rows the two intervals for $v$ extend to the right by at most $\eta=1/(2\cdot3^9)$, since after nine digits an unrestricted tail can exceed the all-ones tail by at most this much. Put $b=1/52+\eta$. The same score bounds hold because

$$
 1-16\pi b>1/32,\qquad 2\pi(1/12-b)>5/13.
$$

There is one extra endpoint check. We have $c>1/243$ from $\tau>1/3$ and $p/(p+xq)>1/3$, so $9\eta<c'$ and $\eta<c$. For a negative shift the extended right endpoint cannot cross $1/2$ after shifting. For a positive shift with $Y<-1/16$, now $-\eta\le1/2-v<1/100$. The next shifted point is $1/2-K(1/2-v)-c'$, still below $1/2$ and within $9/100+1/52$ of it. Hence the successor bound holds whether or not that row is clean.

Pair only clean rows with $Y<-1/16$ to their successors as above. Each remaining unclean row has $G\ge-14$, costing at most $14\cdot64+33=929$ in the scaled inequality. Each 2 spoils at most nine rows because the cuts are strictly increasing integers. This gives the admissible constant $9\cdot929=8361$ (no claim of sharpness is made for $8361$). For instance, if the mean is at most 3 then $8361C\ge33N-31$. Notice also that this finite form handles arbitrary growing blocks with a bounded count of 2s, so the blocks in the limiting-mean statement below need not start after the last occurrence of digit 2.

**Conditional.** Any sequence of growing consecutive blocks of the true rows with liminf mean strictly below $3+33/64$ forces recurring 2. The finite bound even gives a positive proportion along the corresponding low-mean windows, whose lengths are at most $2(N-1)+9$. This conclusion goes directly through digit omission. Failure of the strict test alone does not give the two arcs used here.

## 5. How small an update error restores the numerator?

**Paper proof.** Let $b_\ell=m_\ell/q_\ell$ be any points on the indicated grids, with no coprimality requirement. Use $\|\cdot\|$ for circle distance to zero. If on **every sufficiently late edge**

$$
 \|b'-Kb+\epsilon h\|<\frac1{12q},
$$

then $b_\ell=a_\ell$ eventually (subscripts here index rows at offset 3). This improves the one-edge product-grid tolerance of [Controls §3](../../phase71/Pell/Controls.md#3-why-the-exact-grid-matters) when a whole tail is available.

Take $e_\ell$ to be a centered integer representative of $qm'-Kq'm+\epsilon s'$ modulo $qq'$. Thus $|e_\ell|<q'/12$. The next edge has jump $K'=s''/s'$ and opposite determinant sign. Since $q''=2q'+q$,

$$
 e_{\ell+1}\equiv-K'e_\ell\pmod{q'}.
$$

But $|e_{\ell+1}|+K'|e_\ell|<(5/2+9)q'/12<q'$. Hence this congruence is equality as integers. A nonzero error would grow by factors at least 3 while its bound grows by factors at most $5/2$. Therefore all errors on the tail vanish. Subtract the genuine recurrence. The next difference modulo one has denominator dividing both $q'$ and $q$, coprime by the determinant. Thus each such second point is genuine.

The order $1/q$ cannot be improved to arbitrary $O(1/q)$ tolerance. Section 6 gives rounded sequences with errors below $5/q$ and opposite outcomes on every late row. At least one must disagree with the initialized sequence infinitely often. The optimal constant is not claimed. The converse example keeps membership in the grids, without imposing exact **reduced** denominators. This distinction matters for BA-310, whose grid countermodels retain exact $q$-grid membership while failing the initialized numerator and consecutive-update relations.

## 6. Testing the proposed cancellation

For a possible upper estimate pair adjacent rows starting at the actual block start. With $T(v)=7\sin(2\pi v)+4\cos(4\pi v)$, each pair costs

$$
 T(u/q)+T(Ku/q-\epsilon s'/(qq')).
$$

The unpaired endpoint costs at most 11 in absolute value. A liminf of pair means (per pair) at most 6 would solve the strict problem. Averaging instead over all $u\bmod q$ would give zero when $q>18$ by summing frequencies $1,2,K,2K$. This changes the numerator, and the second argument need not even belong to the $q'$-grid. Indeed membership requires $Kq'u\equiv\epsilon s'\bmod q$, fixing $u$ modulo $q/\gcd(K,q)$. Averaging over each jump or parity separately also needs the actual conditional laws and their correct weights. Flipping the determinant sign, dropping the lift or replacing $Y$ by its negative tests another quantity.

### The two grid controls

**Paper proof, using [GF-588 and BA-310](../../phase78/Pell/README.md#3-a-sieve-for-a-prescribed-lift).** For these paragraphs $b=\{ktp/q\}$ is the surrogate at offset 0, $D_k=\lfloor ktp/q\rfloor$, $H=\lfloor2b-\epsilon\tau\rfloor$, $w=\{2b-\epsilon\tau\}$. The tested point is $b_3=(b+(D_k\bmod27))/27$.

* For J, eventually $27\mid D_k$. Then $0\le b_3<1/27$, so $0\le\sin(2\pi b_3)<7/8$ and $T(b_3)\ge4$ on every late row. Uniformity of $b$ within parity at offset 0 does not transfer to $b_3$ under this choice of lift.
* For the [lifted variant](../../phase78/Pell/README.md#5-the-earlier-lift-matters), eventually $2D_k\equiv-H\bmod27$. Strict successes can occur even though both covering offsets miss. For example on even rows with $\beta=\lfloor\ell/2\rfloor\bmod2=0$ and $U=\log_3(3\tau)$ near zero, $b$ approaches $(U+1/6)/2$ up to $o(1)$ by [GF-588 §2](../../phase78/Pell/README.md#2-the-analytic-law-survives-all-fixed-projections). Here $H=-1$ and $D_k\equiv14\bmod27$. At the limiting endpoint $b_3=1/2+7/324$, giving sine below $-1/8$ by the sine bound of §3. This persists on a fixed small open interval of $U$, visited with positive density.
* Yet the lifted means stay above 3. In each parity the scale law makes $U$ uniform separately for the two equally weighted $\beta$ values by [GF-588 §2](../../phase78/Pell/README.md#2-the-analytic-law-survives-all-fixed-projections). For fixed $U$ the limiting $b$ values are $\{\epsilon(U+1/6)\}/2$ and this value plus $1/2$. Thus $H$ increases by one and $D_k\bmod27$ changes by 13 modulo 27. The two $b_3$ values differ by a half turn modulo one. Boundary points have measure zero since the fractional-part branches are finite and $2b-\epsilon\tau$ is strictly curved on each. The $o(1)$ perturbation therefore leaves the limiting branch averages unchanged. Sines cancel between these two **limiting branches**, while $2b_3\equiv(w+\epsilon\tau)/27\bmod1$ gives $\cos(4\pi b_3)\ge\cos(4\pi/27)>3/4$ by $\cos z\ge1-z^2/2$. The limiting mean is strictly above 3. This branch pairing is unavailable on the true rows.

Both controls fail the numerator condition. As in [GF-588 §4](../../phase78/Pell/README.md#4-separation-exact-zeros-and-the-update), the corrected numerator modulo $q$ at $s$ would require $q/\gcd(q,s)\mid2(k-1)$, impossible eventually by the growth of the reduced denominator and $1<k=P^{o(1)}$. Section 5 then excludes a whole tail of small updates at offset 3. A finite splice of true rows does not fix the first failed edge. Evaluating the pair formula on either grid control while **predicting** the second value from the first would no longer sum its actual scores.

### One common tape and its roundings

**Paper proof.** Use the [changed initial point of Controls §2](../../phase71/Pell/Controls.md#2-every-consecutive-update-and-every-fixed-earlier-shift),

$$
 b_3^*=\{s(y/2+p/q-x)\}.
$$

After any finite prefix of $2x$, append one trit choosing either parity of $\lfloor sy\rfloor$ from then on, then concatenate blocks 02 and 20. These blocks preserve parity. Choose a non-eventually-periodic sequence with $y/2-x$ irrational, possible since only countably many are excluded. Every sufficiently late $\{sy\}$ is in $[20/243,1-20/243]$. At a block start the lower bound follows from 02 or 20, and one digit later the smallest five-trit prefix is 00202. Complement gives the upper bound.

Thus for even parity $b_3^*$ lies in $[d,1/2-d]$ with $d=10/243-1/52>202/10000$. Its sine is positive, so $T\ge3$ on every late row and §3 rules out limiting mean 3. For odd parity the arc shifts by $1/2$, so the sine is strictly below $-1/8$ with a uniform margin by §3. Both use the same $K,\epsilon,h$, the same choice of positive test and coherent lifts. Both miss the late middle test for the changed tape by the bounded runs in the cited control. The failure is at **initialization**. The row-3 difference is $y/2-x\bmod1$ and is irrational, as are all later differences. All exact denominator grids are lost. In particular the adjacent pair upper estimate cannot follow from the update, even with the nonexceptional projection conclusions that [GF-588 §6](../../phase78/Pell/README.md#6-one-common-tape-cannot-do-this) gives for these tapes.

Now round each $b_3^*$ to the nearest point of the $q$-grid. Its edge error is at most $1/(2q')+K/(2q)<5/q$. The two respective sine ranges persist eventually with a positive margin, proving the order statement in §5. One may even splice any finite initial block of genuine grid points if the error condition is only eventual.

## 7. Evidence, literature and remaining obligation

This is a builder self-review against dispatch base `465e90843362190854bb282c257bd6ea241ce7fe`. Cross-model review is not independent human peer review. The prior reader passes with its actual positive sign. The two bounds and the grid argument are paper proofs. The unconditional upper estimate is incomplete at the step of controlling the signed pairs at the prescribed numerator. No Lean verification of the new results is claimed.

**External input and scope.** In [Adamczewski and Bugeaud, *Annals* 165 (2007), Theorem 1, p. 549](https://adamczewski.perso.math.cnrs.fr/ComplexityI.pdf#page=3), the number of distinct length-$n$ words divided by $n$ tends to infinity for algebraic irrationals in integer bases. This applies to $x$ in base 3, but even a tape listing every binary word on 0 and 1 has $2^n$ words and omits 2. [Bilu, arXiv:0907.2098v1, Theorem 2.3, p. 4](https://arxiv.org/pdf/0907.2098v1#page=4) states Schlickewei's theorem for fixed independent systems of algebraic linear forms at finitely many places on integer vectors. [Corvaja and Zannier, arXiv:math/0311030v2, Proposition 2, (2.8), p. 7](https://arxiv.org/pdf/math/0311030v2#page=7) restrict large common local proximity to 1 for pairs of $S$-units outside finitely many exceptions to multiplicative subgroups. Their roles here are inherited through [GF-574](../../phase71/Pell/Separation.md) and the multiplier sieve and order exclusions in GF-588. Neither supplies the sign of a Fourier average on one initialized point per modulus. Sections 2–5 need neither external estimate nor the full projection theorem.

**Finite certificate.** [check.py](check.py) contains all inputs. From this directory the Hail replay uses standard input, leaving no remote files.

~~~sh
ssh -o BatchMode=yes hail 'cd /tmp && python3 -I -B -' < check.py
ssh -o BatchMode=yes hail 'cd /tmp && python3 -I -B -O -' < check.py
~~~

Both exit 0 with stdout byte-identical to [expected_output.txt](expected_output.txt) (LF). The 36 closed-interval exclusions cover every ordered arc pair, jump and sign. The script also checks the numerical inequalities in §§3–4. It brackets $\pi$ by alternating series in Machin's formula. For the sine magnitude it rounds the angle down to a multiple of $10^{-9}$ with error below $2\cdot10^{-9}$, then uses alternating Taylor bounds of degrees 15 and 13 and the Lipschitz bound. The score uses $4+7Y-8Y^2$ with derivative bounded by 24 on the working enclosure. Exact quarter turns use equality directly. All verification conditions survive optimization.

Rows 3–512 give 239 strict successes and zero failed updates out of 509. The checker verifies the finite inequality on all 130305 nonempty subintervals of those rows, counting 2s independently by integer square roots through place 825 (note that on the true rows this finite test has low power, because digit 2 occurs densely enough that almost all rows are unclean and the slack is large). The controls use rows 24–96. The rounded examples use periodic $y=1/4,5/4$ for an exact radical floor comparison. The finite grid analogues use $k=1+54n$, first $1\le n\le200000$ passing the displayed code filters (48 scale bins by powering, target tolerance $1/48$, coprimality, offset-0 miss, even $D_k$ and the respective congruence modulo 27). Neither sign nor update is filtered. J gives zero strict successes and the lift gives eight. Output `errors` counts nonzero edge residuals, `small` counts those strictly below $1/(12q)$ including zeros, and `hits` counts $T<3$. These finite counts have no asymptotic force.

**Next discriminating test, Open.** Reopen on new arithmetic information about $u=3^{j-3}p\bmod q$ jointly with the transition to $q'=p+q$. One precise sufficient input is a sequence of growing runs of disjoint consecutive pairs in §6 whose mean sum per pair has liminf below $7+1/32$ for the digit, or at most 6 for the original strict test. Alternatively prove cofinal strict successes directly. The obstruction is that restoring the grid and the update recovers the point but gives no upper bound there. The changed start refutes an update-only bound, and a complete residue sum discards exactly this point selection. No arithmetic cancellation survived at the [original logarithm half-scale cuts](../../../docs/research-directions.md#1-test-the-original-logarithm) (BC-09) or on the [initialized Padé rows](../../phase74/Results.md#4-allocation-of-balanced-ternary-corrections) (BC-16), so there is no transfer or benchmark promotion.
