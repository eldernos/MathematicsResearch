# Polylogarithmic banks for positive partitions

**Paper proof.** The positive integers admit a partition into finite groups $G$ for which every sum $\sum_{n\in G}1/(n2^n)$ is dyadic. In one such partition the largest closing index of any group meeting $[1,N]$ satisfies

$$
M_N=\max_{\min G\le N}\max G
   \ll N(\log N)^4(\log\log N)^{20}.
$$

The sum over all groups is $\log 2$. The same bound holds uniformly over cutoffs of this one partition. Its local input covers **every target at every nonzero base** for sufficiently large primes. A separate argument gives polylogarithmic banks for vectors of reciprocal powers modulo prime powers, and hence common partitions of several positive series. Bounds involving iterated logarithms are asymptotic. All logarithms are natural unless a base is given.

## Campaign §6 structured header — W1-C-Partitions-Astra

1. **Exact target theorem.** Obtain a polylogarithmic width for the indexed subset sums of $B^m/m$ on $[H,2H)$, a corresponding all-cutoff deadline for the original log-two terms, and extensions to higher powers and native slots.
2. **Established inputs.** GF-245 supplies the preceding subpower bound and prime-power descent. The scalar estimate below uses Breuillard–Varjú, Proposition 24, Dobrowolski's Mahler measure bound and the prime number theorem (PNT). The second bank proof needs only elementary linear algebra and the indicated prime estimates.
3. **Decisive obstruction.** Counting all divisors of one lifted residue costs more than any power of $\log p$. At prime-power modulus, splitting a vanishing product into a vanishing factor can fail. At a small prime, different reciprocal powers can be linearly dependent modulo that prime.
4. **Proposed approach.** Test Fourier concentration on disjoint products $jk$ with prime $k$. Large multiplicative order forces energy on every such progression. At small order count only prime divisors of lifted integers.
5. **Independent alternative approach.** Extend small integer representatives to a two-sided integral recurrence. Divisibility on decimated progressions forces a large primorial into the extrapolated term at zero, whose size is bounded by a second recurrence on a coarse progression.
6. **Weakest sufficient new result.** For the headline it suffices to cover the first residue digit for the bases actually used at the lifts $p^e2^a$. Theorem 1 proves uniform coverage. For simultaneous orders through $S$, coverage modulo $p^j$ in coordinate $j$ suffices. Theorem 2 covers the larger product with every coordinate modulo $p^S$ for large $p$.
7. **Evidence classification.** **Paper proof** for Theorems 1–4 and their corollaries. **External input** is specified below. **Finite certificate** for the explicit residue and original-atom checks in §5. **Conditional** for the stated implication from logarithmic widths. **Open** for a matching logarithmic deadline and the native cases specified in §4. Cross-model review is not independent human peer review.

## 1. A fourth-power logarithmic width

**Theorem 1 (Paper proof).** Put $L=\log p,\ l=\log L$. For all sufficiently large primes $p$, $H=\lceil L^4 l^{20}\rceil$, every $B\in\mathbb F_p^\times$, and all targets, there is a subset of the integers $H\le m<2H$ whose $B^m/m$ sum is the target modulo $p$. For each fixed $d\ge1$, every prime $p\ge p_0(d)$, every $0\le a<d$ coprime to $d$, and every $B\in\mathbb F_p^\times$, the width $H=\lceil L^5 l^{20}\rceil$ gives subset sums covering $\mathbb F_p$ using the entries $B^{(m-a)/d}/m$ with $H\le m<2H$ and $m\equiv a\bmod d$. Take $a=0$ for $d=1$. In both cases $2H<p$ eventually.

**Fourier test.** In a finite abelian group of size $V$, include each indexed entry independently with probability $1/2$. At a missing target, Fourier inversion shows that the sum of the absolute values of all nonidentity character coefficients is at least one. Some such coefficient thus has modulus at least $1/(V-1)$. If that character takes value $\exp(2\pi i y_m/Q)$ on entry $m$, take the centered integer lift $y_m$ modulo $Q$. The coefficient has modulus $\prod_m|\cos(\pi y_m/Q)|$. Using $|\cos(\pi x)|\le\exp(-2\|x\|^2)$, which follows by squaring and applying $\sin(\pi\|x\|)\ge2\|x\|$, gives

$$
E=\sum_m(y_m/Q)^2\le \tfrac12\log(V-1).
$$

Here $V=Q=p$, and $y_m$ represents $t B^{(m-a)/d}/m$ for one fixed $t\ne0$.

**External input and its scalar consequence.** Breuillard–Varjú, Proposition 24, specialized to one copy of $\mathbb F_p$, says the following. For nonzero $R,c$, let $s_i$ be the centered lift of $cR^i$. If $n\ge200L\log L$ and $\sum_{i=0}^n s_i^2\le p^2/(8\log(4n))$, then $R$ is a root modulo $p$ of a nonzero integer polynomial of degree at most $3L$ and log Mahler measure at most $30L\log L/n$ (with natural logarithms throughout Proposition 24). These are the single-coordinate genericity and nonzero coefficient hypotheses of that proposition. It is unconditional. [Breuillard–Varjú, §5.2, Proposition 24](https://doi.org/10.4310/ACTA.2019.v223.n2.a1)

Take $n=\lceil L l^5\rceil$. For large $p$, the log measure is $O(l^{-4})$. For an integral polynomial $P=c\prod(X-\alpha)$, the Mahler measure is $|c|\prod\max(1,|\alpha|)$. It is multiplicative, and every nonzero integral factor has measure at least one. A nonmonic primitive irreducible factor with leading coefficient of absolute value at least two costs log measure at least $\log 2$, as does a nontrivial content. Dobrowolski's bound for a nonzero algebraic integer of degree $D$ which is not a root of unity gives log measure $\gg(\log\log D/\log D)^3$ at large $D$; at bounded degrees the same exclusion holds for all sufficiently small positive thresholds. Indeed bounded degree and measure bound the integer coefficients via the elementary symmetric functions. At measure one a monic polynomial has all roots in the closed unit disk. The monic polynomials on the powers of its conjugates have bounded integer coefficients for every power, so their roots form a finite set and each nonzero root is a root of unity. Thus every irreducible factor is $X$ or cyclotomic. Since $R\ne0$, some $\Phi_h(R)=0\bmod p$ with $\varphi(h)\le3L$, and $R^h=1$. For the increasing distinct primes $p_i\mid h$, $p_i\ge i+1$ gives $h/\varphi(h)\le\prod_{i=1}^{\omega(h)}(i+1)/i\le1+\log_2 h$. This implies $h=O(L\log L)$ (first $h=O(L^2)$, then substitute). In particular there is an absolute $C$ such that **order above $C L l$ forces energy greater than $1/(8\log(4n))$** in every such normalized geometric progression. [Dobrowolski, Acta Arithmetica 34 (1979)](https://doi.org/10.4064/aa-34-4-391-401)

**Large order.** Let $D=\operatorname{ord}_p(B)>CLl$, $J=4d(n+1)$. Take primes $k\in[H/J,5H/(4J)]$ not dividing $Dd$. The PNT gives $\gg H/(J\log H)$ such primes: the excluded number is $O_d(L)$, negligible here. For each $k$ take $j_0\in[J,J+d)$ with $j_0 k\equiv a\bmod d$ and $j_i=j_0+di,\ 0\le i\le n$. Then $H\le j_i k<2H$, $j_i<2J<k$, and the arrays for different primes $k$ are disjoint by unique factorization. Multiplying $y_{j_i k}$ by $j_i$ gives the residue $c (B^k)^i$, where $c=t k^{-1}B^{(j_0k-a)/d}\ne0$. The ratio has order $D$. Centering after multiplication can only decrease the absolute value compared with the integer $j_i y_{j_i k}$. Each array therefore costs $\gg 1/(J^2\log(4n))$ in the original energy. Their total is

$$
E\gg_d H/(J^3\log H\log(4n)).
$$

Here $J=O_d(Ll^5)$, $\log H,\log(4n)=O(l)$. Even the smaller width makes the right side $\gg_d L l^3$, contradicting the Fourier test.

**Small order, full interval.** Suppose $D\le CLl$. Put $K=H/D$ and use $m=Dk$ for primes $K\le k<2K$. At these indices the twist is one. Call an index good if $|y_m|/p\le\delta=\epsilon/L$, with $\epsilon>0$ an absolute constant to be fixed. At most $L/(2\delta^2)=O_\epsilon(L^3)$ are bad. There are $\gg K/\log K$ primes in the interval and $K\gg L^3l^{19}$. For a good $k$, the nonzero integer $v=k y_m$ is in one residue class $t/D\bmod p$ and $|v|\le2Kp\delta$. Thus there are $O(1+K\delta)$ possibilities. Each has at most $\log(2Kp)/\log K=O(L/\log K)$ distinct prime divisors in this interval. The ratio of the upper count to $K/\log K$ is $O(L/K+\epsilon)$. Fix $\epsilon$ small enough compared to the PNT lower constant, then let $p$ grow. This contradicts the surviving prime count, including when $B=1$.

**Small order, fixed residue class.** Take prime $k\in[H/(4d),5H/(16d)]$ and choose $4d\le j<5d$ with $jk\equiv a\bmod d$. For large $p$ these $\gg_d H/\log H$ indices $m=jk$ are distinct in the bank. Now $v=m y_m$ occupies at most $D$ residue classes. Use $\delta=\epsilon_d/(DL)$. The number of bad entries is $O_{\epsilon_d}(D^2 L^3)=O_{\epsilon_d}(L^5l^2)=o(H/\log H)$. For a good prime $k$, the nonzero integer $v$ satisfies $|v|<2Hp\delta$, giving at most $1+4H\delta$ choices per residue class. Each such $v$ has at most $\log(2Hp)/\log(H/(4d))$ prime divisors in the interval. For fixed $d$ and sufficiently large $p$, the numerator is at most $2L$ and the denominator is at least $(\log H)/2$. Thus the number of good primes divided by $H/\log H$ is $O(DL/H+\epsilon_d)$ with an absolute implied constant $C_1$, independent of $d$ and $\epsilon_d$. Fix $0<\epsilon_d<1/(32dC_1)$. As $p$ grows, $DL/H$ tends to zero, whereas the PNT count after discarding bad entries and dividing by $H/\log H$ tends to $1/(16d)$. This finishes Theorem 1. The only prime-distribution estimate used in these counts is the PNT on fixed-ratio intervals. [Selberg, *An elementary proof of the prime-number theorem*](https://mwolf.pracownicy.uksw.edu.pl/Selberg.pdf)

## 2. A second proof and simultaneous banks at prime powers

**Theorem 2 (Paper proof).** Fix positive integers $S,A$, put $Q=p^A$, $L=\log p,\ l=\log L$, and $H=\lceil L^{4S+5}l^2\rceil$. For every sufficiently large prime $p$ and every unit $B\bmod Q$, the indexed vectors

$$
\big(B^m/m,\ B^m/m^2,\ldots,B^m/m^S\big),\quad H\le m<2H,
$$

have subset sums equal to all of $(\mathbb Z/Q)^S$. The **same subset** supplies all coordinates. This proof works for $S=A=1$ independently of the Mahler measure results.

Suppose coverage fails. The Fourier test gives coefficients $t_1,\ldots,t_S\bmod Q$, some nonzero, with $E\le S\log Q/2$ for the centered lifts of $B^m\sum_h t_h/m^h$. Set $s=\max\{h:t_h\ne0\bmod Q\}$; primitivity of $t_s$ is unnecessary. Set $r=\lceil 2S\log_2 Q\rceil+2,\ J=10000r^2$. Use the same disjoint prime arrays, now with every integer $J\le j\le 3J/2$, and $k\in[H/J,5H/(4J)]$ prime. All products are in the bank and $k>2J$. Disjointness and the PNT give one array with

$$
\sum_j (y_{jk}/Q)^2 \ll_{S,A} L J\log H/H.
$$

Consequently $|j^s y_{jk}|< Q/(2(r+1))$ for **every** $j$ of this array: the square of the required normalized bound follows from $LJ^{2s+1}r^2\log H=o(H)$. The following argument rules out even one such array.

Write $z_j=j^s y_{jk}$ on this interval. Modulo $Q$ it agrees with the bi-infinite sequence

$$
F(j)=R^j\sum_{h=1}^s t_h k^{-h}j^{s-h},\qquad R=B^k .
$$

In particular $F(0)=t_s k^{-s}\ne0\bmod Q$. The polynomial multiplying $R^j$ has degree $<s$. The unit $R$ permits negative indices.

**Two short relations.** For every step $u\ge1$, map a binary vector $(b_i)_{0\le i\le r}$ to the $s$ sums $\sum_i b_i R^{ui} i^h\bmod Q,\ 0\le h<s$, taking $i^0=1$. Since $2^{r+1}>Q^s$, two vectors collide. Their difference gives a nonzero polynomial with coefficients $0,\pm1$. Expanding $(j+ui)^h$ shows that its coefficients annihilate $F(j+ui)$ in the modular shift relation at all integer starts $j$. Trim zero end coefficients (translate the start) to obtain $P_u$ of degree at most $r$ with both end coefficients $\pm1$. A constant relation would force $F(0)=0$. Whenever all its shifts lie in the array, the relation also holds for $z$ over the integers: the sum is divisible by $Q$ and its absolute value is less than $Q$.

**Extrapolation to zero.** Use $P_1$ to extend the first $\deg P_1$ array entries uniquely to all integer indices as $Z_j$. Both end coefficients are units over $\mathbb Z$. The extension agrees with the whole array and with $F(j)\bmod Q$ everywhere, by uniqueness in both directions. Let $u=\lfloor J/(8r)\rfloor$. The sequence $W_j=P_u(T^u)Z_j$, where $T$ shifts the subscript by one, satisfies $P_1(T)W=0$. It vanishes at every array start up to $\lfloor3J/2\rfloor-ru$, hence on at least $r$ consecutive entries. It is identically zero. In particular $Z_{ui}$ has the short invertible recurrence $P_u$. Starting at $i_0=\lceil J/u\rceil\le10r$, the next $\deg P_u$ entries are in the bounded array. In one backward step the new absolute value is at most the sum of the current absolute values (coefficients $0,\pm1$). Thus their sum at most doubles each step. We obtain

$$
0<|Z_0|\le 2^{10r}rQ.
$$

The strict lower bound uses the nonzero residue $F(0)$.

**Divisibility at zero.** For each prime $\lambda\le J/(4r)$, there are at least $r$ consecutive multiples $\lambda i$ in the array, all with $\lambda\mid Z_{\lambda i}$ because $\lambda\mid j^s$ there. The companion matrix $C$ of $P_1$ is invertible over the integers. Modulo $\lambda$, the state at multiples of $\lambda$ evolves by $C^\lambda$; its characteristic polynomial is monic, has nonzero constant coefficient, and has degree $\deg P_1\le r$. Cayley–Hamilton gives an invertible recurrence for **each coordinate** of these sampled states. The run of zeros therefore forces $\lambda\mid Z_0$. Write $\vartheta(x)$ for the sum of $\log\lambda$ over primes $\lambda\le x$. Chebyshev's elementary lower bound $\vartheta(x)\ge(\log 2-o(1))x$ gives $\vartheta(2500r)\ge(2500\log 2-o(1))r$, while $\log(2^{10r}rQ)\le(10+1/(2S))r\log 2+\log r$. This contradiction proves Theorem 2. The earlier count of primes in $[H/J,5H/(4J)]$ uses the PNT. There is no reduction of a product of factors to a vanishing factor modulo a prime power.

## 3. Global deadlines, rational ratios and polynomial weights

Write $D_b=\mathbb Z[1/b]$, fix $b\ge2$, and let $\rho=u/b$ with $0<u<b,\ \gcd(u,b)=1$. A terminating group sum in radix $b$ means membership in $D_b$. With the tests restricted to numerator primes outside the radix, the same arguments permit denominators of $\rho$ supported on the primes of $b$.

**Theorem 3 (Paper proof).** Fix finitely many positive rows on the same clock of the form $x_{i,n}=P_i(n)\rho^n/n^{s_i}$, $n\ge1$, where each $P_i\in\mathbb Z[X]$ is positive at every positive integer and $1\le s_i\le S$. There exists one partition with all coordinate sums in $D_b$ if and only if the following finite tests pass. For each $p\mid u$ and each row $i$, sum all its terms having negative $p$-valuation; the result must be $p$-integral. Whenever the tests pass there is such a partition with

$$
 M_N\ll N(\log N)^{4S+5}(\log\log N)^2 .
$$

For $S=1$ the sharper bound $M_N\ll N(\log N)^4(\log\log N)^{20}$ holds. Constants can depend on the fixed rows and radix. For $u=1$ the tests are empty. For $S\le2$ they always pass, since $2v_p(n)\le n$. In particular the theorem simultaneously partitions the original atoms of $\mathrm{Li}_j(1/b)$, $1\le j\le S$, without separating a numerator polynomial into independently selectable pieces.

**Finite pole tests.** One has $v_p(x_{i,n})\ge n v_p(u)-S\log_2 n$ for $p\mid u$, which is eventually nonnegative with an effective cutoff. In any proposed partition sum the finitely many groups containing negative-valuation atoms at this prime; the other terms are integral there. This proves necessity. For sufficiency begin at a fixed cutoff large enough to include **all** exceptional atoms for these tests. The initial full prefix then passes all tests simultaneously. Every subsequent atom is integral at every such prime. At $p\nmid bu$ we work with the $S$ basic coordinates $\rho^n/n^j,\ 1\le j\le S$. Expanding $P_i$ shows that each original coordinate is an integer linear combination of them plus terms individually $p$-integral (nonnegative powers of $n$). This is a test of sums over one common index set.

**Ordinary banks.** At cutoff $X$ use the unused indices through $X$ as seed. A seed term has at most $j\lfloor\log_p X\rfloor$ denominator digits at $p$ in coordinate $j$. For large $p\nmid bu$ use a successful width $h(p)$ from Theorem 2 with $A=S$, $2h(p)<p$; for $S=1$ use Theorem 1. Put $U(X)=\max(\{1\}\cup\{h(p):p\le X\text{ ordinary}\})$ and $T=XU(X)$. Here and below the finitely many primes outside the eventual range are treated separately; the implied constants need no numerical bound on their largest member. One can equivalently test each prime for the existence of a successful width below $p/2$ and use its least such width when successful. A constant multiple of $T$ also works.

Choose a fixed prime $\ell\mid b$. At $q=p^e\le X$, take $a\ge0$ least with $q\ell^a h(p)>T$, so $q\ell^a h(p)\le\ell T$. Offer $n=q\ell^a m,\ h(p)\le m<2h(p)$. Multiplication by $q^j$ in coordinate $j$ leaves residue

$$
\ell^{-aj}(\rho^{q\ell^a})^m/m^j \pmod {p^S}.
$$

Each coordinate scaling is a unit. The joint bank therefore covers every vector modulo $p^S$, also every target after projection to moduli $p^j$ in coordinates $j$. The largest off-radix prime of every offered index is $p$, its valuation there is exactly $e$, and all other off-radix prime powers divide $m<p\le X$. Every index lies in $(T,2\ell T)$.

**Exceptional banks, including $p=2$ in odd radices.** Fix one exceptional $p\nmid bu$. Put $v_i=(\ell^{-ij})_{1\le j\le S}$ for $0\le i<S$, and let $V$ be the matrix with these columns. Its determinant is nonzero by Vandermonde at the distinct rationals $\ell^{-i}$ (with a further product of these nonzero arguments). Put $K=v_p(\det V)\ge0,\ D=S(K+1)$, and $P=p^D$. The adjugate identity over the $p$-integral rationals shows that the span of the columns modulo $P$ contains every vector divisible by $p^K$. This includes $K=0$.

To lower the denominator bound from $je$ to $j(e-1)$ use actual indices at **shifted depth** $q'=p^{e+K}$. For each column choose $P-1$ different indices $n=q'\ell^a>T$, with $a\equiv i\bmod \operatorname{ord}_{P}\ell$. If classes coincide, allocate distinct exponents to the columns. For instance use a period divisible by $\operatorname{ord}_{P}\ell$ and larger than $S$, and use distinct classes $i$ modulo that period. Their largest index is at most $C_p T$: $q'\le p^K X\le p^K T$, the first eligible exponent costs at most a fixed period of lifts from $\max(T,q')$, and the $P-1$ repetitions cost only a fixed further factor. The $q'^j$-scaled vector at one such index is $\rho^n v_i\bmod P$, a unit multiple of its designated column. In the cyclic group of order $P$, $P-1$ units have all subset sums: adding a unit strictly enlarges any proper nonempty reached set because translation by it is transitive. Thus the union of the disjoint column banks covers the entire column span.

If the current sum in coordinate $j$ has valuation at least $-je$, the negative $q'^j$-scaled sum is divisible by $p^{Kj}$, hence by $p^K$. Choose a subset hitting this vector modulo $P$. The resulting scaled coordinate has valuation at least $D\ge j(K+1)$; dividing by $q'^j$ gives at least $-j(e-1)$, as required. Shifted depths at a given exceptional prime are distinct, and these indices have no other off-radix prime. For a single coordinate $S=1$, $K=0$ and this is just the $p-1$ unit construction.

**Descent and stages.** In decreasing order of primes $p\nmid bu,\ p\le X$, process $e=\lfloor\log_p X\rfloor,\ldots,1$. Initially, and on arrival at each prime, every coordinate meets its top-depth bound: larger-prime ordinary banks introduce only off-radix prime powers $\le X$ at smaller primes, and larger-prime exceptional banks introduce none. At an ordinary step select a subset cancelling $q^j$ times the current coordinate sum modulo $p^j$, which lowers its pole bound by $j$. At an exceptional step use the repair just proved. Each step restores the required bounds before the next; smaller-prime banks are integral at finished primes. Different banks in a stage have distinct pairs (largest off-radix prime, valuation). The construction clears all good primes, and the finite pole tests handle the numerator primes on the original rows.

All helper windows fit in $(T,CT]$ with one fixed $C$, taking the maximum of $2\ell$ and finitely many $C_p$. Choose successive cutoffs $X=X_0 R^i$ with an integer $R>C$ and $X_0$ as in the finite tests. Since $U$ is nondecreasing, the helper windows of different stages are disjoint. New helpers lie above the current seed. Earlier helpers that now fall in a prefix are already used and are excluded. Skip a stage with empty seed. Every index is included by its first covering cutoff. A group meeting $[1,N]$ is consequently constructed by the first cutoff $X\ge N$; all such groups close by $C XU(X)$, with $X=O(N)$. This proves Theorem 3, including all stage and depth costs. Positivity and convergence of the original series justify summing these finite groups.

For $\rho=1/2,\ S=1,\ P_1=1$ this is the headline. Both $H/ \log p$ and the ratio of the upper deadline to $N\log N$ can still grow under these estimates. GF-245 supplies the lower bound $M_N\ge N(\log_2 N-2\log_2\log_2 N-O(1))$ for every partition. **Conditional.** If the least successful scalar widths for all sufficiently large primes were $O(\log p)$, the same construction would yield $O(N\log N)$ without an additional power from the stages. **Open.** Whether that width or that deadline holds. [GF-245 and its original-row scope](../../docs/registry/GF.toml) · [Phase 41 lower bound, Theorem 3.1](../phase41/w1-partitions-sonnet.md)

## 4. Standalone positive slots

**Theorem 4 (Paper proof).** Let $d\ge2$, $1\le a<d$, $\gcd(a,d)=1$. Let $v>1$ be rational, with every prime factor of its reduced numerator and denominator dividing $b$. Consider each entire native atom

$$
x_n=v^{-(n-a)/d}/n,\qquad n=a,a+d,a+2d,\ldots .
$$

Assume that the primes dividing $b$ and coprime to $d$ generate $(\mathbb Z/d)^\times$ and that at least one such prime $\ell$ exists. There is a standalone $D_b$-partition of this row with deadline $O(N(\log N)^5(\log\log N)^{20})$, measured either by denominator or native row number. The two clocks differ by a fixed affine change. Fixed multipliers in $D_b$ preserve the conclusion.

Use Theorem 1 with a width working in all reduced classes of the fixed modulus $d$ at once. Take the explicit common width there for all large primes (or the least width that passes all the class tests). Use $\ell$ as the free prime in §3. At $q=p^e\le X$ with $p\nmid bd$, put $F=q\ell^t$, where $Fh>T$ first. Choose the representative $0\le c<d$ of $a/F\bmod d$. Offer $n=Fm$ for multipliers $m\equiv c\bmod d$ in the bank. In $q x_n\bmod p$, a common unit $\ell^{-t}v^{-(Fc-a)/d}$ multiplies $(v^{-F})^{(m-c)/d}/m$. Thus the subset sums hit every target. The prime-power and disjointness properties from §3 apply. Primes dividing $d$ never divide a denominator $n$.

For each exceptional $p\nmid bd$ and $q=p^e$, a product $w$ of radix primes coprime to $d$ represents $a/q\bmod d$. Finite group generation gives nonnegative exponents and a fixed maximum size over the finitely many classes. The indices $qw\ell^{z\operatorname{ord}_d\ell}$ stay in the required class. Take the first $p-1$ distinct such indices above $T$, with $z\ge0$. The largest is $O_{p,b,d}(T)$, each is a unit after $q$-scaling, and there are no other off-radix primes. The same decreasing descent and geometric windows finish the proof.

* **Native BC-10 and BC-25 in radix 6.** On odd $n$ the atoms are $2^{1-n}/n$ and $2^{-(n+1)/2}/n$, respectively. Use $d=2,\ a=1,\ \ell=3$, with $v=4$ and $v=2$ (and a factor $1/2$ in the latter). This strengthens the GF-245 deadline for both original positive odd rows. [Native formulas in Phase 41, §3](../phase41/w3-cross-track-exploitation-astra.md)
* **Standalone octal BBP-type slots in native radix 8 or radix 2.** For $a=1,2$ use $8^{-k}/(3k+a)$; 2 generates the units modulo 3. Each series has its own partition with dyadic sums.
* **Classical hexadecimal BBP slots.** Each positive slot $16^{-k}/(8k+j)$, $j=1,4,5,6$, has its own unsplit radix-30 partition. Divide $8,j$ by $g=\gcd(8,j)$ to get $d=8/g,\ a=j/g$ and a fixed factor $1/g\in D_{30}$. The primes 3 and 5 generate the units modulo 8 and their reductions generate the units modulo 4 and 2. The slots $j=4,6$ already work in radix 6. These are separate partitions of four standalone series; recombining them does not provide a common partition of the four-term BBP atoms for $\pi$.
* **An undamped harmonic difference.** For the positive native row $1/n-1/(n+1)$, consecutive blocks $b^i\le n<b^{i+1}$ telescope to $b^{-i}-b^{-i-1}$. They have $M_N<bN$. The geometrically damped differences $b^{-n}(1/n-1/(n+1))$ do not have this telescoping identity.

**Open.** The hypotheses on the free prime fail for the odd BC-10 and BC-25 rows in radix 2. For the paired BC-24 and paired BC-13 rows, selecting an atom can introduce a second pole through its other linear denominator. The single-slot descent has no control of the prime ordering for that pole. Standalone partitions of those paired rows in their native target radices, the unsplit dyadic odd BC-10 and BC-25 cases, the full hexadecimal BBP row in radix 16, and the damped harmonic differences are unresolved here. A partition of a dissection allows the pieces of an original atom to enter different groups. None of the new slot or simultaneous-row constructions uses that operation. Factorial rows have valuation $v_p(n!)$, outside the bounded-multiple-of-$v_p(n)$ descent of Theorem 3; the factorial impossibility BA-120 applies. These partition results concern the indices and denominators of grouped sums and yield no digit-frequency or benchmark-status change.

### A necessary deadline for the native pairs of BC-13 and BC-24

**Paper proof.** Keep the adjacent Gregory pairs for BC-13 and the adjacent alternating pairs for BC-24 whole. For either row and any fixed finite set of allowed denominator primes, **if** a positive partition exists, its deadline satisfies

$$
M_N\ge 2N\big(\log_2 N-2\log_2\log_2 N-O(1)\big).
$$

Here the clock of a pair is its last odd denominator $4j+3$. The same formula, with its own $O(1)$, holds on the consecutive pair clock by the affine change of variable. This extends the Phase 41 odd-row counting obstruction to the signed residues within these positive pairs.

Indeed on odd $n$ the signed constituents have the form $c\chi_4(n)w^{(n-1)/2}/n$, where $\chi_4(1)=1,\ \chi_4(3)=-1$ on the two odd classes modulo 4. For BC-13, $c=1/2,\ w=1/4$; for BC-24, $c=2/3,\ w=1/3$. Both pairs are positive by strict decrease of the absolute summands. Put $Y=N-N/\log N$ and consider primes $Y<p\le N-2$ outside the fixed support and the divisors of the constants. The pair containing $p$ has endpoint at most $N$. Its group has all denominators at most $M_N$. Assume $M_N<Y^2$, since otherwise the claimed inequality already holds. Set $k=\lfloor M_N/Y\rfloor$. Multiplication of the group sum by $p$ gives zero modulo $p$, and only constituents at odd multiples $pm$ survive. Their set of multipliers $S$ contains 1 and lies in $[1,k]$. Since $(pm-1)/2=p(m-1)/2+(p-1)/2$ and $\chi_4$ is multiplicative, Fermat's theorem leaves, after removal of a common unit,

$$
\sum_{m\in S}\chi_4(m)w^{(m-1)/2}/m\equiv0\pmod p.
$$

As a rational number this sum is positive: the mandatory term is 1 and all other magnitudes sum to at most $w/(1-w)\le1/2$. Clearing by $\operatorname{den}(w)^k\operatorname{lcm}(1,\ldots,k)$ gives a positive integer of log size $O(k)$, using the PNT bound for the log lcm. Each such integer has $O(k/\log N)$ prime divisors above $Y$. At most $2^{\lceil k/2\rceil-1}$ subsets qualify, even if one ignores the pairing constraints. The PNT with the classical de la Vallée Poussin remainder gives $\gg N/(\log N)^2$ primes in this band (**External input**, as used in the Phase 41 lower bound). If $k>3\log_2N$ the result is immediate. Otherwise $k/\log N=O(1)$ and taking logarithms in the count, then multiplying by $Y=N(1-1/\log N)$, gives the displayed bound. Selecting a constituent independently was never required: the residue calculation merely lists which poles occur in one selected collection of entire pairs. [Phase 41 lower-bound input and count](../phase41/w1-partitions-sonnet.md)

## 5. Exact finite replay

**Finite certificate.** Run `python -B scripts/phase42_partitions_astra.py`. The embedded AST check rejects float and complex literals, true division, infix powers, and math or float calls. Ordinary powers use `ipow`, which checks that the exponent is a nonnegative integer. Three-argument `pow` also permits modular inverses. The scalar test searches widths in increasing order from the counting lower bound for each prime from 17 through 503. It replays 21,908 successful base choices, with least universal width 14 at $p=503$. At $p=37,43,53$ it checks 15 inverse-square banks modulo $p^2$, including $B=1+p$. At $p=43,47,\ B=1,2$, separate vector subset-sum enumerations reach exactly $p^3$ targets modulo $(p,p^2)$.

For the exceptional vector repair at radix 3, prime 2 and orders 1 and 2, the column determinant has valuation one. The shifted-depth bank hits all 64 even-coordinate targets modulo 16.

A direct stage replay at cutoffs 1, 8 and 64 checks every reserved bank, including unselected indices, and closes at indices 1, 160 and 3328. For its exceptional odd primes it uses both of the first two dyadic lifts above the threshold on each odd multiplier ray below the prime; the odd parts distinguish the rays, giving exactly the required number of units in a factor-four window. The verifier also compares full positive BC-13 and BC-24 pairs with their projected pole sums for every prime from 11 through 97 and every mandatory-first selection on multipliers 1, 3, 5 and 7.

The remaining finite partitions use a bounded search over fresh original atoms with the indicated largest off-radix prime, reconstruct a subset at each nontrivial target, and independently recompute all final group sums as reduced fractions. This supplies small reproducible witnesses without requiring the very large constants in the asymptotic windows. Log-two groups cover the prefix through 128 (last group closes at 1270). The common dyadic partition through 20 checks $2^{-n}/n,\ 2^{-n}/n^2$, and $(3n^2+2n+5)2^{-n}/n^2$ on the same groups. There is also a simultaneous ternary replay through 18 at the node $2/3$. Each of the two octal stride-three slots completes its prefix through denominator 51 and each of the four classical hexadecimal slots completes its radix-30 prefix through 136. The finite searches neither estimate the asymptotic exponent nor certify an infinite partition. [Exact verifier](../../scripts/phase42_partitions_astra.py)
