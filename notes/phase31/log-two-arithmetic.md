# Rational phase counts for the Taylor series of ln 2

For the offset-two Taylor frontier of $x=\ln 2$, let $\theta_n$ be the fractional part of its scaled rational prefix at shift $n$. For every $\alpha>0$, every $N\ge 16$ and every point $z$ of the circle, the number of $8\le n<N$ with $\|\theta_n-z\|\le n^{-\alpha}$ is $O_\alpha(N/\log N)$, uniformly in $z$. The separate fixed-radius estimate in §3, taking the prefix limit first and then shrinking the radius, proves that every subsequential limiting distribution of the rational phases is atomless. The proof counts pairs along the actual rational recurrence. It needs no transition theorem or digit hypothesis. Narrow neighborhoods of the *moving* neutral interval present a different arithmetic problem.

At exact resolution, each sufficiently late Taylor phase is distinct from every earlier phase. The reduced denominator of $\theta_t-\theta_n$ has natural logarithm at least $(1/(2(1+\log2))-o(1))t$, uniformly in $8\le n<t$. A reset construction in §7 preserves the responsible prime residues for every pair of positions, including pairs in different blocks.

Writing $a_n$ for the integer added by one shift of the frontier, strict upper binary discrepancy $D^+(x;2)<1$ is equivalent to $\limsup_N N^{-1}\sum_{8\le n<N}a_n<1$. Moreover **existence of the ordinary mean of $\theta_n$, at any value**, would give $D^+(x;2)\le 3/4+1/(2e)<0.934$. Existence of an ordinary mean of $a_n$ would itself imply nonnormality. Both existence questions are open.

**Evidence.** The phase counts, moment bounds and reductions below have **Paper proof**. The stated discrepancy implications use the earlier CC-04 and GF-84 bounds. Conclusions for $\ln 2$ subject to an additional arithmetic density or convergence assumption are **Conditional**. The script gives **Finite certificate** evidence at three cutoffs. There is no new unconditional intrinsic digit-frequency or discrepancy bound for BC-09. [Phase 30 Taylor theorem GF-88](../phase30/log-two-innovations.md) · [Sharp binary discrepancy bound](../../NormalityChecker/SharpDiscrepancy.lean) · [Exact computation](../../scripts/phase31_log_two_arithmetic.py)

## 1. The starting state and the two stage conventions

Put $B=2^k\le n<2B,\ A=1/4,\ u=n/B,\ m=m(n)=n-k+2$. Define

$$
 S_m=\sum_{j=1}^m\frac{2^{-j}}j,\qquad
 2^nS_m=P_n+\theta_n,\qquad R_n=2^n(x-S_m),\qquad y_n=\{2^nx\}.
$$

Here $P_n$ is integral, $0\le\theta_n<1$, and $\|t\|$ denotes distance to the nearest integer. At $n=8$, $m=7$, $2^8 S_7=18608/105=177+23/105$. Let $b_n=AB/(m+1)$, and let $\beta_n=b_n$ except at $n=2B-1$, where $\beta_n=0$. At that step $m(n+1)=m(n)$. Exactly,

$$
 a_n=P_{n+1}-2P_n=\lfloor 2\theta_n+\beta_n\rfloor,\quad
 \theta_{n+1}=2\theta_n+\beta_n-a_n,\quad
 R_{n+1}=2R_n-\beta_n,\quad y_n=\{\theta_n+R_n\}.
$$

GF-88 gives $1/8<R_n<4/15$, $a_n\in\{0,1,2\}$ for $n\ge8$. The *fixed-position* next-term crossing is $C_n=\lfloor\theta_n+b_n/2\rfloor$, including when the next shift holds the stage. Away from those holds, $C_n=\mathbf1_{a_n=2}$. On a hold, $a_n=2$ is impossible. The experiment below finds an actual offset-two crossing on the hold at $n=16383$. A word starting at $n$ starts with the digit immediately after shift $n$.

## 2. Signed tail bounds and logarithmic windows

For $i\ge0$ put $M_i=\sum_{j\ge1}j^i2^{-j}$. Shifting the sum by one gives $2M_i=1+\sum_{s=0}^i {i\choose s}M_s$. Hence

$$
 M_i=1+\sum_{s=0}^{i-1}{i\choose s}M_s\quad(i\ge0),\qquad
 (M_0,\ldots,M_6)=(1,2,6,26,150,1082,9366).
$$

The isolated 1 comes from the term $j=1$, also for $i=0$. These integer moments are classical. For $J\ge1$ set $H_J(n)=AB\sum_{i<J}(-1)^i M_i/m^{i+1}$ and $e_J(n)=AB M_J/m^{J+1}$. Finite geometric division inside the absolutely convergent sum gives

$$
 R_n=H_J(n)+(-1)^J\frac{AB}{m^J}
             \sum_{j\ge1}\frac{j^J2^{-j}}{m+j},\qquad
 0<(-1)^J(R_n-H_J(n))< e_J(n).
$$

Thus consecutive orders bracket the residual. Since $m\ge n/2$ at $n\ge8$, $e_J(n)\le 2^{J-1}M_J n^{-J}$. The same signed identity holds at other fixed offsets with $AB=2^{n-m}$ and $m>0$. At offset two $AB$ is an integer. The denominator of $H_J$ divides $m^J$. For an odd $p\mid m$ with $p\nmid M_{J-1}$, it has exactly $Jv_p(m)$ factors of $p$. Indeed the numerator over $m^J$ is $AB\sum_{i<J}(-1)^iM_i m^{J-1-i}$, whose last term is a unit at $p$.

For $L\ge1$ write $F_{n,L}=\sum_{j<L}2^{L-1-j}\beta_{n+j}=2^LR_n-R_{n+L}$. A length-$L$ all-neutral window satisfies exactly

$$
 P_{n+L}-2^LP_n=2^L-1,\qquad
 2^L-1\le 2^L\theta_n+F_{n,L}<2^L .
$$

These are equivalent tests. The weighted ternary sum equalling $2^L-1$ forces its last symbol to be 1 by parity, and dividing off that bit repeats the argument. Held steps are included. Replacing $F_{n,L}$ by $2^LH_J(n)-H_J(n+L)$ moves each rational-phase endpoint by at most $e_J(n)+2^{-L}e_J(n+L)$. In units of the cylinder width $2^{-L}$ the bound is

$$
 E_{n,L}=2^Le_J(n)+e_J(n+L)\le 2^{J-1}M_J(2^L+1)n^{-J}.
$$

If the tests disagree, $\|\theta_{n+L}\|\le E_{n,L}$, since the fractional part of the exact terminal expression is $\theta_{n+L}$. For $L(n)=\lfloor c\log_2 n\rfloor$, $c>0,\ J>c$, there are only $O_{c,J}(N/\log N)$ potentially ambiguous starts among the first $N$ positions. Indeed $n\mapsto n+L(n)$ is injective, its maximum is $N+O(\log N)$, and §3 applies at any exponent smaller than $J-c$ eventually. This also covers bounded fixed $L$. An upper bound on $L(n)$ alone does not ensure endpoint injectivity. A window touching a power of two uses the true stage at both ends. The bound controls the absolute error in a count. A rare word can have fewer occurrences than that error.

## 3. An unconditional count at a fixed phase

**Theorem.** On $[B,2B)$ let $E$ count shifts with $\|\theta_n-z\|\le\epsilon$, for any $z\in\mathbb T$. For any integer $H\ge1$ with $(2^H+1)\epsilon\le1/2$,

$$
 E\le 1+\frac{B}{H+1}+300\,2^H(1+B\epsilon).
$$

**Proof.** If two visits have gap $d\le H$ and both endpoints lie in the block, the entire intervening forcing is interior, even if the second endpoint is its last shift. Put $a=2^d-1$. Iteration and the circle triangle inequality imply

$$
 \|F_{n,d}+az\|\le(2^d+1)\epsilon,\qquad
 F_{t,d}=\frac{B}{4}\sum_{j=0}^{d-1}\frac{2^{d-1-j}}{t-k+3+j}.
$$

For real $B\le t\le2B-1-d$, the denominators are between $B/2$ and $2B$. The decreasing function $F_{t,d}$ therefore has $a/(16B)\le |F'_{t,d}|\le a/B$. Its range has length at most $a$. For $w=(2^d+1)\epsilon\le1/2$ there are at most $a+2$ relevant integers. Each of their $w$-neighborhoods pulls back to an interval containing at most $1+32Bw/a$ lattice points. The number of pairs at lag $d$ is at most $3a+96Bw$. Enumerate consecutive visits. There are at most $B/(H+1)$ gaps exceeding $H$. Sum the short-pair estimates over $1\le d\le H$ and include the first visit. The same upper bound works for every partial block. This proof is uniform in the starting phase.

For $\epsilon=B^{-\alpha}$ take $H=\lfloor\frac12\min(1,\alpha)\log_2 B\rfloor$ on sufficiently late blocks. Geometric summation gives the stated $O_\alpha(N/\log N)$ bound on all prefixes. For a fixed small $\epsilon$, take $H=\lfloor\frac12\log_2(1/\epsilon)\rfloor$, first send $N\to\infty$, then $\epsilon\downarrow0$. The resulting upper concentration bound is $O(1/\log(1/\epsilon)+\sqrt\epsilon)$, uniformly in the center. Open neighborhoods of each point then have arbitrarily small mass in every weak limit. This last two-limit argument is needed to assert atomlessness. The shrinking-radius count alone would not imply it.

The proportion of ordered pairs with $\|\theta_i-\theta_j\|\le N^{-\alpha}$, $8\le i,j<N$, is also $O_\alpha(1/\log N)$: condition on $i$ and use the uniform bound. This measures collisions of **real rational phases at the indicated resolution**. Binary innovation words can agree at quite different phases. In particular the all-neutral model of §7 obeys the theorem.

The order $N/\log N$ cannot be improved uniformly over real initial states for the same forcing. To see this, prescribe a second doubling orbit $y'_n=\{2^n x'\}$. At a selected $n$ specify its first $l=\lceil\alpha\log_2 n\rceil+1$ binary digits to match those of $\{z+R_n\}$, place a zero in the next digit, then take the next selected index to be $n+l+1$. These disjoint prescriptions define one infinite expansion. At every selected start the projected state $\theta'_n=\{y'_n-R_n\}$ is within $2^{-l}$ of $z$ and follows the exact Taylor forcing. Every gap before $N$ is at most $\lceil\alpha\log_2 N\rceil+2$, giving $\gg_\alpha N/\log N$ visits. This sharpness example chooses a new initial state. It gives no lower count for the rational Taylor start $23/105$.

## 4. The signed mean and the rational phase mass

Write $d_n=\lfloor2y_n\rfloor$ and $c_n=\lfloor2^n x\rfloor-P_n=\mathbf1_{y_n<R_n}$. Since $R_n<1/2$, $c_n=1$ implies $d_n=0$. Expansion of $a_n=d_n+2c_n-c_{n+1}$ now gives, on **every** interval $I=[s,t)\subset[8,\infty)$,

$$
 \sum_I(1-a_n)=V(I)+c_t-c_s,\qquad
 V(I)=\#\{n\in I:R_n\le y_n<1/2\}.
$$

The integer on the left is the number of raw zeros minus the number of raw twos. In particular $\sum_I a_n\le |I|+1$ unconditionally. It is also computable from rational phases alone:

$$
 \sum_I a_n=\sum_I\theta_n+\sum_I\beta_n+\theta_s-\theta_t .
$$

**Comparison with zero runs.** A visit counted by $V$ begins with 01 or 001, because $y_n>1/8$. There are at most two such starts per zero run. Every 01 is counted except possibly at dyadic block heads where $R_n>1/4$. The GF-88 bound $R_n<AB/(m+1)$ makes the total size of these heads $O((\log N)^2)$. Writing $\chi_N$ for the true number of adjacent digit changes up to $N$, endpoint choices affecting $O(1)$ terms, we obtain

$$
 \frac{\chi_N}{2}-O((\log N)^2)\ \le\ V([8,N))\ \le\ \chi_N+O(1).
$$

In the lower bound one can charge just $O(\log N)$ *exceptional 01 starts*. Indeed at such a start in a $2^k$-block, $1/4\le y_n<1/4+O(k\,2^{-k})$, hence $y_{n+2}=4y_n-1=O(k\,2^{-k})$. At least $k-O(\log k)$ consecutive zeros follow the 01. The exceptional head has length at most $k$, so it contains at most two such starts for sufficiently large $k$. This refinement does not give a positive deficit on every block.

Let $s_* = 1-\limsup_N N^{-1}\sum_{8\le n<N}a_n$, and let $p,z_0,q,t$ denote respectively the lower frequencies of nonneutral symbols, raw zeros, fixed-position crossings, and true transitions. The identities give $t/2\le s_*\le t$ and $s_*\le p$. Thus $s_*>0$ is **equivalent** to $D^+(x;2)<1$ by CC-04. It suffices that $s_*\ge10^{-4}$ for $D^+\le0.9999$, since $D^+\le\max(2/3,1-t)$. This equivalence uses the Taylor tail range. The ternary alphabet alone allows exact cancellation of zeros against twos.

The GF-88 transfers give the same milestone from $p\ge10^{-4}$, or $q\ge1/20000$, since exits lie in distinct zero runs and $t\ge2q$. Any $z_0>0$ suffices for strict discrepancy. Also $a_n=0$ implies $\theta_n<1/2$, while $\theta_n\le1/2$ implies $y_n\in[1/8,23/30]$. Consequently positive lower frequency $b$ of $\theta_n\le1/2$ is **equivalent** to strict discrepancy: one direction follows from the GF-84 separated-mark bound $D^+\le1-\min(1/8,b)$, the other from GF-88's raw-zero lower bound $\chi_N/2-O(1)$. For a simple one-sided test, the phase mass before $1/2$ is at least $1-2\overline\theta_N$ by Markov, where $\overline\theta_N$ averages the first $N$ shifts with the initial bounded omission understood. This is the optimal bound from a single mean and support $[0,1]$ alone. The inherited $\gg\log N$ count for raw zeros uses the earlier transition estimate. The fixed-phase estimate of §3 uses none of it. [GF-84](../../NormalityChecker/ConvergenceDynamics.lean) · [GF-88 counts](../phase30/log-two-innovations.md) · [Formal transition lower bound](../../NormalityChecker/LogTwoTransitions.lean)

### If the rational phase mean converges

Inside a block $b_n=A/u+O(k/B)$ uniformly. Omitting the one held forcing costs $O(1)$ per block. Summing or integrating $1/u$ on complete and partial blocks gives, uniformly for integers $N=vB,\ 1\le v\le2$,

$$
 \frac1N\sum_{8\le n<N}\beta_n=A\frac{\log(2v)}v+O((\log N)^2/N).
$$

Suppose $\overline\theta_N\to b$. On $[B,(1+h)B)$ for each fixed $0<h<1$, its local mean also tends to $b$ by subtraction of prefixes. The signed deficit on this interval is at least $-1$. The telescope gives $b+A\log(1+h)/h\le1$. Let $h\downarrow0$ to get $b\le1-A$. Since $\max_{1\le v\le2}\log(2v)/v=2/e$, we have

$$
 s_*\ge1-b-2A/e\ge A(1-2/e),\qquad
 D^+(x;2)\le 1-A(1-2/e).
$$

For offset two the latter bound is $3/4+1/(2e)$. A one-sided bound $\limsup\overline\theta_N\le T$ on its own gives $s_*\ge1-T-2A/e$, including when the phase mean oscillates. Even $T<1-A\log 2$ forces strict discrepancy: use the deficit at $B$, retain its $V$ visits up to any $B\le N<2B$, and divide by $N$ to get $s_*\ge(1-T-A\log 2)/2$.

**A tolerance for nonconvergence.** Unconditionally, the mean raw innovation minus the mean rational phase has all-prefix oscillation exactly $\Delta=A(2/e-\log2)$, by the forcing sum and the bounded endpoint term. For $\omega=\limsup\overline\theta_N-\liminf\overline\theta_N$ one has $s_*\ge(\Delta-\omega)_+/2$, where the positive part is $\max(0,\Delta-\omega)$. Indeed put $b=B\le N<2B$ and $a=\lfloor eB/4\rfloor$ in the previous block. At $a$ the forcing mean approaches its maximum, and at $b$ its minimum. The telescopes give

$$
 \overline\theta_b-\overline\theta_a
 =\Delta+\frac{V([8,a))}{a}-\frac{V([8,b))}{b}+o(1)
 \ \ge\ \Delta-\frac{V([8,N))}{b}+o(1).
$$

Thus controlling just the indicated phase-mean differences at dyadic scales suffices. For instance $\omega\le\Delta-1/5000$ would meet the prescribed $0.9999$ milestone. No convergence assumption entered the forcing calculation.

### If the raw mean or the crossing frequency converges

GF-88 predicts the all-prefix crossing proportion $A\log(2v)/(2v)+o(1)$ **conditional on binary normality**, uniformly over $N=vB$. Its lower and upper limits would be $A\log2/2$ and $A/e$. Under the same hypothesis the rational phase is uniformly distributed, so the raw mean would likewise follow $1/2+A\log(2v)/v+o(1)$. Accordingly neither raw-mean convergence nor crossing convergence is compatible with normality.

There is a quantitative bound for **raw-mean convergence**, independent of its proposed value. It gives $D^+(x;2)\ge A/105=1/420$. Indeed, the local proportions of $V$ tend to the same value on the first and last quarters of $[B,2B)$. In the first quarter all visits lie in $[4A/5-\epsilon,1/2)$; in the last quarter they contain all visits to $[4A/7+\epsilon,1/2)$ for sufficiently large $B$, by the uniform $R_n=A/u+O(k/B)$ estimate. The second interval is longer by $8A/35-2\epsilon$. For either fixed test interval a difference of two prefix counts has error at most the sum of their endpoint indices times $D^++o(1)$. Those four indices sum to $6B+O(1)$. Divide by $B$, then let $\epsilon\downarrow0$: $6D^+\ge(8A/35)/4$. The analogous GF-88 lower bound from crossing convergence is $19A/8640$. No actual convergence or deviation from either normal profile has been established.

**Crossing convergence gives $D^+\ge1/840$.** Rewrite the count with a fixed left endpoint. On any interval $I=[s,t)$ the count of raw twos (carry exits) minus the count of carry entries is $c_s-c_t$. An entry occurs precisely for $1/2\le y_n<(1+R_{n+1})/2$: $c_n=0$ there, the next digit is one and $y_{n+1}=2y_n-1<R_{n+1}$. Conversely a zero digit with $c_n=0$ cannot enter since $2y_n\ge2R_n\ge R_{n+1}$. Thus the fixed-position crossing count on $I$ is the count in this one-ended moving interval, up to one endpoint carry and at most the number of held steps. On the first quarter its length is at least $2A/5-\epsilon$ for large $B$; on the last it is at most $2A/7+\epsilon$, apart from the hold. If the crossing proportion converges, its local means on these two windows agree in the limit. The same four-prefix estimate gives $6D^+\ge(4A/35)/4$, or $D^+\ge A/210$. This strengthens GF-88's two-moving-endpoint bound at offset two.

**Consequences for individual words.** If the crossing density and both word frequencies $f_{1000},f_{1001}$ exist, then $f_{1001}=0$. If the mean innovation and both $f_{01},f_{001}$ exist, then $f_{001}=0$. In the first case a limiting empirical digit measure, if it exists, has discrepancy at least $1/16$; in the second at least $1/8$.

To prove the statements, compare the first and last fractions $h$ of each block, $0<h<1/2$ fixed. Existence of a prefix frequency gives that frequency on both windows, by subtracting prefixes. As $h\downarrow0$, the early entry interval tends to $[1/2,5/8)$ (1000 or 1001), the late interval to $[1/2,9/16)$ (1000). The early $V$-interval tends to $[1/4,1/2)$ (01), the late one to $[1/8,1/2)$ (001 or 01). Every moving test differs from its limiting interval only within $O(h)+o_k(1)$ of its moving endpoint, with the single held index discarded where needed.

All these endpoint errors are negligible in the iterated limit, even without assuming a limiting digit measure. For every nonzero dyadic endpoint $z$ here, $\delta_z=\inf_{j\ge1}\|(2^j-1)z\|>0$: only finitely many doubled values occur and none returns to $z$. Two visits within $\epsilon$ of $z$ at a gap $j\le H$ are impossible if $(2^H+1)\epsilon<\delta_z$. Hence the local proportions in such neighborhoods are at most $1/(H+1)+O(1/|I|)$ on **every** long interval $I$. For each $H$ take $h$ sufficiently small, then take $k\to\infty$, finally $H\to\infty$. Equating the two window limits proves the word claims. This argument specifically uses the nonperiodic dyadic endpoints; it would fail at the integer.

One may also replace the exact two residual endpoints in $C_n=\mathbf1_{[R_n^{(3)},R_n^{(2)})}(y_n)$ by their clock limits $[A/(2u),A/u)$, at an unconditional total cost $O(N/\log N)$ on a prefix. Here $R_n^{(r)}$ denotes the error at offset $r$ and $R_n^{(3)}=R_n-b_n/2$. An endpoint error implies $\|\theta_n^{(r)}\|=O(k/B)$. The §3 proof applies at offsets 2 and 3, with the derivative bounds multiplied by constants depending on the offset and $B$ sufficiently large. Since $k/B\ll B^{-1/2}$, summation gives the claim. This controls replacement errors even for a nonnormal orbit. It leaves the mass of the interior of the moving interval undetermined.

## 5. Paired Taylor orbits

**Short-gap exclusion at the scale of the forcing difference.** Fix $1\le d\le B/4$, and consider $B\le n<n+d<2B$. Put $\Delta_n=\theta_{n+d}-\theta_n\bmod1$. Any two visits with $\|\Delta_n\|\le d/(64B)$ in this range have gap $t$ satisfying $2^t>B/(4d)$. Consequently there are at most $1+B/(1+\lfloor\log_2(B/(4d))\rfloor)$ such visits per block. For fixed $d$ the all-prefix count on same-block pairs is $O_d(N/\log N)$.

Indeed on interior paired steps,

$$
 \Delta_{n+1}=2\Delta_n+\gamma_n\bmod1,\qquad
 \gamma_n=-\frac{ABd}{(m+1)(m+d+1)},\qquad
 \frac{d}{16B}\le |\gamma_n|\le\frac dB .
$$

If $2^t\le B/(4d)$, the sum of the ensuing $t$ successive forcings with doubling weights has one sign, absolute value at least $(2^t-1)d/(16B)$, and absolute value at most $1/4$. Its circle distance therefore exceeds $(2^t+1)d/(64B)$, contradicting the two assumed visits. For fixed $d$, allowing the $O(d\log N)$ boundary-straddling pairs before $N$ does not change the stated order. Near agreement of rational phases on a finer scale than their slowly varying lag is thus genuinely restricted. Equality of parity words does not require such precise agreement.

**Odd primes in the paired denominator.** Let $m'=m(n+d)$. For odd primes $m'/2<p\le m$ with $p\le m'$, only the $j=p$ term has a pole in either Taylor sum. In $p(\theta_{n+d}-\theta_n)\bmod p$ it contributes $2^{n-p}(2^d-1)$. For newly entered $m<p\le m'$ in the same band the residue is $2^{n+d-p}$. Thus every such prime persists at full order one except the shared primes dividing $2^d-1$. The formula applies across held stages as well, using the actual $m'$. It is a statement about the reduced **difference**, stronger than checking its two denominators separately. For $1\le d=o(n)$, the prime number theorem gives a product of protected primes with natural logarithm at least $n/2-o(n)$: start with primes in $(m'/2,m]$ and lose at most $\log(2^d-1)$. PNT is **External input** for this asymptotic; the residue formula is elementary.

**All-lag denominator bound for the prescribed Taylor trajectory.** Write $t=n+d$. Uniformly over every $8\le n<t$,

$$
 \log\operatorname{den}(\theta_t-\theta_n)\ \ge\
 \left(\frac1{2(1+\log 2)}-o(1)\right)t .
$$

Indeed the top band $(m'/2,m']$ has prime log mass $t/2+o(t)$. All losses there divide $2^d-1$, costing at most $d\log 2$. Independently, every prime in $(\max(m,m'/2),m']$ survives, a log mass $\min(d,t/2)+o(t)$. The PNT errors in these two estimates are uniform, since the endpoints in the top band are comparable to $t$ and $m(j)=j+O(\log t)$ for $j\le t$. Take the larger of $t/2-d\log 2$ and $\min(d,t/2)$. Their minimum over $0\le d\le t$ occurs at $d=t/(2(1+\log2))$. In particular all sufficiently late rational phases are distinct from **every** earlier phase. On $T$ consecutive starts beginning at 8, the ordered collision probability for **exact phase equality** is $1/T+O(1/T^2)$, since only finitely many off-diagonal pairs can survive. This all-lag law uses the actual unreset common Taylor sums and does not follow from the inherited digit-transition bound.

In the same band an order-$J$ threshold $H_J(n)$ has no poles away from the divisors of $m$. For $H_J(n)-2^{-L}H_J(n+L)$ exclude also the divisors of $m(n+L)$. For $L=O(\log n)$ these exclusions cost $O(\log n)$ in the logarithm of the prime product. Thus adding this rational threshold to $\theta_n$ retains exponentially much odd denominator. Large reduced denominator permits a fractional numerator as small as one. Neither this pole calculation nor the Frobenius quiet-band tests compare the Archimedean numerator with a fixed positive fraction of its modulus. Overlapping all-neutral prefix equalities simply concatenate on their union. The all-neutral example in §7 realizes those simultaneous equalities on arbitrarily long intervals while retaining all newly entered odd poles.

## 6. What collisions of binary words would buy

Use the rational bit $h_n=a_n\bmod2=P_{n+1}\bmod2$, and $W_{n,L}=h_n\cdots h_{n+L-1}$. Here $h_n=1$ means neutral. On a finite sample of $T$ consecutive starts, including the required lookahead, let $c_w$ count word $w$ and $S_e=\sum_n(-1)^{e\cdot W_{n,L}}$ for $e\in\{0,1\}^L$. Count ordered pairs **with** the diagonal. Orthogonality gives exactly

$$
 Q_{T,L}=\frac{\sum_w c_w^2}{T^2},\qquad
 2^LQ_{T,L}=1+\frac{1}{T^2}\sum_{e\ne0}S_e^2 .
$$

Equivalently the numerator of $Q$ is $T+2\sum_{d=1}^{T-1}\#\{n:W_{n,L}=W_{n+d,L}\}$, with both starts in the sample. For same-block starts, their $j$-th bits (index $1\le j\le L$) agree exactly when $\lfloor2^j\theta_n+F_{n,j}\rfloor$ and $\lfloor2^j\theta_{n+d}+F_{n+d,j}\rfloor$ have equal parity. This gives the joint arithmetic test also on overlapping windows. Equality of the entire weighted integer difference is required only for the all-neutral certificate in §2. Reducing a weighted **ternary** block sum to ordinary binary digits in general misses the internal carries.

**One fixed length suffices for one partial result.** If $\limsup_{T\to\infty}Q_{T,L}\le q<1$ for some fixed $L$, all-neutral words occupy at most a $\sqrt q$ proportion in the limit superior. Each remaining word uses a nonneutral site and each such site covers at most $L$ starts. Hence $p\ge(1-\sqrt q)/L>0$, accounting for the last $L-1$ sites. A tighter bound replaces $\sqrt q$ by $[1+\sqrt{(2^L-1)(2^Lq-1)}]/2^L$: for neutral-word mass $w$, Cauchy gives $Q\ge w^2+(1-w)^2/(2^L-1)$. This last bound on a single atom is sharp for a probability vector with the given collision bound.

**Entropy rate.** For fixed $L$, $H(W)\ge-\log Q$ (natural units). GF-88 bounds the conditional entropy of $W$ given a true $L$-digit word by $\log(1+L(L+1)/2)+o_{T\to\infty;L}(1)$ on this schedule, using the deterministic clock spacing. Thus if $\limsup_T Q_{T,L}\le\exp(-\kappa L+o(L))$ along unbounded fixed lengths $L$, every subsequential stationary true digit law has entropy rate at least $\kappa$. In detail, along any convergent subsequence of empirical digit laws the length-$L$ entropies converge for each fixed $L$, and stationarity follows by endpoint cancellation. The word entropy bound holds there at each selected $L$. Stationary subadditivity gives existence of its normalized entropy limit, also along those lengths. Since one starting bit and the subsequent change indicators determine the true word, $h_{\rm rate}\le H_{\rm bin}(\tau)$ for the transition mass $\tau$, where $H_{\rm bin}(t)=-t\log t-(1-t)\log(1-t)$ with the continuous endpoint convention. Taking a subsequence realizing the lower transition density yields $t\ge H_{\rm bin}^{-1}(\kappa)$, using the inverse on $[0,1/2]$. At $\kappa=\log2$ every subsequential law is the fair Bernoulli measure, giving binary normality. The collision bounds required of the actual infinite Taylor path remain **Open**. [GF-88 entropy comparison](../phase30/log-two-innovations.md) · [Finite Walsh identity, GF-83](../../NormalityChecker/ConstraintSynthesis.lean)

The diagonal gives $Q_{T,L}\ge1/T$. A few fixed lags, a small nonzero Walsh coefficient, or a joint limit with $L$ increasing before $T$ do not give the preceding hypotheses. Grouping by shared primes supplies §5's divisibility, and grouping by lag supplies its real near-coincidence bound. Neither controls the full shift-averaged count of equal *words*.

## 7. Global run coverage and the remaining reset models

The GF-81 sufficient product test sums clipped logarithms of $1/(2\|y_s\|)$ over the anchors of a partition. If $M$ offset-two nonneutral marks occur and there are $j$ partition cells in a prefix of length $N$, GF-88 bounds that sum by $N-M+3j+O(1)$. It also gives $M\ge (T-U_{T,L})/L-O(L)$ for $U_{T,L}$ all-neutral windows on $T$ starts. The new window estimate allows $U$ to be computed with order $J>c$ at $L=\lfloor c\log_2 n\rfloor$, with only $O(N/\log N)$ total fringe uncertainty. Even a uniform saving in the *fraction* of nonneutral windows at logarithmic length yields only order $N/\log N$ marks by charging $L$ times per mark. A fixed length or a new estimate on overlaps is needed for a linear lower bound. [GF-81 product](../phase29/classical-targeted-frontiers.md#33-the-global-product-criterion-on-a-fixed-orbit) · [GF-88 coverage argument](../phase30/log-two-innovations.md)

There is an explicit description of the rational-phase law **on any subsequence with vanishing transition density**. Take $N_i=v_i2^{k_i}\to\infty$, $v_i\to v\in[1,2]$. For every fixed word length $j$, at most $j\chi_{N_i}+O(j)$ starts encounter a transition in that word. On the others $\|y_n\|\le2^{-j}$. Thus $y_n\to0$ in empirical probability on the circle along these prefixes. From the exact conjugacy $\theta_n=\{y_n-R_n\}$, it follows that the rational phases have the same weak limit as $1-A/u$: first take $i\to\infty$, then $j\to\infty$. The full and partial block Riemann sums give, for every continuous circle test $f$, the unique limit at that clock endpoint,

$$
 \frac1v\left[\int_1^2 f(1-A/u)\,du+\int_1^v f(1-A/u)\,du\right].
$$

This probability is atomless, supported on $[3/4,7/8]$, with mean $1-A\log(2v)/v$. In particular the fixed-phase count in §3 and the lag spacing in §5 leave room for total intrinsic concentration. Conversely, if along some subsequence the proportion of $\theta_n$ outside $[3/4,7/8]$ tends to zero, every further weak limit of the true phases is supported on $\|y\|\le1/8$ by $R_n=A/u+o(1)$. Such an invariant doubling measure is $\delta_0$: each nonzero point in that arc doubles in norm until it leaves, while an invariant measure supported there gives full measure to points staying there forever. This forces vanishing transition frequency on the subsequence (the transition test is separated from the circle origin). In the forward direction the displayed limiting rational law has no mass at the endpoints. We thereby get another exact test: positive lower mass **outside the fixed reset band** $[3/4,7/8]$ is equivalent to strict upper binary discrepancy below one.

The real initial condition $\theta_s=1-R_s$ follows the same exact Taylor forcing forever with $a_n=1$, including across held steps. GF-88 constructs rational alternatives by translating the actual starting rational state by a multiple of $1/Q$, for $Q$ the odd part of ${\rm lcm}(1,\ldots,m(s))$, to put its projected real phase in $[0,1/Q)$. Doubling hides nonneutral steps for $j$ with $2^j/Q<1/16$; the subsequent forcing and the poles at newly activated primes are identical. With the PNT estimate for $Q$, successive local rational resets can cover blocks $[s,\lfloor\rho s\rfloor)$ for $1<\rho<1+1/\log2$. These are concatenated local states. GF-81's multi-block product is a constraint on one common orbit. The reset laws above identify an arithmetic distribution whose exclusion would defeat the concentrated subsequences. For the prescribed Taylor state that exclusion, a fixed-length collision deficit, or a linear count for $V$ is still missing. Higher moment precision and fresh-prime poles alone exclude none of these geometric resets. [Original challenge and countermodels](../phase29/challenge-packets/02-ln2-global-coupling.md)

**Resets preserving all the paired top-band residues.** For every $1<\rho<1+1/(2\log2)$ restrict the modulus at each start $s$ to the odd part of $\mathrm{lcm}(1,\ldots,\lfloor m(s)/2\rfloor)$. Its natural logarithm is $(1/2+o(1))s$ by PNT. Translate by $-\lfloor Qy_s\rfloor/Q$ and follow the exact forcing until the next reset. The new projected phase begins in $[0,1/Q)$ and stays below $1/16$ for the whole block for all sufficiently large $s$, by the strict inequality on $\rho$. All its local innovation steps are neutral. For a tested pair $n<t$, neither perturbation has any denominator prime $p>m(t)/2$: the start of either relevant reset block is at most $t$ and stages are nondecreasing. Thus the perturbation of the **difference** is $p$-integral for every prime in $(m(t)/2,m(t)]$. This preserves §5's entire residue formula, even when the two shifts are separated by arbitrarily many resets. In particular these paths also satisfy the all-lag exponential denominator bound and eventual exact-phase distinctness.

These concatenated local orbits have $O(\log N)$ possible failures of the forced recurrence at the joins. The new identities exclude late exact collisions of the rational phases. The countermodel shows that they still permit almost complete neutral-word coverage.

## 8. Finite certificates at the prescribed state

Run **python3 -B scripts/phase31_log_two_arithmetic.py** from the repository root. All starts are $8\le n<N$, $T=N-8$. Windows have exact lookahead beyond the cutoff. Shift and crossing counts use an integer state over a common lcm, with direct polynomial checks at powers of two. Independently, an outward sum for $2\,\mathrm{atanh}(1/3)$ encloses every true orbit phase used in the checks. The two near-integer columns count circle distance at most $1/B$, with the local block's $B$ at each start. The printed derived quantities use outward rational intervals.

| $N$ | Raw 0, 1, 2 | Crossings | $V$ | $\theta_n\le1/2$ | Mean phase in millionths | Near integer, rational / true |
|---:|---|---:|---:|---:|---|---|
| 1024 | 419, 507, 90 | 90 | 328 | 496 | [501237,501238] | 17 / 13 |
| 4096 | 1731, 1983, 374 | 374 | 1357 | 2075 | [493800,493801] | 17 / 16 |
| 16384 | 6739, 8225, 1412 | 1413 | 5326 | 8108 | [501082,501083] | 22 / 20 |

For $L=4,8,12$, the following are **ordered collision numerators** $T^2Q$.

| $N$ | $L=4$ | $L=8$ | $L=12$ |
|---:|---:|---:|---:|
| 1024 | 65122 | 4982 | 1202 |
| 4096 | 1051292 | 69388 | 8018 |
| 16384 | 16769678 | 1063632 | 81122 |

At $N=16384,L=8$, the 255 nonconstant Walsh squares sum to $4116416/T^2$ after normalization. The largest absolute coefficient has numerator $-336$ at mask 67. Shannon entropy is in $[8179,8182]/1024$ bits and collision entropy in $[8168,8171]/1024$ bits. There are 67 all-neutral words and 61, 62, 45 matching pairs at lags 1, 7, 31. For $L(n)=\lfloor\log_2 n\rfloor$, the all-neutral counts are 8, 10, 11 across the three cutoffs. Fourth-order thresholds have one potential fringe start and zero disagreements with the exact block test at each cutoff.

At the final cutoff the within-block near-coincidence counts of §5 are 1, 2, 10 at lags 1, 7, 31 after enforcing $4d\le B$. For a cutoff inside a block the second phase can use the stated lookahead past the final sampled start; the count is over first indices. The script checks respectively 1023, 1028, 1035 paired odd-prime residues at dyadic starts, plus 6685 residue checks across short and long lags ending at 8192 and 16383. All 16376 sampled rational phases are distinct. On $B=8192$, cumulative crossing counts up to $vB$ for $v=1,5/4,3/2,7/4,2$ are $738,948,1135,1293,1413$, with $vB-8$ sampled starts. Replacing the exact crossing band by its clock limit changes 4, 4, 8 individual decisions across the three cutoffs.

The two reset blocks $[256,384),[384,576)$ have 320 neutral local steps with one certified nonzero jump at the join. Each block's last outgoing step is tested before any new reset is applied. There are 10998 checks that every previous perturbation is integral at a current top-band prime, plus direct paired-residue checks across the join. The default run and non-dyadic cutoffs 257 and 1031 passed on Hail. These finite observations give neither an all-prefix innovation energy bound nor an asymptotic crossing frequency.
