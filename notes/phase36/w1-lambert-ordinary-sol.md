# Ordinary Lambert series: carry budgets at mesoscopic source separations

Phase 36, Wave I, Track B. Baseline `4f395ec6d521132d9c0a890c9ed2c083138691c0`.

**Paper proof.** For $E(Q)=\sum_{n\ge1}(Q^n-1)^{-1}$ the upper binary discrepancy at $Q=4$ satisfies

~~~math
D^+(E(4);2)\le 1-\frac{5\cdot 10776}{10^6}-\frac{8191}{524288}
<0.9305.
~~~

Both transition words have lower binary frequency at least $10776/10^6$. If $f_1(N)$ is the fraction of ones in the first $N$ binary digits of $E(4)$, then

~~~math
\frac{10776}{10^6}\le\liminf_N f_1(N)
\le\limsup_N f_1(N)\le\frac C2-10^{-61},
\qquad 1.339103\le C\le1.339116 .
~~~

Here $C$ is the mean binary popcount of the divisor count. The strict upper bound uses an explicit evaluation of the earlier many-source estimate. The new arithmetic results are quantitative long-window concentration and finite-window carry recovery, and a proof that source-disjoint bundles of submesoscopic diameter have zero asymptotic carry budget at every stretch. Simple normality of $E(2)$ and $E(4)$ and positive lower finite-state dimension remain **Open**. The companion script gives **Finite certificates** for the rational constants and the prefix measurements. [Phase 35 baseline](../phase35/lambert-aggregation.md) · [Exact script](../../scripts/phase36_lambert_ordinary_sol.py)

## 1. Exact diagnostics and the carry threshold

Let $k\ge1$ be fixed, so $Q=2^k$. Source $n$ contributes a unit at column $kn-b$ for each set bit $b$ of $\tau(n)$. Here $\tau(n)$ counts positive divisors. Write $R_j$ for raw multiplicity, $d_j$ for the canonical binary digit, and

~~~math
c_j=\left\lfloor\sum_{i\ge1}2^{-i}R_{j+i}\right\rfloor,\qquad
c_j^{(W)}=\left\lfloor\sum_{i=1}^{W}2^{-i}R_{j+i}\right\rfloor.
~~~

Columns increase to the right. Write $\mathbb E_N$ and $\mathbb P_N$ for uniform averaging over $0\le j<N$. Every single column has $R_j=O_k(\log(j+2))$. The incoming and outgoing carries obey $R_j+c_j=d_j+2c_{j-1}$, so $f_1(N)=C/k-\mathbb E_N c_j+o(1)$. The endpoint error is $O_k(\log^2(N+2)/N)$ plus the error of the source-popcount average. In particular the required carry per binary column is $C/k-1/2$. This is in $[0.1695515,0.169558]$ at $k=2$ and in $[0.839103,0.839116]$ at $k=1$. [Carry boundaries](../phase31/reviews/ordinary-e4.md#the-value-the-columns-and-the-entire-tail) · [Popcount mean](../phase24/dense-digit-mass-and-lambert.md)

**Finite certificate.** The script sieves the divisor count and squarefull part, constructs exact raw columns, and brackets the completed prefix independently from the unexpanded coefficients in base $2^k$. For the first $M$ coefficients the omitted tail scaled by $2^{kM}$ lies between $0$ and $M+2$, since $\tau(M+i)\le M+i$. The two integer carry boundaries collapse before the tested precision. To verify that the raw columns there are complete, use $kn-\lfloor\log_2 n\rfloor$ as a lower bound for any column from source $n$. Recover the true binary carries from the certified digits and raw recurrence. A separate binary recurrence verifies each tested truncated carry against its true terminal carry. The isolated profiles use terminal boundaries $0$ and the true carry of the entire stream in a guard region. Their outgoing carries agree throughout the reported prefix. Every calculation uses integers or rational numbers.

For $10^4,10^5,5\cdot10^5$ sources of $E(4)$ the respective one counts are $9933/20000$, $98910/200000$, and $493041/10^6$. The carry means are $3435/20000$, $34953/200000$, and $176415/10^6$. For $E(2)$ the corresponding one counts are $5061/10000$, $50921/100000$, and $251847/500000$, with carry means $8308/10000$, $82942/100000$, and $417611/500000$. The largest $k=3,4$ measurements have $603975/1500000$ and $650564/2000000$ ones, with $65479$ and $18890$ total carries.

At $N=10^6$ for $E(4)$ the raw counts at multiplicities $0,1,2,3$ are $444054,444100,110183,1663$. They give $111846$ immediate carries. The exact recurrence decomposition

~~~math
c_{j-1}=\left\lfloor R_j/2\right\rfloor+
        \left\lfloor c_j/2\right\rfloor+
        (R_j\bmod2)(c_j\bmod2)
~~~

gives $62$ higher-layer and $64507$ odd/odd carries. The Phase 35 odd-run rule certifies $64525$ additional carries beyond the immediate count. It is another lower bound for the same propagation and the two charges cannot be added. At $N=500000$ for $E(2)$ the immediate and odd-run charges are $210082$ and $175009$ against $417611$ true carries. Carries at widths $1,2,3,4,6,8,12,16$ are $111846,154498,168734,173688,176097,176382,176415,176415$ for the million-bit $E(4)$ prefix and $210082,312823,363547,389532,410030,415589,417464,417606$ for the stated $E(2)$ prefix.

At those cutoffs the squarefree sources alone supply $20688$ isolated carries for $E(4)$ and $64122$ for $E(2)$. The separately isolated parts $4,8,9,16,25,27,36,64,72$ supply zero at both cutoffs. The pooled remaining parts supply $4345$ and $12178$. Most carry mass therefore requires interactions between the reported profile classes in these prefixes. The script also counts each profile's raw collision participants. The squarefull part of $12$ is $4$. The script reports $v_3(n)=1$ within part $4$ separately in its source census. There are $107644$ gap-one links among the $113509$ successive same-column source links at $k=2$ and $165609$ among $263084$ at $k=1$. The mesoscopic result below shows that this predominance of fixed source gaps disappears in the asymptotic mean. The prefix signs relative to the threshold are finite observations.

## 2. Submesoscopic bundles have a vanishing carry budget

**Paper proof.** Let $M=\lfloor N/k\rfloor$, let $D=D(M)$ satisfy $D=o(\sqrt{\log\log M})$, and consider any source-disjoint packing of sources $n\le M$ into finite bundles with source diameter at most $D$. Denote the true carries of the isolated bundle sums by $c^B_j$. Uniformly over such packings,

~~~math
\lim_{N\to\infty}\frac1N\sum_{j=0}^{N-1}\sum_B c^B_j=0 .
~~~

For the proof, first fix a raw window width $W$ and an allowed loss $\varepsilon>0$ in raw mass per source. Use the Phase 35 truncation with a fixed prime cutoff $P$, a fixed cap on the exponents at primes through $P$, and $z=M^\beta$ for fixed $\beta>0$. Keep sources with no square factor above $P$, exponents within the cap, and middle hit product at most $M^{1/8}$. The omitted raw mass is at most $\varepsilon M+o(M)$ by the popcount majorant and the middle-product bound. Choose the parameters in that order and then let $M$ grow. With the choices fixed, the retained source marks are bounded and all their bit columns differ from $kn-U(n)$ by a fixed amount, where $U(n)=\omega_{(P,z]}(n)$.

For two retained sources separated by $1\le h\le D$, any pair of their bits within $W$ columns requires $U(n+h)-U(n)$ to lie in an interval of fixed width about $kh$. The GF-106 sieve upper bound, after the negligible total CRT error, is a fixed multiple of the corresponding residue-model probability. The Gaussian inversion there gives uniformly $O((\log\log M)^{-1/2})$ per atom. Hence the number of retained pairs of sources at distance at most $D$ that co-occur in some raw window of width $W$ is $O_{P,\beta,W}(MD/\sqrt{\log\log M})+o(M)$. Each such pair appears in at most a bounded number of windows, since the retained source marks have bounded size. Dropped sources are paid for **by raw mass**, so no count of all pairs involving an exceptional pile is needed. The same argument with the GF-106 exponential tilt and its divisor-moment tail bounds links with $h>A\sqrt{\log\log M}$ by a quantity tending to zero when $A\to\infty$ after $N\to\infty$ and then $\varepsilon\to0$. The last assertion concerns successive links at a column or disjoint pairs. Each omitted raw unit touches at most two successive links or one disjoint pair. [GF-106 sieve, inversion and tail](../phase31/reviews/ordinary-e4.md#arithmetic-pair-bound-and-the-published-source) · [Weighted truncation](../phase35/lambert-aggregation.md#1-long-window-concentration-of-actual-raw-arrivals)

Here is the required control of carry propagation. For any cut $j$ and bundle $B$, let $s$ be the number of its distinct sources meeting the next $W$ columns, $x$ the local weighted raw sum, and $t$ its weighted tail beyond $W$. A bundle with $s\ge2$ contributes at most its local raw mass plus $t$. Its local mass is at most $Ws$. Summed over those bundles, $s$ is at most twice the number of retained co-occurring pairs plus twice the number of dropped sources in the windows. Indeed a bundle with $g\ge2$ retained sites has $g\le2\binom g2$. A bundle with at most one retained site and at least two sites altogether has at least half of its sites dropped. Any dropped site in a raw window supplies a dropped bit, and each dropped bit enters at most $W$ windows. Thus the mean of this local multi-source charge tends to zero by the pair estimate and then $\varepsilon\downarrow0$ at fixed $W$.

If $s\le1$, then $x<1$ since the local bits come from at most one source. Fix $r\le W$. For $t\ge2^{-r}$ the carry is at most $(1+2^r)t$. For $t<2^{-r}$ a nonzero carry requires all of the first $r$ bits to be set by the single source, since even a missing bit at distance $r$ gives $x<1-2^{-r}$. Such a cut contributes exactly one, and the number of such cuts charged to any source is at most its popcount, and is zero for popcount $<r$. Over all bundles the mean of the tail $t$ is at most $2^{-W}(C/k+o(1))$, by positivity and the geometric sum of shifted full-stream means. The limsup of the single-source charge tends to zero as $r\to\infty$, by the uniformly bounded second moment of the multiplicative majorant $G(n)=\prod_{p^e\parallel n}s_2(e+1)$. The mean of $G^2$ exists by the squarefull convolution lemma. Take $N\to\infty$ and then $\varepsilon\to0$ at fixed $r,W$, followed by $W\to\infty$ at fixed $r$, and finally $r\to\infty$. This argument also works at $k=1$, since it uses a bound on one source's popcount in place of the total raw column density being less than one. [Squarefull convolution lemma and moment bound](../phase24/dense-digit-mass-and-lambert.md)

GF-136 supplies a positive density of source-disjoint colliding pairs with diameter $O(\sqrt{\log\log M})$. Their carry budget is positive, so the vanishing result is a restriction on the scale of the bundles and is compatible with GF-136. For the numerical floor in Section 1 apply GF-136 with $K=36$, $f(n)=v_2(\tau(n))$, unrestricted sources and Gaussian window parameter $T=10$. The signed no-pair cost per source is $9$. The conditional omitted absolute mean is less than $8.85$ for all sufficiently large $M$, by the $\gamma(11/6)$ refinement in GF-136, where $\gamma=1001/999$. Thus the retained first-moment coefficient can be taken to be $1/120$, strictly below $(1-1/1000)(6/11)(1/60)$. The Gaussian integral is at least $99/100$ by Chebyshev, so the first moment has lower limit at least $a=(99/(100k))^{36}/(120\cdot36!)$. The second moment has upper limit at most

~~~math
b=\frac{1001}{1000}\sum_{t=0}^{36}
    \frac{1}{k^{36+t}(36-t)!(t!)^2}.
~~~

Cauchy–Schwarz gives at least $(a^2/b-o(1))M/2$ successful bases in $(M/2,M]$. One disjoint pair per successful base supplies at least one carry, even if different pairs share columns. Retain just this dyadic half to obtain the carry mean floor $a^2/(2kb)$ per binary column. At $k=2$ it exceeds $10^{-61}$. [GF-136 residual and overlap estimates](../phase34/many-source.md#omitted-corrections-overlaps-and-disjointness)

## 3. Exponential sieve truncation and quantitative recovery

**External input.** Use the weighted prime Mertens estimate and the reciprocal-prime Mertens asymptotic. The other pair estimate used below is the GF-106 square-weight comparison with its CRT errors and uniform local inversion. We sharpen its loss from cutting the modulus product. [Arithmetic comparison](../phase31/reviews/ordinary-e4.md#independent-square-weight-proof-with-a-numerical-constant)

Put $z=M^{1/J}$ with $J$ fixed before $M\to\infty$. For $t>0$ put $B(t)=\sum_{m\ge1}t^m/(m!m)$. For $p\le z$, weighted prime Mertens and partial summation give

~~~math
\sum_{p\le z}\frac{e^{t\log p/\log z}-1}{p}\longrightarrow B(t).
~~~

For each fixed $m\ge1$ the normalized logarithmic moment tends to $1/m$. The series exchange follows from $(\log p/\log z)^m\le\log p/\log z$ and boundedness of the first moment. In the arithmetic mean over $n\le M$, expand the product of $1+(e^{t\log p/\log z}-1)1_{p\mid n}$ for $P<p\le z$. The coefficients are nonnegative. Bounding the proportion of multiples of each squarefree product by its reciprocal bounds this expectation above by the product of its one-prime model means. Therefore the proportion of sources with hit product greater than $M^{1/8}$ has upper limit at most $e^{B(t)-tJ/8}$.

In the square-weight sieve the missing factor is the model probability of product greater than $M^{3/16}$, with independent inclusion probabilities at most $2/p$. Its upper limit is at most $e^{2B(t)-3tJ/16}$, uniformly over retained progressions and over shifts. Removing primes decreases the product moment. The same choice of square-weight support leaves the GF-106 total CRT remainder unchanged. For any fixed $t$ and all sufficiently large fixed $J$, the relative upper factor $S_J$ can thus be taken to be $1/(1-e^{2B(t)-3tJ/16})$ in the limsup.

**Paper proof.** Fix $a,k\ge1$, and let $R_j(a)$ be the raw multiplicities from coefficients $a\tau(n)$. Put $C_a=\lim_M M^{-1}\sum_{n\le M}s_2(a\tau(n))$, so $C_1=C$. This mean exists by finite-prime approximation and the majorant $s_2(a)G(n)$. Write $\rho_a=C_a/k$. For every fixed $\epsilon>0$,

~~~math
\limsup_{N\to\infty}\mathbb P_N
\left(\left|H^{-1}\sum_{i=1}^H R_{j+i}(a)-\rho_a\right|>\epsilon\right)
\ll_{a,k,\epsilon} H^{-1}.
~~~

For each sufficiently large fixed $H$ take $P=H$, $J=H$, and cap the exponents of primes at most $P$ at $\lceil3\log_2 H\rceil$. Retain sources with no larger-prime square factor, exponents within the cap, and middle hit product at most $M^{1/8}$. The raw mass of the square and large-exponent exceptions is $O_{a}(M/H)$, by the multiplicative majorant and its bounded mean after dividing out the tested prime powers. The hit product exception has arithmetic probability exponentially small in $H$ by the exponential test with $t=1$. Its raw mass is $O_a(M/H)$ by Cauchy–Schwarz and the bounded mean of $G(n)^2$.

On the nonexceptional source set, let $F(n)=\sum_{p\le P}v_2(1+v_p(n))$, and let $v(n)$ be the odd part of $a\prod_{p\le P}(1+v_p(n))$, both computed with the capped exponents. A bit $b$ of $v(n)$ has approximate column $kn-U(n)-F(n)-v_2(a)-b$. The true bit is translated left by $Y(n)=\#\{p>z:p\mid n\}$. The approximate offsets and the weight $w(n)=s_2(v(n))$ are periodic on the capped set. Extend the approximate marks with weight zero past the cap. Let $\bar w$ be the period mean. Its difference from $C_a$ is $O_a(1/H)$, by the same bounds on squares and the exponent cap.

Let $Z_L(j)$ count the retained approximate bits in a window of width $L=H+O(\epsilon H)$, possibly translated by a fixed amount. Its mean divided by $L$ differs from $\bar w/k$ by $O_{a,k}(1/H)$ in the limsup of absolute errors. Its second moment divided by $L^2$ is bounded above in the limsup by

~~~math
\frac{\limsup_M M^{-1}\sum_{n\le M}(s_2(a)G(n))^2}{kL}
     + S_J\frac{\bar w^2}{k^2}.
~~~

For the same-source term each ordered pair of its bits appears in at most $L$ windows. For distinct sources fix the two residue classes modulo the mark period, and then fix their two bit labels. All prime moduli of the middle-band sieve are coprime to the period. The fixed offset of each bit changes the argument of the model atom by a bounded amount. As in Phase 35 the one-sided Gaussian sum over each residue of the source separation is $1/(2k)$ times the reciprocal period. The sum of the overlap weights over all column differences is $L^2$. Summing the fixed residues and their bit counts yields the stated term with $\bar w^2$. All constants in the arithmetic remainder may depend on the period and on the maximal offset, since $H$ is fixed before $N\to\infty$. The diagonal moment bound is uniform in $H$. Subtracting the first moment twice gives mean square deviation $O_{a,k}(1/H)$ when $L$ is comparable to $H$.

With $\Delta=\lfloor\epsilon' H\rfloor$ and fixed small $\epsilon'>0$, a retained source with $Y\le\Delta$ is covered by the inner and outer approximate-window tests. The raw mass of sources with $Y>\Delta$ is $O_{a,\epsilon'}(M(1+\log H)^2/H^2)$ in the limsup. Indeed, for distinct primes $p,q>z$ the majorant gives $\sum_{p\mid n}G(n)\ll M/p$ and $\sum_{pq\mid n}G(n)\ll M/(pq)$, by removing exact prime powers. The harmonic sum over $z<p\le M$ is $\log H+o(1)$. Consequently the $\Delta^{-2}$ second-moment bound is valid for the weighted mass. The exceptional approximate mass obeys the same bound because $w(n)\le s_2(a)G(n)$. Comparing with widths $H-2\Delta$ and $H+2\Delta$, choose $\epsilon'$ small enough that the rescaling of the mean costs less than $\epsilon/4$. Markov pays for all omitted mass in these comparisons, and Chebyshev pays for the approximate deviations. End sources outside $n\le M$ affect only $O_{a,k}(\log^2(N+2))$ raw bits in any fixed enlargement of the prefix. This proves the claimed all-prefix order of limits. [Phase 35 periodic-weight argument](../phase35/lambert-aggregation.md#1-long-window-concentration-of-actual-raw-arrivals)

**Consequences when $\rho_a<1$.** The upper prefix probabilities of $0^H$ and $1^H$ in $aE(2^k)$ are $O_{a,k}(1/H)$. For a zero run of length $2H$, if the midpoint carry is zero, the second half has zero raw mass. If it is positive, every outgoing carry in the first half is at least one, so the first half has raw mass at least $H$ minus the midpoint carry. A word of $H$ ones gives this latter raw inequality without a midpoint split. The chance that the boundary carry exceeds $(1-\rho_a)H/2$ is $O_{a,k}(1/H)$ by its mean bound. The new two-sided concentration gives the result. More generally for fixed $\epsilon>0$, a digit window of length $H$ with one-density above $\rho_a+\epsilon$ has upper prefix frequency $O_{a,k,\epsilon}(1/H)$, by raw concentration and the boundary carry alone.

The seam estimate gives

~~~math
\limsup_N \mathbb E_N(c_j-c_j^{(W)})\ll_{a,k} 1/W .
~~~

Indeed let $t$ be the weighted tail past $W$ and $x_j=\{2^jaE(2^k)\}$. If $t<2^{-r}$ then a nonzero floor difference requires $x_j<t$. Use the Phase 35 bound by $t+1_{\{x_j<2^{-r}\}}+1_{\{t\ge2^{-r}\}}$, taking $r=\lfloor W/2\rfloor$. Its latter terms are bounded by the seam probability and Markov, respectively, and the mean of $t$ tends to $2^{-W}\rho_a$. This also specifies the floor convention at an integer phase. Every weak orbit limit puts zero mass at the seam and at each fixed dyadic preimage. By multiplication on the circle, every orbit limit for $E(2^k)$ gives mass zero to rationals with denominator dividing $a$ whenever $C_a<k$. For example $s_2(a)=2$ suffices for $k\ge3$ since $C_a\le s_2(a)C$. Reflection and dyadic rational translations preserve the corresponding conclusion for affine images. At $k=1$, raw concentration still holds, but $\rho_1>1$ and the zero-run and full recovery deductions remain open. [Phase 35 carry and seam argument](../phase35/lambert-aggregation.md#2-zero-run-tails-multiple-one-extensions-and-true-carry-means)

## 4. The discrepancy calculation

**Paper proof.** Return to $a=1,k=2$. Take $J=44$, $P=65536$ and keep sources having no square factor above $P$, no prime exponent at least $24$ through $P$, and middle product at most $M^{1/8}$. The excluded square fraction is at most $1/65536$, and the exponent exclusion costs less than $10^{-6}$. The exponential test in Section 3 with $t=3$ bounds the middle product loss by $264/10^6$. With $t=2$ in the sieve product estimate the upper factor is at most $S=(1-109/10^6)^{-1}$. These constants are certified by positive rational exponential series with a geometric remainder. Put $a_0=1-1/65536-10^{-6}-264/10^6$.

Count least-bit arrivals approximately at $q_0(n)=2n-F(n)-U(n)-4$. A kept source has true column $q_0(n)+4-Y(n)$. The mean of $Y(n)$ over all sources tends to $\mu=\log 44$. For the second factorial moment, only ordered primes $p,q>z$ with $pq\le M$ contribute, since they both divide the source. With $K=512$ use intervals of logarithmic coordinates $(i/K,(i+1)/K]$ for $i\ge\lceil K/44\rceil$. The prime harmonic mass in each interval tends to $\log((i+1)/i)\ge1/(i+1)$. Each ordered pair of intervals with $i+j\ge K$ consists of primes with product greater than $M$. With $r_i=2^{-24}\lfloor 2^{24}/(i+1)\rfloor$, write $V=\sum_{i,j}r_i r_j$ over these interval pairs. Subtracting this mass gives $\limsup_M \mathbb E[Y(Y-1)]\le\mu^2-V$. Thus $\limsup_M\mathbb E(4-Y)^2\le \mu+(4-\mu)^2-V<22494/10000$. The expectation is over all sources, so it can pay the loss on the kept set without conditioning.

At width $G=16$ take weights $w_i=\min(2i-1,\,2(G-i)+1,\,19/2)$ for $1\le i\le G$. Their sum is $L=107$ and their squared sum is $B=1743/2$. A translation by $h$ loses at most $h^2$ weight at either endpoint, by the odd-integer sum. Count only approximate contributions whose true anchors are also inside the test window. The retained first moment is at least $(a_0L-22494/10000)/2$. The upper second moment before this last removal is at most $B/2+SL^2/4$ by the GF-144 comparison with the improved sieve factor. It uses the nonnegative finite autocorrelation of the weights, of total mass $L^2$, and the bounded periodic shift $F(n)$ from the small primes. A negligible number of sources meet the finite prefix ends. Cauchy–Schwarz now gives the lower fraction of occupied raw windows

~~~math
O=\frac{(a_0 L-22494/10000)^2}{2B+SL^2}>0.8311.
~~~

For clarity, the transfer to completed words uses precisely the following union. If a raw window $(j,j+G]$ is occupied but has no completed one, then $c_j>0$ by forward induction from the carry identity. The output-hit starts count the ones plus $\sum_m\min(m,G-1)$ over the completed zero runs of lengths $m$. End corrections are $O(G)$ in this count. Since $\#\{j:c_j>0\}\le\sum_j c_j$, output ones and this carry cost together use at most $(C/2)N+o(N)$. Thus the capped zero-run sum has lower density at least $O-C/2$. Each transition orientation occurs once per completed zero run, so its lower frequency is at least $(O-C/2)/15>10776/10^6$. Equivalently this bounds the lower frequency of ones from below. For each fixed $1\le r\le15$, the last $\min(m,r)$ zero positions and the last one of the following completed one run give at least $(r+1)\min(m,15)/15$ different phases of circle norm at least $2^{-r-1}$. The last one is a `10` phase. Only boundedly many charged starts involve incomplete runs at the endpoints. [GF-144 weight autocorrelation](../phase34/lambert-discrepancy.md#weighted-occupancy-of-the-ordinary-least-bit-arrivals) · [Phase 35 transfer](../phase35/lambert-aggregation.md#3-ordinary-carry-aggregation-and-discrepancy)

Set $c=10776/10^6$ and $d=8191/8192$. A half-open circle arc of length $\ell<1/3$ that contains fourteen consecutive doubling phases has all its points of norm at most $\ell/d$. To see this, lift the phases to an interval of length $\ell$. Their adjacent lift pairs have $2v_i-v_{i+1}$ equal to the same integer, since these integers lie in an interval of length $3\ell<1$. The difference of the first and last lifts gives distance at most $\ell/(2^{13}-1)$ from the first lift to this integer. Without fourteen consecutive members the outside fraction is at least $1/14-o(1)$ by disjoint blocks. Put $g=5c+d/64$. Arcs of length at least $g$ already have excess at most $1-g$. For shorter arcs with a fourteen-phase chain, take the largest $2\le r\le7$ with $\ell<d\,2^{-r-1}$. Such an $r$ exists since $g<d/8$. The marked phases excluded from the arc give a gap of at least $(r+1)c+\ell-o(1)$. For $r<7$ this is bounded below by $(r+1)c+d\,2^{-r-2}-o(1)$, and for $r=7$ by $8c-o(1)$. The minimum of these rational bounds is $g$. The no-chain bound also exceeds $g$. The errors are uniform because only finitely many fixed norm cuts are used. An interval deficit is the excess of its circle complement, with the same half-open endpoint convention. This proves the stated discrepancy estimate. The $0.9$ milestone is **Open**. [GF-118 arc argument](../phase33/ordinary-lambert.md#a-sharper-binary-bound-for-e4)

## 5. Marked constraints and balanced controls

**Paper proof.** For each squarefull part $u$ (including $1$) let $\delta_u$ be its source density. Write $n=ut$ with $t$ squarefree and coprime to $u$. The usual squarefree progression count gives

~~~math
\delta_u=\frac6{\pi^2u}\prod_{p\mid u}\frac p{p+1}.
~~~

For example, one can expand $\mu^2(t)=\sum_{d^2\mid t}\mu(d)$ in the permitted residue classes and pass to the convergent sum of densities, with the absolute tail bounded by $\sum_{d>X}d^{-2}$ after a fixed cutoff $X$. The residue reduction at $p\mid u$ divides the squarefree factor $1-p^{-2}$ by replacing it with $1-p^{-1}$. The odd part of $\tau(n)$ is the fixed odd part of $\tau(u)$, since each prime of $t$ contributes a factor $2$. The two rightmost raw columns of every part-$4$ or part-$9$ source are adjacent, because both odd marks equal $3$. Part $8$ has one bit and part $16$ has two separated by two columns. Thus the native same-source intensity of adjacent marked pairs is at least $(\delta_4+\delta_9)/k=3/(2k\pi^2)$. More generally, for any fixed distance $h$ choose one bit pair of that distance for every profile in a fixed finite collection of eligible parts.

The least-bit anchor process restricted to any fixed part has long-window mean $\delta_u/k$ in every ergodic component of any joint empirical limit. Apply Section 3 with a weight of one on the chosen part and zero elsewhere, approximated by its small-prime exponent test. The weighted displacement and discarded-intensity proofs use the constant majorant $1$ for this process. Its long-window deviation goes to zero in $L^1$. The expected average tends to $\delta_u/k$, and the negative part is bounded by $\delta_u/k$ and goes to zero by the deviation estimate. The $L^1$ bound passes to stationary limits by truncating the absolute deviation, and the ergodic theorem identifies the component mean. Marked counts are dominated by the corresponding raw counts, with uniformly integrable first moments as in Phase 35.

Write $\pi_{11}^{(h)}$ for the component probability of ones at both distance-$h$ positions and $\kappa$ for its mean carry. If $A$ is the sum of $\delta_u/k$ over the chosen parts, then

~~~math
\pi_{11}^{(h)}+2\kappa\ \ge\ A.
~~~

To prove this, retain one raw unit at each position with a completed one and nonzero raw occupancy, and delete the other raw units. At a column the deleted number is at most twice its outgoing carry by the recurrence. A marked pair with two retained units requires a pair of ones at the specified positions. There is room for only one such surviving marked pair at any prescribed start. Any failed pair uses a deleted token and the selected pairs have distinct tokens, even if columns overlap. For anchors in an interval count the digit pairs inside the interval enlarged by $h$ and the deleted tokens there. This local inequality passes to any joint stationary limit, and then to the ergodic component averages. For the two adjacent profiles it excludes, for example, a component without `11` whose carry mean is less than $3/(4k\pi^2)$.

**Checks against the Phase 35 balanced construction.** Its raw units from native origin $i$ all arrive at $i+L_i$ when $D_i=1$. At a cut after column $j$, the origins $i\le j$ landing to its right contribute the integer $\sum D_i2^{j-i}$ over those origins. Origins strictly to the right contribute a tail in $[0,1)$ almost surely. Hence in that control

~~~math
R_j\bmod2=D_j\,1_{\{L_j=0\}},\qquad
c_j\bmod2=D_j\,1_{\{L_j>0\}}.
~~~

This gives the following tests and their scope.

- **Same-source profile and displacement.** The native control has zero same-source mass across distinct raw columns and allows repeated units of one origin in one column. Ordinary sources have at most one unit per column and meet the positive two-column intensity proved above. The actual bit positions satisfy $kn-b\le kn$, with all offsets within a source fixed by the divisor profile. The native shift in the control is to the right of its binary origin and every packet has a one-column shape. Also the event $D_{j-1}=D_j=1,L_{j-1}=1,L_j=0$ puts two consecutive native origins in the same column at positive rate. This violates the mesoscopic gap restriction for the actual source labels. The conclusions concern these labels. Regrouping raw tokens can change the labels and the tests.
- **Prime incidence.** Two actual sources at gap $h>0$ cannot share any prime factor $p\nmid h$. If their squarefull part is the same $u$, exact anchor equality at stretch $k$ additionally requires $\omega(t')-\omega(t)=kh$ on the squarefree cofactors. In particular, at even stretch these cofactors have equal Möbius parity on a matching. Independent synthetic prime marks on the native packet origins violate the common-prime restriction. Residue labels chosen by CRT can satisfy incidence restrictions alone. The model has no count law tying such labels to its chosen displacements. Neither these restrictions nor a central limit law for the two standardized counts supplies the full rare-event atom. The bounded parity-changing residual control of GF-137 still defeats an argument using truncated independence and displacement bounds alone. [GF-137 parity control](../phase34/many-source.md#the-full-count-estimate-still-needed)
- **Carry parity and odd-run charges.** The native control has zero odd/odd propagation. Its Phase 35 odd-run charge can be positive because the seed can produce an even incoming carry. For instance, a packet of four units at $j+1$ with origin $j-1$ generates an incoming carry of two at column $j$, where a separate unshifted unit makes the raw column odd. Positivity of the odd-run lower bound alone therefore passes this control. Positivity of $\mathbb E[(R_j\bmod2)(c_j\bmod2)]$ would separate it. The actual positive count in Section 1 is finite and the asymptotic inequality is **Open**.
- **Simultaneous low and high occupancy.** In the native control, prescribe finitely many arrivals of arbitrary size in selected columns, and forbid arrivals into distinct low columns. Every unprescribed origin has total probability of landing in the low columns strictly less than one, and the sum of those probabilities is finite. Independence gives a positive avoidance probability. This control therefore survives qualitative coexistence of high and empty columns as well as standalone collision or propagation layers. GF-136 yields arbitrarily large actual piles with positive lower frequency: disjoint bundles imply a linear raw mass in the specified high columns, and uniform integrability converts linear mass into positive column density. The separate high-column lower bound does not certify their joint occurrence with nearby empty or odd columns. Those are fresh arithmetic requirements.
- **Unmarked projections and concentration.** Fair iid output passes the discrepancy and transition bounds, the raw mean and the long-window and carry recovery rates in the eligible range. With $\mathbb E4^{L_i}<\infty$, independence across source origins gives the variance bound for those raw-window rates. For every eligible collection, $A\le(C-1)/k$ because a source with a marked pair contributes at least one unit of excess popcount. The control has $\pi_{11}^{(h)}=1/4$ and $\kappa=C/k-1/2$, so at $k=1,2$ it passes all these marked pair inequalities after projection onto the digit and carry rows. The new source-labeled restrictions exclude the native control as an arithmetic representation, while its unmarked projection passes these aggregate inequalities.

**A modified fair control.** Even the two exact adjacent-profile intensities together with the total anchor intensity can coexist with fair completed digits at $k=2$. Start with iid fair digits. Use disjoint adjacent pairs in a random-phase partition of the integer line, and thin the pairs with two ones to allocate a combined intensity $A=(\delta_4+\delta_9)/2<1/8$, labeling the selected pairs in the proportions $\delta_4:\delta_9$. Counts are per binary column. Each selected pair becomes one two-bit source. Put $\rho=C/2$ and $B=\rho-1/2-A>0$. In each sufficiently large block, greedily pair the remaining ones within the block after removing the selected adjacent pairs. At most one remaining one per block is left unpaired. The rate of these available pairs tends to $(1/2-2A)/2>B$ as block length grows. Take aligned even block lengths with uniform global origin and thin these available pairs to rate $B$. Each becomes one synthetic two-bit source with its own actual bit distance. The remaining ones have intensity $F=1/2-2(A+B)>0$. Expand each into a power-of-two packet using independent lengths of full support with $F(\mathbb E2^L-1)=\rho-1/2$. Interpret the resulting individual units as distinct one-bit sources. Their equal-column locations are allowed because the units have distinct source labels. Every expansion preserves the completed phase. The true raw mean is $\rho$ and the source intensity is $\rho-A-B=1/2$. All sources have at most one bit at each column. This control fixes the stated two marked rates and the total anchor intensity, while the other profile intensities, source indexing and prime incidence constraints remain arithmetic questions.

**Zero-entropy control.** For each finite word $w$ take the stationary periodic law on repetitions of $w\overline w$, with $\overline w$ the bitwise complement. Mix them with positive weights with finite second moment of the periods, allocating $99/100$ to the alternating cycle. Every component has digit mean $1/2$, the mixture has full support, and its entropy rate is zero. To see the last assertion, reveal the component among the first $m$ or report that it is in the remaining total mass $\varepsilon_m$. The word entropy is bounded by a constant depending on $m$ plus $\varepsilon_m H\log 2$. Take $H\to\infty$ before $m\to\infty$. Apply the original packet expansion with $\mathbb E4^L<\infty$ and $\mathbb P(L=0)\ge1/2$, possible for both target raw means. Conditional on a periodic sequence of period $p$, the raw window expectation differs from $\rho H$ by at most $2\rho p$, and its variance is at most $H\mathbb E4^L$ by independence and summation over the possible origin of each landing. This gives the same order of raw concentration after averaging over periods. Constant digit runs have probability $O(1/H)$ by the period tail. Arbitrary finite fixed clusters of raw arrivals occur with positive probability since the digit mixture supports the finitely many origin digits required. The alternating component alone gives raw anchor coverage at least $(99/100)(1-2^{-8})$ at width 16 by its unshifted origins. The two alternating orbit points are $1/3,2/3$, so an arc shorter than $1/3$ contains at most one of them, and for longer arcs the trivial excess bound is $2/3$. Thus even the improved discrepancy, full support and the quantitative seam and recovery constraints allow zero-entropy digit laws. A positive lower finite-state dimension for the actual values needs arithmetic estimates beyond those constraints. [Empirical entropy and finite-state dimension](../phase32/factorial-information.md) · [Earlier zero-entropy digit controls](../phase34/information-transfer.md)

## 6. Remaining inequalities for Wave II

**Conditional.** The shortest horizon in the diagnostics whose mean crosses the safe $E(4)$ carry threshold at the million-bit cutoff is four. Put

~~~math
V_4(j)=8R_{j+1}+4R_{j+2}+2R_{j+3}+R_{j+4}.
~~~

In that finite prefix $\mathbb P_N(V_4\ge16)=173626/10^6$ and $\mathbb P_N(V_4\ge32)=62/10^6$. The sufficient all-prefix input for $f_1$ strictly below $1/2$ is

~~~math
\liminf_{N\to\infty}\mathbb P_N(V_4\ge16)>0.169558.
~~~

The exact weaker scalar budget at width four uses $\sum_{m\ge1}\mathbb P_N(V_4\ge16m)$ in place of the first tail. The first two terms would also suffice if their sum has the stated lower bound. A collision-only lower bound at the measured immediate count misses the threshold. For a rigorous test in the opposite direction one can compare a fixed-width **upper** carry bound plus its recovery error with $0.1695515$. The quantitative recovery proves that a strict gap in the upper full mean would already appear at some sufficiently large fixed width with slack after the recovery error. Neither of these arithmetic bounds is known at a relevant width.

An alternative is the parity statistic

~~~math
f_1(N)=\mathbb P_N(R\text{ odd})
       +\mathbb P_N(R\text{ even},c\text{ odd})
       -\mathbb P_N(R\text{ odd},c\text{ odd})+O(1/N),
~~~

where $R,c$ are sampled at the same incoming column. Replacing $c$ by its truncation changes this by at most $\mathbb E_N(c-c^{(W)})=O(1/W)$ in the upper limit at $k=2$. The measured counts in these three terms at one million bits are $445763,111785,64507$. Any argument that separately lower bounds immediate carries and odd-run propagation must exclude duplicate charges. The exact recurrence decomposition in Section 1 gives a disjoint budget, and bundle budgets can be summed across disjoint sources. The two kinds of budget can overlap. The most direct arithmetic transfer target is the complete-count estimate for disjoint intersections of the few four-column events in the scalar test, on mesoscopic source separations. For the parity route, the weakest direct separator of the native control is a positive lower density of odd raw parity with odd incoming carry. To settle the sign, the three terms require quantitative joint information.

The product and cutoff calculations in Section 4 use only an upper pair sieve. They do not imply positive densities for specified high/low occupancy configurations. Those would require lower marked four-column incidences after the omitted-prime corrections. Fixed-gap correlations account for most collisions in the tested prefixes but have zero carry budget when extended to disjoint submesoscopic source bundles. A model of independent displacements, a Poisson count comparison, or a two-sided scalar Gaussian approximation with only bounded omitted corrections does not give the required four-column estimate for the actual coefficients. At $k=1$ positive lower frequencies of both digits follow from GF-134 and imply $0<\liminf f_1\le\limsup f_1<1$. Its full carry recovery and its sign relative to one half remain unresolved by this method. At every $k\ge3$ the existing bound $f_1\le C/k<1/2$ in the limsup already proves binary simple nonnormality. [GF-134 actual digit words](../phase34/marked-lambert.md) · [GF-137 omitted counts](../phase34/many-source.md#the-full-count-estimate-still-needed)

**Verification and scope.** The script passed on Hail, including 4,096 raw carry recurrence checks, 7,776 balanced packet checks, the rational inequalities, and 12 prefix diagnostics. The dyadic-stretch theorems above are paper proofs using the Phase 31 and Phase 34 arithmetic comparisons and the cited prime estimates. Independent human review is pending. Cross-model review is not independent human peer review. [Exact verification script](../../scripts/phase36_lambert_ordinary_sol.py)
