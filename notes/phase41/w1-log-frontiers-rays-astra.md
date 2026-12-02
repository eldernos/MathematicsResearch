# Prime-band cancellation at a tenth of a nat per bit, and quantitative logarithmic ray blocks

## Campaign §8 structured header

1. **Exact mathematical target.** For rational Taylor sums for log 2, decrease both the full odd log-denominator per precision bit and the shifted binary denominator depth using a nonempty cancelled band. Determine what survives of the protected-prime argument for weighted rays, and make consecutive-block normality effective.
2. **Established inputs.** GF-235 gives the per-node Fermat congruence and the four-node contraction benchmark. GF-236 gives the local pole expansion, normality on covered cells, and a witness for every nonempty binary CR-07 or native ternary consecutive block. GF-232 gives positive dyadic completion. [Phase 40 Astra proofs](../phase40/w1-joint-log-rays-astra.md) · [Phase 40 Sonnet proofs](../phase40/w1-joint-log-rays-sonnet.md) · [Positive completion](../phase40/w1-packets-partitions-astra.md)
3. **Current decisive obstruction.** A genuine prime-band zero controls many good primes simultaneously. Fixed node primes can still have linearly growing depth. In the orbit problem, the digits of an integer power enter the uncovered windows. For the intrinsic head problem the fixed coprime denominator can grow exponentially in the head cutoff.
4. **Proposed method.** Add the active first-moment equation to the prime valuation equations of the identity. Synchronize the last Taylor indices at the node primes. On a ray, compute the integer visible between clean windows. For blocks, bound the pole valuation by a cyclotomic norm and complete the resulting exponential sums modulo a prime power.
5. **Independent alternative.** Finite prefix calculations use the positive atanh enclosure of log 2. The pole test uses direct modular summation independently of the root-of-unity formula.
6. **Weakest sufficient new theorem.** Bernoulli word counts on every macroscopic part of the explicit uncovered integers below suffice in the unit singleton case. For log 2, cancellation at each fixed harmonic for either native head with cutoff asymptotic to the orbit length suffices.
7. **Evidence classification.** The infinite deductions are **Paper proof**. **Finite certificate** means an exact bounded replay. **External input** and **Open** are identified below. No new theorem here carries a Lean certificate. Cross-model review is not independent human peer review.

## G1–G3. Two explicit identities

**Paper proof.** Each row below gives integers $(k,j,h,a)$, meaning the term $a\log(1+x)$, $x=j/2^k$, truncated after $hn$ terms at step $n$. Write $\ell_m(x)=\sum_{r=1}^m(-1)^{r-1}x^r/r$ and $S_n=\sum a\ell_{hn}(x)$. Each column group is a separate identity for log 2.

~~~text
        six nodes                      twelve nodes
    k    j    h     a                k    j    h     a
    6   -1   25   441                5   -1   24  -183
    6    1   25   318                5    1   24    18
    7   -3   25   -82                6    1   24  -180
    9   -5   18  -159                7   -3   24  -172
   10    5   16  -147                8   -3   24   -18
   15   37   13   -72                8   -1   24   174
                                     8    5   24  -360
                                    10    1   12   174
                                    14   15   12     9
                                    15   -9   11  -174
                                    15   31   12   180
                                    16   29   11   174
~~~

For the six nodes use the prime valuation rows of $1+x$ at $2,3,5,7,13$, followed by the row $x[ h=25]$. The resulting matrix has determinant $1/128$. The displayed coefficients solve it with right hand side $(1,0,0,0,0,0)$. For the twelve nodes direct integer multiplication gives $\prod(1+x)^a=2$ and $\sum_{h=24}ax=0$. In both identities **no nonempty subset of the weighted nodes has product one**. The replay checks every subset; the top nodes have individually nonzero first terms. The cancelled interval therefore requires the actual logarithm representation. One can find these solutions by selecting smooth odd numerators near powers of two, assigning a common longest cutoff to a subset, and solving these linear equations over the rationals. These witnesses establish attainable rates; global Pareto optimality is open.

Write $R(t)=\sum a\ell_{\lfloor h/t\rfloor}(x)$. In the six-node case $R=0$ on $(18,25]$. On $(16,18]$ and $(13,16]$ the fourth and then fifth first terms give strictly positive sums. Below and including 13 every node is active, and the total tail relative to log 2 is bounded by $\sum |a||x|^2/(1-|x|)<1/2<\log 2$. Thus its exact surviving length is 18. In the twelve-node case $R=0$ on $(12,24]$, $R=18573/32768$ on $(11,12]$, and for $t\le11$ the tail bound with exponent $1+\lfloor h/11\rfloor$ at each node is $<1/2$. Its surviving length is exactly 12. In particular nonuniform scheduling and contraction alone, with all bands retained, would charge **twice** the actual rate for the twelve-node sum.

For an odd prime $p>\sqrt{n\max h}$, reduction of $pS_n$ modulo $p$ leaves exactly $R(p/n)$ by Fermat's theorem. On any fixed finite set of cells nonzero numerators exclude only finitely many primes. The small primes below $\epsilon n$ cost at most $\vartheta(\epsilon n)+O(\sqrt n\log n)$ from the index lcm. Let $n$ grow, then send $\epsilon$ to zero. The prime number theorem (**External input**) gives $\log q_n=\alpha n+o(n)$ for the odd denominator $q_n$ and the surviving length $\alpha$. All coefficients are integers and all node denominators are powers of two, so the good-prime and full odd rates agree. Odd factors of $1+x$ in the identity equations are distinct from denominator primes of $x$.

Define actual precision as $-\log_2|\log 2-S_n|$. For the six nodes it equals $\kappa n+\log_2 n+O(1)$, with $\kappa=18\log_2(512/5)>120$. The fourth node uniquely maximizes $|x|^h$. For the twelve nodes $\kappa=120$ exactly. Indeed integration of the finite geometric remainder gives
$$
 \log(1+x)-\ell_{hn}(x)
 =\frac{(-1)^{hn}x^{hn+1}}{hn(1+x)}(1+O(1/n)).
$$
Only $-1/32,1/32,1/1024$ tie for the slowest tail. Their cutoffs are even and their combined leading constant $\sum ax/[h(1+x)]$ is positive. The two unshifted binary depths have limsup per step 195 and 192 respectively by G4. In the second example the tied $k=8$ terms have $\sum a/h=-17/2$.

With shift $P_n=\lfloor\kappa n\rfloor$, the six-node full odd rate is $18/\kappa<3/20$ nats/bit and the shifted depth limsup is $195/\kappa-1<5/8$ bits/bit. For the twelve nodes these numbers are **$1/10$ and $3/5$**, strictly below both Phase 40 targets. Coefficient heights (maximum absolute integer) are 441 and 360; the four-node control has height 41. The shifted numerator log-height limsup in bits per precision bit is $(d+\alpha/\log 2)/\kappa$, where $d=195,192$ respectively: the shifted rational has magnitude comparable to $2^{P_n}$. The period after radix clearing is exactly ${\rm ord}_{q_n}(2)$. The surviving proportional band supplies superpolynomial order growth by the Phase 39 order count; no ordering of the two periods at all large cutoffs follows. [Order-count proof](../phase39/w1-moment-logs-sol.md)

**Finite certificate.** At $n=1$, using the same shift of 120 for comparison, the six-node tuple (integer precision, odd denominator, shifted depth, numerator bit length, period) is **(123, 17017, 72, 206, 120)**. The twelve-node tuple is **(121, 1155, 73, 203, 60)**. Step-one shifted depths need not follow the asymptotic ranking.

**Exact schedule optimum on the twelve fixed weighted nodes (Paper proof).** Measure the rates per bit of guaranteed termwise precision. Allow *all* positive real schedule slopes $\lambda_i$, normalized by $\min_i\lambda_i\log_2(1/|x_i|)=1$. At $t\le1/10$ the cutoff floor at node $i$ is at least $m_i=\lfloor10/\log_2(1/|x_i|)\rfloor$. The total error of the real band value relative to log 2 is at most
$$
 \sum_i\frac{|a_i|\,|x_i|^{m_i+1}}{(m_i+1)(1-|x_i|)}<1/2 .
$$
This strict inequality uses only rational powers. The index $m_i$ is the last nonnegative integer $m$ with $2^{10}|x_i|^m\ge1$. Thus every feasible schedule incurs at least $1/10$ nat/bit. Suppose it attains this minimum with $\max_i k_i\lambda_i<8/5$. The longest slope is at least $1/5$ because of the nodes of absolute value $1/32$. Only depths $k<8$ could occur at that slope. On a nonempty interval just below the longest slope the band value is the sum of $a_i x_i$ over those tied nodes. The four possible contributions multiplied by 128 are $732,72,-360,516$. No nonempty subset sums to zero. This supplies additional band mass above $1/10$, a contradiction. With coefficients and nodes fixed, the lexicographic optimum is $(1/10,3/5)$ in full odd rate and shifted clearing depth over real schedules, and in full odd rate and shifted **reduced** depth over rational schedules.

**Paper proof (rational reduced depth).** Use the increment argument in G5 and Phase 40's collected-base depth formula. A group deleted by that argument would be a product-one subset, ruled out by the finite subset check. The normalized termwise precision slope therefore equals the guaranteed actual precision slope for rational schedules. Passing to an integer-schedule subsequence gives the reduced-depth lower bound, and the termwise upper bounds hold on all residue classes. [Phase 40 depth formula](../phase40/w1-joint-log-rays-astra.md#1-the-per-node-band-law)


### Mixed and Gaussian nodes; a radix change

**Paper proof.** The following mixed example has a genuine exceptional odd node prime. The columns are $(d,k,j,h,a)$, with $x=j/(d2^k)$. The first two nodes require $d=3$.
~~~text
 3  23     7   6   -180
 3  26  -103   6    360
 1   5    -1  24   -363
 1   5     1  24    378
 1   6    -1  24   -360
 1   6     1  24  -1440
 1   7    -3  24    368
 1   8    -3  24   -378
 1   8    -1  24    534
 1  10     1  12    174
 1  14    15  12    369
 1  15    -9  11   -174
 1  15     7  10   -360
 1  16    29  11    174
~~~

The product equals 2 and has no product-one subpacket. The first moment of the longest group vanishes, and on $t\le12$ the absolute remainder with orders $\lfloor h/12\rfloor$ is $<1/2$. Thus the good rate is $12/120=1/10$. The slowest terms have $|x|^h=2^{-120}$, even cutoffs and combined leading constant $2738381/2796200$. Coefficient height is 1440. The exceptional 3-depth has slope limsup 6, and the binary depth has slope limsup 192. G4 realizes **both** on the same subsequence since their endpoint coefficients are $30$ and $13/2$. The full odd rate limsup is therefore $(12+6\log 3)/120<5/32$, using $\log 3<9/8$, while the shifted binary depth limsup is $3/5$. The shifted numerator log-height limsup per bit is $[192+(12+6\log 3)/\log 2]/120$. This example distinguishes the good-prime rate from the full odd rate even though it improves both benchmark coordinates. **Finite certificate.** At step one and shift 120, the odd denominator is 93555, the shifted depth is 73, the numerator has 209 bits and the period is 1620.

There is also an exact Gaussian realization of the twelve-node identity. Replace the $1/1024$ node by the conjugate nodes $i/32,-i/32$, each with coefficient 174 and cutoff $24n$. Pairing powers yields $\ell_{2m}(iz)+\ell_{2m}(-iz)=\ell_m(z^2)$. The conjugate infinite logs use the principal branch and sum to the real log. The rational prefix and all rates are therefore identical, including at inert primes. This change of alphabet gives no additional improvement. In observation radix $2^a$, a shift of $\lfloor120n/a\rfloor$ digits has the same asymptotic precision in bits. The twelve-node clearing delay is $3/(5a)$ radix digits per bit, and the period is ${\rm ord}_{q_n}(2)/\gcd(a,{\rm ord}_{q_n}(2))$.

## G4. Simultaneous local slopes at one prefix

**Paper proof.** For any finite rational nodes, fixed nonzero rational coefficients and positive integer cutoffs $h_i n$, set $d_l(n)=v_l({\rm den}\,S_n)$, $K_l=\max_i h_i\max(0,-v_l(x_i))$. For each of finitely many primes with $K_l>0$ impose the endpoint condition
$$
 C_l=\sum_{i:\,-h_iv_l(x_i)=K_l}a_i/h_i\ne0.
$$
Then **one sequence** $n_j$ realizes $d_l(n_j)=K_l n_j+v_l(n_j)-v_l(C_l)$ simultaneously at every listed prime for all large $j$. In particular these slopes give the exact limsup of every nonnegative weighted sum of these depths, including after individual linear shifts and positive parts. For rational schedules use the common-denominator subsequence and divide each slope by that common denominator; the ordinary termwise upper estimate applies on the other residue classes as well.

Take $n_j=C(\prod l)^j$ with $C$ divisible by every $l-1$ and by two. Normalize the endpoint terms at $l$ by $n_j l^{K_l n_j}$. Each maximal unit base $(l^{K_l}(-x_i)^{h_i})^{n_j}$ tends to 1 in $\mathbb Q_l$, by Fermat and lifting the exponent (also for odd 2-adic units). Thus the normalized endpoint sum tends to $-C_l$. For a term $h_i n_j-v$ behind a maximizing endpoint, with $0<v<l^j$, the index has valuation $v_l(v)$ and its normalized valuation is at least $v_l(n_j)+v_l(a_i)+v(-v_l(x_i))-v_l(v)$. This tends uniformly to infinity. For $v\ge l^j$, the linear loss in node depth dominates $O(\log n_j)=O(j)$. Every nonmaximizing node loses a positive multiple of $n_j$, using the ordinary termwise upper bound even for integral nodes. This proves the assertion at the same prefix. The upper bound $K_ln+O(\log n)$ follows by taking the worst single denominator.

For example $\log 2=\log(1+1/2)+\log(1+1/3)$ attains the two slopes simultaneously at $n=6^j$. Here a full off-radix calculation in binary has a genuine exceptional 3-cost. Without the endpoint condition, the exact individual limsups $s_l$ can instead be computed by the collected finite-difference bases in Phase 40. For weights $w_l\ge0$, the limsup of the sum lies between $\max_l w_l s_l$ and $\sum_l w_l s_l$; equality with the upper endpoint for positive weights holds iff the vector $(s_l)$ is a joint cluster point (boundedness and compactness). Under the endpoint condition the preceding proof supplies that cluster point. This proves a lower bound for a **limsup**, not a lower limit for every prefix. Tied nodes really can disappear: $\ell_{2n}(x)+\ell_{2n}(-x)-\ell_n(-x^2)=0$ identically, even for $x=1/6$, with two simultaneous nominal slopes. No sum of unsynchronized local limsups is used.

## G5. A sharp obstruction for growing fixed-S searches

**Paper proof using external inputs.** Allow the dyadic nodes $j/2^k$, nonzero rational coefficients and integer cutoffs $M_i$ to change at every precision parameter $P\to\infty$. Assume reduced, distinct nodes, $|x_i|<1$, the odd numerators of $1+x_i$ supported on one fixed finite prime set $S$, and coefficient log-heights $o(P)$ uniformly. Suppose the *termwise* budgets are
$$
 \min_i M_i\log_2(1/|x_i|)\ge (1-o(1))P,\qquad
 \max_i k_i M_i\le(1+o(1))P .
$$
Then $\liminf \log q_P/P\ge1/2$. The constant is sharp if $S$ includes the primes of the binary CC-01 identity. The argument covers changing support, coefficients and schedules. The hypothesis is a clearing budget; an unexpectedly small **reduced** denominator after a cancellation between high-depth nodes need not obey it.

Indeed, writing $u=2^k+j$, all exponents of its odd prime factors are $O_S(k+1)$. The nonzero logarithmic form $\log(u/2^k)$ has absolute value $\gg_S (k+1)^{-C_S}$ by Matveev's theorem. Near one this also bounds $|u/2^k-1|$ below up to a constant; away from one contraction is bounded anyway. Hence $\log_2(1/|x|)=O_S(1+\log(k+1))$. The two budgets force $k$ into a fixed finite set. On that finite set each $|j|>1$ gives a strict gap between $k$ and $\log_2(1/|x|)$; eventually every active $|j|=1$ and $M_i/P=1/k_i+o(1)$ uniformly. [Matveev's linear forms bound](https://www.mathnet.ru/eng/im314)

At the aligned cutoffs the cyclotomic classification (Phase 40 E40-3, using Zsigmondy as **External input**) reduces every such identity to Taylor plus a rational parameter $c$ times the CC-01 minus Taylor difference. For $p/P=t$, the aligned band has the value $T_{\lfloor1/t\rfloor}(c)$ in that proof. If $c\ne1$, $T_1=(1-c)/2\ne0$ and $(1/2,1]$ survives. If $c=1$, every $T_h$ for $h\ge2$ is strictly positive and $(0,1/2]$ survives. For any fixed $\epsilon>0$, on $t\ge\epsilon$ the moving cutoffs disagree with aligned floors only in shrinking neighborhoods of finitely many fixed endpoints. Their prime log mass is $o(P)$ by the PNT, first enclosing them in fixed small neighborhoods. The numerators and denominators of the finitely many relevant nonzero rational band values have log mass $o(P)$, since the alphabet is now bounded and all coefficient heights are subexponential. The same holds for the excluded coefficient primes. Let $\epsilon\downarrow0$; the proof works even if $c=1$ and $c\ne1$ alternate. CC-01 with aligned cutoffs has rate $1/2$ and $o(P)$ shifted depth by E40-3. Thus this obstruction remains sharp along growing parameters. **Open.** Removing the fixed prime support, or replacing the clearing budget by a reduced-depth bound for a single arbitrary diagonal sequence.

**Reduced-depth version for a sequence of fixed linear schedules (Paper proof).** There is a stronger obstruction in the order of limits used for frontier optimization. For each family member first send its iteration $n$ to infinity at integer cutoffs $h_i n$. Normalize by its *guaranteed actual* precision slope $\kappa=\liminf_n -n^{-1}\log_2|\log 2-S_n|$, and shift by $\lfloor\kappa n\rfloor$. Then vary the identity, allowing arbitrarily many dyadic nodes and unbounded coefficient height, still with fixed $S$. If the **actual reduced** shifted depth limsups per bit tend to zero, the lower limit of the full odd rates per bit is at least $1/2$. This is sharp for $S$ admitting CC-01. This result does not require the endpoint condition of G4.

To see this, collect indices with the same rational base $\beta=(-x_i)^{h_i}$ in the increment $S_n-S_{n-1}$. Each group contributes $\beta^n f_\beta(n)$ with a rational function $f_\beta$, obtained by writing the last $h_i$ terms over their linear index denominators. If that function vanishes identically, the group's prefix vanishes at every $n\ge1$ by telescoping from zero. Delete the group; its infinite logarithmic contribution also vanishes. A group with surviving $f_\beta$ contributes its precise local slope in the maximum formula of Phase 40 §1, so the **reduced** binary depth limsup is now $\max_i k_i h_i$ per step. In particular one may delete a tied cluster without changing *any* of the observables, before applying the clearing-budget argument.

Likewise the guaranteed actual precision slope after deletion is precisely $-\log_2 R$, $R=\max|\beta|$. Termwise tails give the lower bound on precision. In the finite difference the dominant bases are $R,-R$; at least one parity has a nonzero rational-function coefficient of $R^n$, since otherwise both functions vanish identically. Its magnitude for large integers in that parity is bounded below by an inverse power of $n$; the other bases are exponentially smaller. At least one of the two adjacent absolute errors is at least half the size of the difference. This yields the reverse bound on the liminf, including ties in the real tails. Consequently $\kappa=\min_i h_i\log_2(1/|x_i|)$, and the actual vanishing-depth assumption gives $\max_i k_i h_i/\kappa\to1$. Apply the fixed-$S$ contraction argument to the ratios $h_i/\kappa$. Eventually only reciprocal signed powers remain and these ratios approach $1/k_i$ uniformly. The aligned first band or the aligned CC-01 lower half again survives away from shrinking endpoint neighborhoods. For each separate fixed identity the exact PNT rate is the *length* of its rationally nonzero bands; the fixed coefficient primes have already disappeared in the inner limit, so no height bound is needed. This proves the reduced-depth obstruction in this order of limits. The unrestricted growing-prime-support problem and uncontrolled single diagonal with changing coefficients remain open.

## G6. Positive grouping and a protected component of the six-node formula

**Paper proof.** Here regroup by *Taylor order*, distinct from the asymmetric prefixes used in G1. Write $t_r=(-1)^{r-1}\sum a_i x_i^r/r$. Extract two copies of $u_r=1/(r64^r)$ from every row. Pool the first six residual rows $t_r-2u_r$ into one positive group (exact rational check). Every residual row from $r=7$ onward is positive: the $-3/128$ node contributes $82(3/128)^r/r$, and $82(3/2)^7>2+\sum_{i:k_i\ne7}|a_i|$. All other $|x_i|\le1/64$. This is a positive decomposition of the transformed total using a split of rational row weights.

Keep one entire $u_r$ stream on the protected rays $r=mp^j$, $p\nmid m$, for any odd prime $p$. Its complete singleton rays carry the $p^{-j}$ pole with coefficient $1/m$, and are normal in binary by GF-236 with $64=2^6$. Put the second stream and all residual groups in a positive dyadic partition as follows. At each dyadic $X\ge8$, take all unused terms through $X$. For each odd prime power $q=l^e\le X$, offer helpers **only from the second stream** at the indices $2^v qk,2^{v+1}qk$ in $(X^2,4X^2]$, for odd $1\le k<l$, taking the first doubling past $X^2$. The $l-1$ residues $q u_m\bmod l$ are units. Their subset sums fill the group, since each new unit increases the size of any proper subset-sum set. Process primes then depths in descending order. Each helper introduces only smaller odd primes besides $l$, and has $l$-depth exactly $e$. Thus every occupied stage closes to a dyadic sum. The banks are disjoint by largest odd prime, its exponent and odd part. At the next dyadic stage earlier helpers lie below its fresh interval. Every index is eventually covered, with deadline at most $4\max(8,2^{\lceil\log_2 N\rceil})^2$. **Finite certificate.** For the initial six residual rows the single helper $u_{80}$ already gives a positive dyadic sum. GF-232's method therefore coexists with an entire reserved protected stream in this transformed identity. This does not transfer normality from that stream to the sum or preserve the G1 cutoffs under the regrouping.

The **subquadratic** version of GF-232 transfers as well. Pool only the first four residual rows (their sum and residual rows 5 and 6 separately are positive). Start the stages at $X=4,16,64,\dots$, and use the GF-232 reservoir in $(T,4T]$, $T=12X^{3/2}$, again solely on the unreserved helper stream $u_m$. In the large-prime case $q=l^e,\ H=6\lceil\sqrt l\rceil,\ 2H\le l$, its indices are $Lk$ for $H\le k<2H$, where $L$ is $q$ doubled until $LH>T$. The inverses of $q u_{Lk}$ modulo $l$ are a common unit times $k(64^L)^k$. For a fixed gap $0<h<H$, equality of two labels requires $(1-B^h)k=hB^h$ with $B=64^L$; there is at most one solution, so there are fewer than $H$ collisions. Cauchy–Schwarz leaves more than $H/3$ distinct residues. The Dias da Silva–Hamidoune restricted-sum bound (**External input**) fills the field using half of those residues. The small-prime case uses the same two doublings of odd multipliers as above with lower endpoint $T$. The descent is unchanged, and $4T\le384 N^{3/2}$ at the first stage reaching $N$. Thus the subquadratic deadline holds for the whole positive remainder while the first protected stream stays intact. [GF-232 reservoir proof](../phase40/w3-cross-track-exploitation-astra.md#3-a-subquadratic-deadline-for-positive-dyadic-partitions) · [Restricted-sum theorem](https://doi.org/10.1112/blms/26.2.140)

There is a separate obstruction for the unsplit six-node sum in chronological binary exponents. Writing it as $\sum_{e\ge1}W(e)/(e2^e)$ gives $W(e)=\sum_{k\mid e}ak(-1)^{e/k-1}j^{e/k}$ over the displayed nodes. At $e=7$ and $e=7p$ for any odd prime $p$, only $k=7$ divides the exponent: neither 9 nor 15 divides $7p$ and all other candidates are even. Thus $W(7)=574\cdot3$ and $W(7p)=574\cdot3^p$. **No odd prime yields ray-constant chronological weights for this identity.** The positive decomposition supplies a protected summand by splitting rows; it does not license a protected-pole argument for the original unsplit chronological combination.


## H1–H2. An integer test on uncovered windows

**Paper proof.** Fix a prime $p\nmid b$, integers $m,s\ge1$, and a reduced ratio $C/D$ with $0<|C|<D$. Consider $Y=\sum_{j\ge0}(C/D)^{mp^j}/p^{sj}$. Suppose $D\mid b^a$ for some $a$, put $\tau=\max_{l\mid b}v_l(D)/v_l(b)$ and $\eta=\log_b(D/|C|)$, and assume
$$
                    0<\eta<\tau<p\eta .
$$
These are genuinely noncommensurable observation windows. Put $M=mp^j$, $L=\lceil\tau M\rceil$, $L'=\lceil\tau pM\rceil$, $Q=p^{sj}$, and let $S_j$ include the terms through $j$. Write $r_j$ for the least residue of the integer $Qb^L S_j$ modulo $Q$. Calculate the following nonnegative residue using ordinary integer division (floor division also for signed $C$):
$$
 V_j=\left\lfloor\frac{p^s b^{L'-L}r_j+C^{pM}(b^{L'}/D^{pM})}{p^sQ}\right\rfloor
                          \pmod {b^{L'-L}}.
$$
Use exactly $L'-L$ base-$b$ digits, including leading zeros. The next state $r_{j+1}$ is the numerator inside this division reduced modulo $p^sQ$; the initial state modulo 1 is zero.

**Finite certificate (singleton recurrence).** The replay checks the quotient and the next residue against the directly summed rational prefix at four steps for each of five singleton rays. These include BA-111, a case with $s=2$, and the cases $(b,D,C,p,s)=(12,8,-3,5,1)$ with $m=2,3$ and $\tau=3/2$. The odd seed exercises flooring a negative noninteger and taking ceilings at noninteger clearing thresholds. The finite-family extension below is a paper deduction.

The shell $[L,L')$ has two observation intervals. The **clean** one ends at $p\eta M$. At its shifts the scaled old prefix is a rational orbit with denominator exactly $p^{sj}$ if $p\nmid C$ (the last term has uniquely least valuation), and the omitted real tail is small outside a guard of $j^2+O(1)$ shifts. Every subinterval of length $\gg M$ in it becomes uniform by Vandehey's fixed-prime exponential-sum theorem (**External input**), applied also to fixed harmonics. If $p\mid C$, the $p$-part of every sufficiently late term is integral. The early terms have a fixed prime-to-$b$ denominator after clearing, so these clean phases tend in empirical law to the periodic orbit of that early rational part, which may be the single point zero. [Vandehey, Corollary 1.2](https://arxiv.org/pdf/1606.07911)

The **uncovered** interval $[p\eta M,L')$ reads the corresponding trailing slab of digits of $V_j$. More precisely at distance $j^2+O(1)$ from the right edge, the circle distance between the true phase and $\{b^{n-L'}V_j\}$ tends uniformly to zero. Indeed one may now include the term at $pM$: the next real threshold $p^2\eta M$ exceeds $L'$ by $\gg M$. Replacing $b^{L'}S_{j+1}$ by its floor costs at most $b^{n-L'}$; dropping multiples of $b^{L'-L}$ changes the phase by an integer. The floor modulo this power of $b$ is exactly the displayed Euclidean quotient. Thus the gap test uses one previous residue and the integer $C^{pM}$, without digits of the target real. It computes a weak orbit law even when limiting measures have atoms. Word counting by perturbation at a discontinuity requires separate one-sided control or a boundary-null limiting law.

In the unit case this gives an **iff** extension: $Y$ is base-$b$ normal precisely when, for every sequence of subintervals in these uncovered slabs of lengths $\gg M$, their integer phases are uniformly distributed as $j\to\infty$. Necessity follows by subtracting two equidistributed prefixes with endpoints $O(M)$; sufficiency follows by summing over shells and discarding the guards. More explicitly one can discard shells before $\epsilon N$, leaving $O_{p,\epsilon}(1)$ intervals for a prefix of length $N$; pieces of length $o(N)$ contribute $o(N)$. Send $\epsilon$ to zero. Equivalently use all fixed words on macroscopic slabs since Lebesgue measure is boundary-null. This reduces the test to explicit integer digit statistics; it is not an effective decision procedure for arbitrary ratios.

There is a finite-family version. For fixed rational prefactors and $p$-unit ratios $C_i/D_i$ with $b$-supported $D_i$, split the normalized shell $[1,p)$ at each $\eta_i m_i p^r$ and $\tau_i m_i p^r$ inside it ($r\in\mathbb Z$), also adding the shell ends. Only finitely many endpoints occur. On an open cell $(u,v)$ use the prefix through $j=k+\ell_i$ in ray $i$, where $\eta_i m_i p^{\ell_i}\le u<\eta_i m_i p^{\ell_i+1}$. The next real thresholds are at least $v p^k$. If every $\tau_i m_i p^{\ell_i}\le u$, this cell clears after a logarithmically growing guard. Its test is the GF-236 pole test with these offsets, with the torsion and logarithm of $(C_i/D_i)^{m_i}$ in place of those of the reciprocal integer base. This follows by expanding the unit to degrees $<s_i$ in $\mathbb Q_p$ and summing geometric progressions as in the cited Phase 40 proof. The highest surviving pole yields uniformity on all macroscopic pieces by Vandehey. If all vanish, a fixed finite grid precludes normality. On each other cell put $E=\lceil vp^k\rceil$ and use the integer $\lfloor b^E S_{\rm cell}\rfloor\bmod b^{E-\lfloor up^k\rfloor}$, with $S_{\rm cell}$ the rational prefix just specified. Its phase approximation follows from the same tail and floor bounds. Normality is equivalent to a pole on every clean cell and uniformity on every macroscopic part of every remaining integer slab. Actual cancellations of uncleared denominators are allowed by the integer test. A vector obeys the analogous uniformity test after every nonzero integer linear combination. When no gaps occur this specializes to the full-coverage test. The simpler one-residue formula above exploits the geometry of a single ray.

**Exact mixing weights.** For the singleton write $N/M\to z\in[\tau,p\tau]$ along prefixes ending in shell $j$. Up to $o(N)$ the proportion of clean starts tends to
$$
 d(z)=\frac{(p\eta-\tau)/(p-1)+\min(z-\tau,p\eta-\tau)}{z}.
$$
The first numerator term sums the earlier geometric shells. The minimum and maximum proportions are $d_-=(p\eta-\tau)/[(p-1)\tau]$ and $d_+=(p\eta-\tau)/[(p-1)\eta]$, at the shell boundary and clean endpoint respectively. Along any subsequence where the uncovered integer empirical law (all gaps through $N$, weighted by their lengths) tends to $\nu$, the full law is exactly $d(z)\mu+(1-d(z))\nu$. Here $\mu$ is Lebesgue measure in the unit case and the finite periodic law in the integral case. Conversely compactness extracts $z$ and such a gap limit for every orbit cluster law. This describes all mixtures in terms of an explicit integer sequence; it does not assert arbitrary $\nu$ are realizable. Endpoint guards summed through $N$ cost $O((\log N)^3)$.

In the unit case every fixed word of length $r$ has lower frequency at least $d_- b^{-r}$, and the upper limiting interval discrepancy is at most $1-d_-$, by using uniformity on the clean portions uniformly over intervals. For the $3/5$ ray of the native atanh expansion in radix 5 with $p=7,m=s=1$, $5^7>3^{10}$ gives $d_->11/60$. This proves disjunctivity and an explicit Bernoulli floor on a weighted ray without full coverage.

**Mandatory BA-111 test.** Take $b=D=16,\ C=p=3,\ m=s=1$. Each $3^{3^j}/3^j$ is an integer. The clean orbit is at zero with a positive real tail, so every fixed zero word occurs at all sufficiently deep clean starts outside the guards. Since $16^2>3^5$, $\eta>3/5$ and $d_->2/5$. Thus even the **lower frequency of the single digit zero exceeds $2/5$**, and the lower limiting interval discrepancy is at least $d_-$ (use arbitrarily small arcs at zero). This proves simple nonnormality. A local unique-minimum argument ignoring the numerator $3^{3^j}$ would predict the wrong result. **Open.** Determining the uncovered law for the $3/5$ ray, and a full classification when $p\eta\le\tau$ or a node denominator has primes outside $b$.

## H3. An explicit bound uniform over consecutive blocks

**Paper proof.** Here discrepancy $D_N$ is the supremum over circle intervals of the absolute difference between frequency among shifts $0,\ldots,N-1$ and length. Use $(b,p,c)=(2,3,1)$ for CR-07 and $(3,5,2)$ for the native ternary blocks. For position $K\ge0$, length $L\ge1$, set $S=K+L$ and take $M=\{K<m\le S:p\nmid m\}$, retaining only odd $m$ in the ternary case. The scalar is
$$
 F=\sum_{m\in M}\frac{c}{m}\sum_{i\ge0}\frac{b^{-mp^i}}{p^i}.
$$
The empty block is zero. For every nonempty block Phase 40 supplies a prime $q\ne p$ with a unique maximum of $v_q(m)$; in the ternary case choose $q\ne2$. A singleton may choose any admissible prime. The following bound includes all constants.

Set $D={\rm lcm}_{m\in M}m,\ C=D/b^{v_b(D)},\ T={\rm ord}_C(b)$ with $T=1$ if $C=1$. For each $w=S,\ldots,pS-1$ put $e_m=\lfloor\log_p(w/m)\rfloor,\ U=\max e_m$, and
$$
 Z_w=\sum_{m\in M} c(D/m)\,\omega^m p^{U-e_m},
 \qquad A=\max(0,\max_w(v_p(Z_w)-U)),\qquad B=\max_w U .
$$
Here $\omega$ is the Teichmüller lift of $b^{-1}$ in $\mathbb Z_p$, an ordinary sign at $p=3$ and a Gaussian unit at $p=5$; the embedding at $p$ is specified by this residue. At a prime over the witness $q$, precisely the maximizing index has a unit summand, since $q\nmid cp$. Thus $Z_w\ne0$ on every cell. If $H_w=c|M|Dp^U$, its integer norm in degree one or two has absolute value $\le H_w^2$. Hence $p^{v_p(Z_w)}\le H_w^2$; compute the valuation modulo any power exceeding this bound. This tracks the exact role of $q$: it certifies termination, and changing a valid witness for the same block leaves $A,B,T$ unchanged. One may use the norm bound itself for a coarser onset.

The prefix through $i=k+e_m$ applies on the shifts $[wp^k,(w+1)p^k)$. Its protected depth, whenever $k>A$, is **exactly** $e=k+U-v_p(Z_w)$. Indeed $b^{-mp^i}-\omega^m\in p^{i+1}\mathbb Z_p$, and after division by $p^i$ the errors in the sum are integral. The geometric sum of the torsion terms is $p^{-k-U} Z_w/[D(1-p)]$ plus an integral term. Thus $k-A\le e\le k+B$. After a left guard of at least $v_b(D)$ shifts, the remaining coprime denominator divides $Cp^e$, with exact $p$-part $p^e$. After a right guard of $g$ shifts the tail contributes at most $4b^{-g}$ in circle distance since each omitted exponent occurs at most once and each coefficient is at most two.

**Completion estimate.** On $X$ consecutive shifts of this rational orbit and at harmonic $h$, put $P=p^{e-v_p(h)}>1$. The absolute exponential sum is at most
$$
             2TX/\sqrt P + T\sqrt P(2+\log P).
$$
Split the shifts modulo $T$ so that the $C$-part has constant phase, and use CRT at $P$. Both bases are primitive modulo every $p^a$, by their orders modulo $p^2$ and the binomial lifting formula. The progression cycles through a multiplicative coset of length $t=\varphi(P)/\gcd(T,\varphi(P))$. Each complete temporal Fourier coefficient of this cycle is bounded by $\sqrt P$: extend its character from the subgroup to all units and average the extensions. For completeness, for a multiplicative character $\chi$ the Gauss sum at a primitive additive frequency has squared magnitude $\sum_{u}\chi(u)c_P(u-1)$, with $c_P(a)=P[ P\mid a]-(P/p)[ P/p\mid a]$ by subtraction of multiples of $p$. For $P>p$ the remaining inner character sum on the kernel modulo $P/p$ is zero or its size, giving a bound $P$; for $P=p$ the same expression gives $p$ or 1. Fourier inversion on the temporal cycle bounds an incomplete remainder by $\sqrt P(2+\log P)$, using $|\sum_{j<r}e^{2\pi i f j/t}|\le t/(2\min(f,t-f))$ for $0<f<t$. Whole periods cost at most $X\sqrt P/t$ after summing the progressions. Since $\varphi(P)\ge P/2$, the claimed inequality follows. The bound is independent of the starting residue or shift within a cell.

**Uniform onset.** Put $J=\lfloor\log_p(N/S)\rfloor$. For
$$
  J\ge\max(128,S,8(A+2),2B)
$$
one has the entirely explicit bound
$$
                  D_N(F;b)\ \le\ 100p^2(T+1)(J+2)^3 p^{-J/16}.
$$
In particular for a requested error $\epsilon>0$, take the first integer $J_0$ satisfying this threshold and the right side $\le\epsilon$. It decreases thereafter by logarithmic differentiation. The onset $N_0=Sp^{J_0}$ works for every later $N$. Although the constants vary with position and length, each is given by integer operations on that block, and $T\le D\le S^{|M|}$. There is no ineffectively quantified analytic constant.

Here are details of the loss from partial windows. Discard the first $Sp^{k_0}$ shifts, $k_0=\lfloor J/2\rfloor$. There are at most $V=pS(J+1)$ remaining cell pieces. Remove guards $g=J+S+2$ at each end, also allowing a truncated last piece. Use $H=p^u,\ u=\lfloor J/16\rfloor$, in the one-dimensional interval Erdős–Turán inequality with coefficients 3 and 3 (**External input**). The cited interval theorem gives coefficients 1 and 3, so the looser pair suffices. Expand/contract a test interval by the orbit error, at cost at most $8b^{-J}$. The preceding completion estimate over all pieces gives the explicit intermediate upper bound
$$
 \frac{Sp^{k_0}+2gV}{N}+8b^{-J}+\frac{3}{H+1}
 +3(1+2u)\left[
 \frac{2T}{p^{\lfloor(k_0-A-u)/2\rfloor}}
 +\frac{VT p^{\lceil(J+B)/2\rceil}(2+2(J+B))}{N}\right].
$$
Indeed $\log p<2$, and the total lengths in the first completion term sum to at most $N$. For the coarser display use $N\ge Sp^J,\ A+2\le J/8,\ B\le J/2,\ S\le J$. The two bracketed terms are bounded by $2Tp^2 p^{-J/8}$ and $4p^2T(J+2)^2p^{-J/4}$ respectively. Summing the remaining terms gives the stated constant. [Montgomery, Theorem 16.3](https://public.websites.umich.edu/hlm/math775/ch16.pdf)

**Finite certificate.** The verifier checks all cells of 56 nonempty binary and 50 nonempty ternary blocks with $0\le K<12,\ 1\le L\le5$. In each cell $w$ it computes an independent residue of the actual prefix at one scale $k=\max(1,v_p(Z_w)+1)$. At $(12,16]$ the tuples $(q,T,A,B)$ are $(2,12,0,1)$ and $(3,3,0,1)$. In both bases $N\ge16p^{1024}$ suffices for interval discrepancy below $1/100$ by the bound above.

## H4. Quantifiers for the intrinsic logarithm

**Paper proof.** The bound permits nonempty moving blocks throughout $S\le\gamma\log N$ for every fixed $0<\gamma<1/16$. Indeed $D\mid{\rm lcm}(1,\ldots,S)$, so the PNT gives $\log D\le(1+o(1))S$ as $S$ grows. The norm bound gives $A\le 2\log_p D+O(\log S+1)$, and $B=O(\log S+1)$. Thus $8(A+2)\le(16\gamma+o(1))\log_p N$, $S\le\gamma\log p\cdot\log_p N$, and $J\sim\log_p N$, verifying the onset uniformly. Since $T\le D$, H3 gives $D_N\le N^{\gamma-1/16+o(1)}$ throughout this range (bounded $S$ also satisfies it). To pass to the intrinsic orbit one must compare with much longer native heads. For $F_K$ retaining all native representatives through $K$, positivity and uniqueness of the representative give
$$
 0\le\log 2-F_K\le c\,b^{-K}/[(b-1)(K+1)] .
$$
At a fixed harmonic $h\ne0$, summing the phase error geometrically for $0\le n<\min(K,N)$ and charging the remaining shifts trivially bounds the normalized Weyl-sum difference by
$$
 \frac{2\pi |h|c}{(b-1)^2 N(K+1)}+\frac{2(N-K)_+}{N}.
$$
In particular at $K=N$ the error is $O_h(N^{-2})$, and any $K/N\to1$ gives an equivalent Weyl criterion. This direct comparison and the preceding growing-block theorem leave a genuine gap between their cutoff ranges. **Open.** Binary and ternary normality, nonnormality and an intrinsic discrepancy bound for log 2.

## Replay

Run `python -B scripts/phase41_log_frontiers_rays_astra.py`. The source-local AST audit excludes true division and infix powers. Ordinary powers use integer or rational bases and checked nonnegative integer exponents, with reciprocals formed explicitly and modular inverses computed by three-argument `pow`. The replay checks the exact identities, cells, endpoint constants, finite prefixes, singleton uncovered-window quotients, modular pole depths and example onsets. [Verifier](../../scripts/phase41_log_frontiers_rays_astra.py)

**Evidence for the depth results.** The rational reduced-depth optimum is a **Paper proof** using the Phase 40 collected-base depth formula and the increment argument above. G5 is a **Paper proof** using Phase 40 E40-3's cyclotomic classification and aligned band formula. The **Finite certificate** checks the exhibited fixed schedules and their local arithmetic. [Phase 40 E40-3](../phase40/w1-joint-log-rays-sonnet.md#e40-3-radix-classification-and-the-zero-depth-barrier)
