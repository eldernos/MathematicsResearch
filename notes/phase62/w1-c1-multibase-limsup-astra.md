# Multibase discrepancy, digit changes and the obstruction to a Fibonacci schedule

Phase 62, Wave I, W1-C1. Self-review against Phase 61 receipt
`6663f54f8de77da456fd3286c0196fef18a9fc7b`, in particular
[GF-535, Theorem 2](../phase61/w1-w-wildcard-neon.md)
(§2, lines 138–190). Cross-model review is not independent human peer review.

## 1. Claims and conventions

For integers $d\ge2$, let $u_n=\{d^n x\}$, with $0\le n<N$. Write

$$
D_N(x;d)=\sup_{0\le a<c\le1}
\left|\frac{\#\{n<N:a\le u_n<c\}}N-(c-a)\right|,
\qquad
R_d(N)=\frac{N(1-D_N(x;d))}{(\log N)^2}\quad(N\ge2).
$$

All logarithms are natural unless a base is shown. The conventions are those of
[Basic.lean, lines 15–19](../../NormalityChecker/Basic.lean#L15),
[BinaryDiscrepancy.lean, lines 10–13](../../NormalityChecker/BinaryDiscrepancy.lean#L10)
and the expression in
[Phase60AllRadixDiscrepancy.lean, lines 166–171](../../NormalityChecker/Phase60AllRadixDiscrepancy.lean#L166).
The last file's inclusive hit count has a different endpoint. We use the first $N$ shifts throughout.

Let $B=(b_1,\ldots,b_r)$ be fixed, $r\ge2$, allow repetitions, and put
$M_B(N)=\max_i R_{b_i}(N)$ and $W_B(N)=\sum_i(\log b_i)R_{b_i}(N)$.
(Deduplicating repeated entries of $B$ preserves $M_B$, $\gcd(B)$, and
multiplicative independence, and only decreases $W_B$, so in §§6–7 we
deduplicate $B$ without loss of generality so that same-base spacing is
unambiguous.)

**Verdict on the proposed equivalence — proved as written. Paper proof.**
For every irrational $x$ the following positive assertions hold under the indicated
hypotheses. Each converse is a counterexample to the universal quantifier.

| Arithmetic condition | Result for every irrational | If the condition fails |
|---|---|---|
| Some pair is multiplicatively independent | $\limsup M_B=+\infty$ | A single explicit irrational has $M_B\to0$. |
| $\gcd_i b_i=1$ | $M_B\to+\infty$ | A single explicit irrational has $\liminf M_B=0$. |

The elementary proof in §§3–5 gives the requested strictly positive limsup
with an explicit constant and no external inputs. It gives a positive liminf
in the second row. **External input** for the improvements to infinity in
§§6–8 is Schlickewei's $p$-adic Subspace Theorem. These are unconditional
but ineffective **Paper proof** results. In particular $W_B\to+\infty$ for
setwise coprime bases. Neither $1/\log\varphi$ nor $1/\log\lambda_r$ is sharp for
a single such orbit. Here $\varphi=(1+\sqrt5)/2$ and $\lambda_r>1$ solves
$\lambda_r^r=1+\lambda_r$. No claim is made about the optimal coefficient in a
restricted class of elementary proofs.

**Evidence boundary.** The earlier Lean results on nonhits and waiting-time packing
are **Kernel-verified** in the referenced project. GF-535 is registered as a
**Paper proof**. All new implications here are proved on paper, without a new Lean
declaration or a **Lean-supported paper proof** claim. The **Finite certificate**
in §9 supplies examples only. No conjectural or **Conditional** input is used.
An effective quantitative divergence rate remains **Open** here.

## 2. Primary text and priority

Checked 2026-12-12 against Y. Bugeaud, *On the expansions of a real number to
several integer bases*, [author PDF](https://irma.math.unistra.fr/~bugeaud/travaux/BasesdiffDEF1.pdf)
pp. 3–6 and 12–15, [published PDF](https://ems.press/content/serial-article-files/38399?nt=1)
pp. 933, 935–936 and 941–944, and the [EMS bibliographic record](https://ems.press/journals/rmi/articles/11513).
*Rev. Mat. Iberoam.* **28** (2012), no. 4, 931–946, DOI
[10.4171/RMI/697](https://doi.org/10.4171/RMI/697), published 14 October 2012.
The author PDF's **Theorem 3** is **Theorem 2.3** in print. Both use §5
and equations (2.1)–(2.4), (5.1)–(5.7). SHA-256 of the in-memory PDF downloads
in author and publisher order was
`c41466b77811293cb0cb8b929ea3de3d4b4db878bdbd45d7b78119814ed65642`
and
`25a78d7c80b0c48107fa254b8ee31177ccc3a181a3803bc81c0341fc46a3cc25`.
No PDF was retained.

Write $\{x\}=0.a_1a_2\ldots$ in the indicated base. Bugeaud's
$\mathrm{DC}_d(n)$ counts $1\le k\le n$ with $a_k\ne a_{k+1}$, so it reads
digit $n+1$. His $\mathrm{NZ}_d(n)$ counts nonzero digits through $n$.
His (1.2) is $\mathrm{DC}_d(n)\le 2\mathrm{NZ}_d(n)+1$.
For two multiplicatively independent bases and any irrational, his theorem
bounds each of the two sums of counts below by $c_0\log n$ for some
$c_0>0$, eventually for coprime bases and for arbitrarily large $n$
otherwise. **The statement specifies no numerical coefficient.**

| Question | What Bugeaud supplies | Additional argument and credit |
|---|---|---|
| Two coprime bases | §5 gives successive doubling ranges, hence a lower leading coefficient $1/\log 2$ for summed changes and $1/(2\log 2)$ for nonzeros. | A buffered version and §3 give $\liminf W_{(b,c)}\ge1/\log 2$. This discrepancy corollary is not stated there. |
| Independent bases sharing primes | §5 gives the distinct-rational alternative and geometric ranges in the reversed integer prefix for a numerator with large valuation. | §4 supplies the orientation correction, true prefix lengths, spacing and common horizon. It gives $\limsup W_{(b,c)}\ge1/\log A$ with $A$ below. A bare count would not suffice. |
| Dependent bases and the common-prime example | Immediately after the theorem he uses sparse powers for dependence and illustrates the failure of eventual bounds with $(6,10)$ and powers of $2$. | §5 proves the all-horizon discrepancy converse under dependence. GF-535 gives the arbitrary slowly growing denominator and arbitrary finite tuple version of common-prime collapse. |
| Setwise coprimality, e.g. $(6,10,15)$ | No coprime pair to which the eventual assertion applies. | Simultaneous grid intersection extends doubling to the tuple. GF-535 proves the exact universal liminf dichotomy and the stronger elementary $1/\log\varphi$ bound. |
| Pairwise coprimality | Summing the pairwise doubling corollaries gives $r/(2\log2)$ for $\liminf W_B$. | GF-535's two-smallest-cursor argument gives $1/\log\lambda_r$ and the separate lag-hit result. Its top-two argument gives $1/\log\varphi$ for setwise coprimality. |
| Sharpness in real orbits | Neither the counts nor the doubling argument settle it. | §§6–8 force arbitrarily many separated changes in suitable fixed-ratio windows. This rules out all finite proposed leading coefficients on the coprime side. |

More precisely, the published §5 takes $\lambda=\log b/\log c$,
$C=2+\lceil2/\lambda\rceil$, $u_1=1$, $u_{j+1}=2u_j+C$,
and compares changes on $(u_j,u_{j+1}]$ in $b$ and
$(\lambda u_j,\lambda u_{j+1}]$ in $c$. Its $h$ satisfies
$h+1\le\lambda(2N-n+C-1)<h+2$, where $n$ is the last $b$-change.
Real endpoints in counts mean integer indices satisfying the inequalities.
The leading coefficient follows from $u_j=(1+C)2^{j-1}-C$ and telescoping
with a fixed initial loss. Consecutive ranges can have adjacent hits.
Using every second range alone loses a factor of two. The buffers below
retain the full leading coefficient and avoid relying on implicit rounding
at nonintegral digit positions.

**Audit finding on (5.3).** The final equal-support paragraph (author p. 15,
print p. 944) infers a linearly large $v_p(r)$ for the first numerator.
That particular inference fails with the indicated orientation. Test $(6,12)$
first. Put $x=\sum_{i\ge1}6^{-n_i}$ with $n_i=32\cdot10^{i-1}$. For $n=n_i$,
$N=2n$, the quiet $6$-prefix represents $P/6^n$ with $P\equiv1\bmod 6$.
Here $C=5$ and $h=\lfloor\lambda(3n+4)\rfloor-1\ge n$.
Equation (5.3) holds with

$$
r=5P,\qquad r'=11P\,12^h/6^n.
$$

Both $v_2(r)$ and $v_3(r)$ vanish. The true terminating base-12 length
is $n$ since $12^nP/6^n=2^nP$ is indivisible by $3$. The true second
numerator $11\cdot2^nP$ has valuation $n$ at $2$. The next summand and all
later ones together are at most $2\cdot6^{-10n}$, small enough for both
prefixes (in particular $12^{h+1}\le6^{3n+4}$). Thus the issue persists
for one irrational at arbitrarily late cutoffs. The printed theorem survives
the repair below. Padding a numerator with artificial trailing powers and
then reversing that padded word would not justify the nonvanishing step.

## 3. From separated changes to extreme discrepancy

**Paper proof.** A change at $k$ concerns $u_{k-1}=0.a_ka_{k+1}\ldots$.
Its distance to $\{0,1\}$ is at least $d^{-2}$. The circle map
$y\mapsto dy$ has all fixed points $a/(d-1)$ modulo one, including interior
ones when $d>2$. For first digit $a$ and a different second digit, the point
lies outside the interior of the $aa$ cylinder. Its distances from the fixed
point $a/(d-1)$ to that cylinder's lower and upper edges are
$a/((d-1)d^2)$ and $(d-1-a)/((d-1)d^2)$ respectively. Only the inward
edge can be crossed at $a=0,d-1$. Every other fixed point is at least
$1/(d(d-1))$ from this first-digit cylinder when measured on its side
(use both representatives $0,1$). Consequently

$$
\operatorname{dist}\big(u_{k-1},(d-1)^{-1}\mathbb Z\big)
\ge\frac{1}{(d-1)d^2},\qquad
\|(d-1)u_{k-1}\|\ge d^{-2}.
$$

The second lower bound can be approached at an edge. It is weaker than
the lag threshold $1/(d+1)$ in GF-535. We use a different arc length.

Take $J$ changes with $K\le k\le N$, mutually separated by at least $K$.
Writing $G_d(N)=N(1-D_N)$, we have

$$
G_d(N)\ \ge\ \min\{Nd^{-K-2},\lfloor N/2\rfloor,JK\}. \tag{1}
$$

Indeed an interval's absolute discrepancy is the positive excess of that
interval or its circular complement. The corresponding cost is the number
outside the half-open arc plus $N$ times its length $\ell$. If
$\ell<d^{-K-2}$ and no consecutive sample points are inside, the number
outside is at least $\lfloor N/2\rfloor$. Otherwise take $u_m,u_{m+1}$
inside. For any $u_j$ inside, circular distance and the triangle inequality
give $\|(d-1)u_j\|\le (d-1)\ell+\ell=d\ell$. If
$k-K\le j\le k-1$, multiplication by $d^{k-1-j}$ gives a displacement
at $k-1$ of at most $d^K\ell<d^{-2}$, impossible. All $J$ blocks
$[k-K,k-1]$ are disjoint and in $[0,N-1]$. This proves (1) for every
arc, without any attainment assumption. Compare the waiting-time version
in [Phase56ClassicalRecurrence.lean](../../NormalityChecker/Phase56ClassicalRecurrence.lean#L916).

For every base at the **same** final $N$, take

$$
K_d=\left\lfloor\log_d\frac{N}{(\log N)^3}\right\rfloor-2 .
$$

Eventually $K_d\ge1$, $Nd^{-K_d-2}\ge(\log N)^3$ and
$K_d\log d=\log N-3\log\log N+O_d(1)$. Thus $J_i$ separated changes
per base with $\sum_i J_i=O(\log N)$ give

$$
W_B(N)\ge(1-o(1))\,\frac{\sum_i J_i}{\log N}. \tag{2}
$$

For larger sets one may retain any fixed multiple of $\log N$ changes.
Separation matters. A burst of $\lceil\log N\rceil$ alternating binary digits
among zeros, with the prefix extended by zeros through $N+\lceil\log_2 N\rceil$
and then by an irrational tail, gives that many changes up to $O(1)$ but
only $O(\log N)$ cost using the interval of tails starting with
$\lceil\log_2 N\rceil$ zeros. This finite example isolates the invalid
count-to-packing inference.

## 4. Elementary proof for independent bases

Replace $x$ by its fractional part. For a real scale $S>0$, put
$m_d=\lfloor S/\log d\rfloor$ and let $P_d(S)$ repeat digit $a_{m_d+1}$
forever after the first $m_d$ digits. Telescoping gives

$$
(d-1)P_d(S)=a_1+\sum_{1\le k\le m_d}(a_{k+1}-a_k)d^{-k},
\qquad |x-P_d(S)|\le d^{-m_d-1}<e^{-S}. \tag{3}
$$

This remains true for repetition of $d-1$ by summing the series, including
its carry. The last change $n=n_d(S)\le m_d$ exists eventually and tends
to infinity since $x$ is irrational. With $R$ the integer prefix of length
$n$ (padded on the left if necessary) and $a=a_{n+1}$,

$$
P_d(S)=\frac{r_d}{(d-1)d^n},\qquad r_d=(d-1)R+a,\qquad
r_d\equiv a-a_n\not\equiv0\pmod d. \tag{4}
$$

For an ordered independent pair $(d,f)$ put
$w_d(p)=v_p(d)\log p/\log d$. These weights sum to one. The two
vectors differ, since proportional integer prime-exponent vectors give
equal positive powers. For each orientation choose a prime $p_d$ with
$w_d(p_d)>w_f(p_d)$ maximizing $w_d(p_d)$ among those primes. Write

$$
\rho_d=\frac{1}{w_d(p_d)},\quad
A=\max(2,\rho_b,\rho_c),\quad
c(b,c)=\frac{1}{(\log b+\log c)\log A}.
$$

We prove $\limsup W_{(b,c)}\ge1/\log A$, hence
$\limsup M_{(b,c)}\ge c(b,c)>0$. Before applying (2), the same
selections give a limsup of at least $1/\log A$ for the sum of the
two change counts divided by $\log N$, and at least $1/(2\log A)$
for the corresponding nonzero counts by (1.2). These are explicit
leading coefficients extracted from the argument with the repair,
not numerical constants printed in Theorem 2.3.

### 4.1. Distinct approximants

Suppose $P_b(S)\ne P_c(S)$ for all large $S$. Their distance is at least
$e^{-2S}/((b-1)(c-1))$ by the denominator product. If neither base changes
at any $k$ with $S<k\log d\le 2S+H$, where
$H=\log(2(b-1)(c-1))$, both approximants persist to $2S+H$ by (3).
Their distance is then strictly smaller than that lower bound.
This proves the doubling alternative, with rounding explicit.

Start at $S_1=(\log N)^2$, collect one change from each such interval,
and set $S_{j+1}=2S_j+H+(\log N)^2$. Stop before the upper endpoint
exceeds $N\min(\log b,\log c)$. Thus $k\le N$ in either base, and
two selections in the same base differ by at least $(\log N)^2/\log d$.
The first index exceeds $K_d$. Solving the affine recursion gives
$\log N/\log2-O(\log\log N)$ selections. Formula (2) gives
$\liminf W_{(b,c)}\ge1/\log2$. This uses a single final horizon even if
one prefix contributes all the changes.

For a finite tuple with gcd one, put $L=\operatorname{lcm}_i(b_i-1)$.
The gcd of all denominators in (4) divides $L$, since for every prime
some base lacks that prime. Equality of all approximants would put their
common value in $L^{-1}\mathbb Z$, impossible for large $S$ by (3).
The same proof takes any distinct pair at each step and the maximum of
the finitely many $H$'s. This gives the elementary $1/\log2$ bound
even for $(6,10,15)$, whose pairwise gcds are $2,3,5$.

For comparison, GF-535 replaces doubling by tracking separate last selections
with buffers. In the pairwise case the two smallest scales can always be
compared. After adding a common $O(\log N)$ offset, one of those two
coordinates is replaced by at most their sum. For sorted coordinates
$z_1\ge\cdots\ge z_r$ the maximum of $\lambda_r^{j-r}z_j$ grows by a
factor at most $\lambda_r$. Indeed the new entry is at most
$(1+\lambda_r)$ times the old maximum, and the entry at rank $j\ge2$
is at most the old $z_{j-1}$.
For setwise coprimality any distinct pair suffices at the cost of using
the two largest scales to bound the sum and the two-coordinate potential.
This extra argument is the source of the elementary coefficients in §2.

### 4.2. Coincident approximants

Otherwise there are arbitrarily large $S$ with $P_b(S)=P_c(S)$.
Let $d$ be the base with larger **true** scale $n\log d$, and $f$ the
other with true length $m$, so $m\log f\le n\log d$. Pass to a fixed
orientation on a subsequence. For $p=p_d$, $e=v_p(d)$, equation (4) gives

$$
v_p(r_d)\ge en-mv_p(f)-v_p(f-1)
\ge en\left(1-\frac{w_f(p)}{w_d(p)}\right)-v_p(f-1).
$$

In particular $v_p(r_d)\ge e\sigma n$ eventually for
$\sigma=(1-w_f(p)/w_d(p))/2>0$. This chooses the numerator that
actually has high valuation. No lower bound on $n/S$ is needed.
If $\rho_d=1$ then $d=p^e$ and (4) precludes this orientation for large $n$.

Write $R=\sum_{j=0}^{n-1}d_jd^j$ with $d_j=a_{n-j}$. In this paragraph
$d_j$ is a digit. Fix $t>\rho_d$. For each $J\ge1$ with
$H=\lfloor t(J+2)\rfloor<n$ and $(J+2)\log d< e\sigma n\log p$,
there is $J\le j<H$ with $d_j\ne d_{j+1}$. Indeed a constant block
through $H$ makes $r_d$ congruent modulo $d^{H+1}$ to

$$
a+(d-1)\sum_{i=0}^{J-1}d_i d^i-d_Jd^J .
$$

This is nonzero modulo $d$ by (4), has absolute value below $d^{J+2}$,
and is divisible by $p^{\min(v_p(r_d),e(H+1))}>d^{J+2}$, impossible.
This is Bugeaud's reversed-prefix argument with explicit endpoints.
The original change is at **$k=n-j-1$**, in $[n-H,n-J-1]$.

Use $N=n$ for **both** discrepancies on this subsequence, even if
$m>n$. All selected changes are in base $d$. Begin at
$J_1=\lceil(\log n)^2\rceil$, iterate
$J_{i+1}=\lfloor t(J_i+2)\rfloor+\lceil(\log n)^2\rceil$,
and keep $J_i+2\le n\min(1/(2t),\sigma/(2\rho_d))$.
Then $H\le n/2$, the valuation condition holds, and the reflected
intervals are separated by at least $\lceil(\log n)^2\rceil$.
Since $J_{i+1}\le tJ_i+2t+\lceil(\log n)^2\rceil$, this gives at least
$\log n/\log t-O_t(\log\log n)$ selections (constants can depend on the
fixed bases). Using (2) and then $t\downarrow\rho_d$ proves the claim.
In this branch the limsup for $(\log d)R_d$ alone is at least
$1/\log\rho_d$.

For $(6,12)$ the advantaged primes are $3$ for $6$ and $2$ for $12$.
Both weights exceed $1/2$ since $3^2>6$ and $4^2>12$. Thus $A=2$ and
$c(6,12)=1/(\log72\,\log2)$. The same pair can have zero liminf.

## 5. Converse constructions

**Paper proof.** If all pairs are dependent, divide the first base's prime
exponents by their gcd to obtain a primitive vector. Every other exponent
vector is a positive rational multiple of it. A reduced multiplier's denominator
must divide all its entries, hence is one. Thus $b_i=a^{s_i}$ for one
integer $a\ge2$ and positive integers $s_i$. The converse is immediate.

Take $x=\sum_{j\ge1}a^{-2^{2^j}}$. Its base-$a$ digits are isolated ones
at $4,16,256,65536,\ldots$ with unbounded gaps, hence are not eventually
periodic. A rational has eventually periodic digits by finite remainders,
so $x$ is irrational. For $d=a^s$ group consecutive strings of $s$ digits
starting at the radix point. This gives the exact expansion, even when a
group contains several ones. For $K=\lceil\log_d N\rceil$, among the
first $N+K$ grouped digits at most $O_s(\log\log N)$ are nonzero since
only indices $2^{2^j}\le s(N+K)$ contribute. A nonzero digit at $j$
spoils only starts $n\in[j-K,j-1]\cap[0,N-1]$. The last tested digit is
$N-1+K$ and $n=0$ is included. Every unspoiled tail lies in $[0,d^{-K})$
strictly below the right endpoint by irrationality. Thus if there are $V$
nonzero groups,

$$
G_d(N)\le KV+Nd^{-K}\le KV+1=O_s(\log N\log\log N).
$$

This gives $M_B\to0$ for the same $x$ in all the dependent bases.

If a prime $p$ divides all bases, the GF-535 construction can also be seen
by taking $h_1=4$, $h_{j+1}=2^{h_j}$, $x=\sum p^{-h_j}$,
$B_*=\max_i b_i$, $N_j=\lfloor h_{j+1}\log p/(2\log B_*)\rfloor$.
The same gap argument gives irrationality. For $h_j\le n<N_j$ all
partial-sum terms through $j$ become integers after multiplication by
$b_i^n$, and the residual is strictly below $2p^{-h_{j+1}/2}$ for
large $j$. This interval at zero gives
$G_{b_i}(N_j)\le h_j+2N_jp^{-h_{j+1}/2}$, so $M_B(N_j)\to0$
as $\log N_j=h_j\log2+O(1)$. In particular the two directions for
$(6,12)$ have genuinely different quantifiers.

## 6. A fixed-dimensional obstruction to sparse changes

**External input.** H. P. Schlickewei's $p$-adic Subspace Theorem in
[Y. Bilu, *The many faces of the Subspace Theorem*, Astérisque 317 (2008),
Exp. 967, p. 4, Theorem 2.3](https://numdam.org/item/AST_2008__317__1_0.pdf#page=5)
([author version](https://arxiv.org/pdf/0907.2098#page=4), same numbering),
checked 2026-12-12. For a fixed finite set $\mathcal S$ of places of
$\mathbb Q$ containing infinity, take $m\ge2$ independent linear forms in
$m$ variables at each place with rational coefficients. For fixed
$\epsilon>0$, nonzero integer vectors $Z$ satisfying

$$
\prod_{v\in\mathcal S}\prod_{i=1}^m |L_{i,v}(Z)|_v
\le \|Z\|_\infty^{-\epsilon}
$$

lie in finitely many proper rational linear subspaces. We use
$|p|_p=p^{-1}$, the ordinary absolute value at infinity, and the maximum
of the ordinary absolute values for the norm. This is the integer-vector
form, with no primitivity requirement. In each application all forms are
coordinates except that at one place the first coordinate is replaced by
the sum of all coordinates, an invertible change of determinant one.
If the product is at most $\exp(-\eta T)$ and the integer norm at most
$\exp(CT)$ for fixed $\eta,C>0$, use $\epsilon=\eta/(2C)$. Along an
infinite sequence this forces one **fixed** nonzero rational linear
relation on a subsequence.

**Compactness step, Paper proof.** Suppose for some fixed $J$ a sequence
of windows $[T,DT]$, $T\to\infty$, has fewer than $J$ changes one can
select with mutual separation at least $s=o(T)$ within each base. Here
$D>1$ is fixed. Changes are marked by positions on the relevant scale.
A maximal selection covers all marks in each base by intervals of radius
$s$ around the selected marks, since a mark outside them could be added.
Pass to a subsequence with the numbers and labels of centers fixed,
divide positions by $T$ and take convergent subsequences in $[1,D]$.
Coalesce equal limits in the same base. Thus there are only boundedly
many groups, each of width $o(T)$, with distinct same-base groups
separated by $\gg T$. Choose $\alpha\in(1,2)$ avoiding all limiting
positions in the applications below. No group straddles $\alpha T$
eventually, and each retained group above that cut is at least a fixed
positive multiple of $T$ beyond it. This argument allows arbitrarily
many changes *inside* one group.

### Forward lemma

Let $B$ be fixed. Suppose that for each sufficiently large scale $U$
there is a multiplicatively independent pair in $B$ with distinct
$P_b(U),P_c(U)$. For any $s=o(T)$ tending to infinity, the maximum
number of selectable changes marked by $k\log d\in[T,5T]$, with
same-base spacing at least $s$ on this scale, tends to infinity.
Equivalently the conclusion holds along every sequence with $s/T\to0$,
$s\to\infty$.

**Paper proof using the stated external input.** Otherwise apply the
compactness step, choose $U=\alpha T$, and then take a subsequence with
one fixed independent pair having distinct approximants there. Set
$L=\operatorname{lcm}(b-1,c-1)$,
$z_0=L(P_b(U)-P_c(U))\ne0$. For each group in this pair above $U$
let $k$ be its last change position, $d$ its base, and form the signed term

$$
z_g=A_g d^{-k},\qquad
A_g=\pm\frac{L}{d-1}\sum_{j\ {\rm in\ group}}(a_{j+1}-a_j)d^{k-j},
$$

with plus for $b$ and minus for $c$. Before multiplying by the fixed
factor, the sum is nonzero modulo $d$ by its last digit difference.
Hence $1\le |A_g|\le e^{o(T)}$, even for a group with many changes.
Formula (3) gives

$$
\left|z_0+\sum_g z_g\right|
=L|P_b(5T)-P_c(5T)|<2L e^{-5T}. \tag{5}
$$

There must be a group, since the nonzero $z_0$ has denominator dividing
$b^{\lfloor U/\log b\rfloor}c^{\lfloor U/\log c\rfloor}\le e^{2U}$.
Thus the dimension is at least two and is fixed on the subsequence.

Take $\mathcal S$ to consist of infinity and the primes dividing $bc$.
Replace the first coordinate by the sum **at infinity**. The finite-place
product for $z_0$ is at most its denominator, hence at most $e^{2U}$.
For each other coordinate the $d^{-k}$ cancels in the product over
$\mathcal S$, leaving at most $|A_g|$. Thus the full product is at most

$$
2L\exp(-5T+2U+o(T))\le \exp(-T+o(T)).
$$

Clear denominators by multiplying every coordinate by
$b^{\lfloor5T/\log b\rfloor}c^{\lfloor5T/\log c\rfloor}$.
Its prime support lies in $\mathcal S$, so by the product formula
the product is unchanged. The resulting integer norm is at most
$e^{10T+O(1)}$ since $x\in(0,1)$ and the terms are bounded. The
Subspace Theorem therefore gives a fixed rational relation among the $z$'s.

To rule it out, write $\tau_g=\lim k\log d/T>\alpha$ and, among groups
having nonzero coefficient in the relation, take one of largest $\tau_g$.
Such a group is necessary since $z_0\ne0$. Choose a prime $p$ where its
base $d$ has $w_d(p)>w_f(p)$ for the other base $f$. At $p$ this term
has

$$
\log|z_g|_p=\tau_g w_d(p)T+o(T),
$$

since $v_p(A_g)\log p\le\log|A_g|=o(T)$. Earlier same-base groups
have strictly smaller limiting scale and other-base terms have strictly
smaller weight, even at a tie of scales. Crucially the prefix denominator
divides the **lcm** of the two powers at $U$, as it is a difference of
two such fractions after clearing $L$. Hence
$\log|z_0|_p\le U\max(w_b(p),w_c(p))=U w_d(p)$.
The fixed relation coefficients change these logarithms by only $O(1)$
for nonzero terms. Exactly one summand has greatest $p$-adic absolute
value, contradicting the ultrametric inequality. This proves the lemma.
Using the product of the two denominators in this last comparison would
lose the decisive strict inequality for shared primes.

### Reverse lemma

Fix $d$, $p\mid d$, $e=v_p(d)$, $\rho=\log d/(e\log p)$, and
$\sigma>0$. Suppose (4) holds with $n\to\infty$ and
$v_p(r_d)\ge e\sigma n$ (note that (4) precludes $d=p^e$ for large $n$,
so $\rho>1$ and $d$ has a prime divisor other than $p$). Put $D=4\rho$. For
$T\to\infty$ with $DT\le n\min(1,\sigma)/2$, and $s\to\infty$ with
$s=o(T)$, arbitrarily many mutually $s$-separated changes are selectable
in the reversed range $j\in[T,DT]$ below. More precisely the maximum
tends to infinity along every such sequence.

**Paper proof using the same input.** In the reversed digits of §4.2,

$$
r_d=(a-d_0)+\sum_{j=1}^{n-1}(d_{j-1}-d_j)d^j+d_{n-1}d^n. \tag{6}
$$

Mark the nonzero differences in this sum by $j$. Each corresponds to
the original change **$k=n-j$**. This indexing is shifted by one from
the pair $d_j,d_{j+1}$ in §4.2. Suppose the conclusion fails. Apply
the compactness step and cut at $U=\alpha T$. Put $z_0$ equal to the
partial sum through $\lfloor U\rfloor$, including $a-d_0$.
It is nonzero modulo $d$, and $|z_0|\le d^{U+O(1)}$. Each remaining
group through $H=\lfloor DT\rfloor$ has sum $z_g=A_g d^{j_g}$ where
$j_g$ is its **first** exponent. Again $1\le|A_g|\le e^{o(T)}$
by the first nonzero difference modulo $d$ and the group width.
The integer $z_0+\sum_g z_g$ is divisible by $p^{e(H+1)}$ by (6)
and the assumed valuation, since $H+1\le \sigma n$ eventually. A
single coordinate would be impossible by its size and nonvanishing.

Take infinity and **all** primes of $d$ in $\mathcal S$. Replace the
first coordinate by the sum only **at $p$**. The product is at most

$$
d^{U+O(1)}p^{-e(H+1)}\prod_g |A_g|
\le \exp((-2\log d)T+o(T)),
$$

because $De\log p=4\log d$ and $\alpha<2$. The vector is already
integral with norm $\le d^{DT+O(1)}$. In the resulting fixed rational
relation the group of greatest limiting $j_g/T$ with nonzero coefficient
dominates all earlier terms, including the initial one, in **ordinary**
absolute value by an exponential factor. It cannot cancel. A relation
involving only the initial coordinate also fails. This proves the lemma.

## 7. Passage to the limit and the sharpness question

**Paper proof with the external input of §6.** For a setwise coprime
tuple, the approximants cannot all coincide eventually, in the sense
that at every sufficiently large $U$ at least two differ (§4.1).
The graph joining independent pairs is connected. Indeed the classes
of proportional exponent vectors form a complete multipartite graph
with at least two classes, since a common primitive base would divide
every member. If all its edges joined equal approximants then all would
be equal. Thus a distinct independent pair exists at every large $U$,
even if the pair changes with $U$.

For every sufficiently large final $N$ use windows $[T,5T]$ with
$T=6^j(\log N)^2$, $j\ge0$, $5T\le N\min_i\log b_i$.
Use spacing $s=2\log N$ on the marked scale. For each fixed integer
$J\ge1$ every one of these windows eventually admits $J$ selections.
Otherwise a sequence of bad windows would satisfy $T\to\infty$ and
$s/T\to0$, contrary to the forward lemma. Consecutive windows have a
gap of at least $(\log N)^2$. The first selected index is above $K_d$,
the last at most $N$, and all same-base gaps exceed $K_d$.
The number of windows is $\log N/\log6-O(\log\log N)$.
By (2),

$$
\liminf_{N\to\infty}W_B(N)\ge J/\log6 .
$$

Since $J$ is arbitrary this gives divergence, as does
$W_B\le M_B\sum_i\log b_i$ for $M_B$. It applies to every coprime
pair and to every pairwise or merely setwise coprime tuple.

For any independent pair, if the distinct alternative holds for all
large scales, the forward lemma gives the same conclusion. Otherwise
use the true lengths $N=n$ in §4.2 with one fixed orientation. In the
reverse lemma use $T=(D+1)^j(\log n)^2$, $j\ge0$, through
$DT\le n\min(1,\sigma)/2$, and $s=2\log n/\log d$. Each window again
eventually contributes any fixed $J$ selections by the sequential
statement of the lemma. Reflection $k=n-j'$ of a reversed mark $j'$
preserves distances and puts the changes in $[n/2,n]$.
There are $\log n/\log(D+1)-O(\log\log n)$ windows. Thus along this
subsequence $(\log d)R_d(n)$ has lower limit at least $J/\log(D+1)$
for every $J$. This proves the infinite limsup in §1. A tuple containing
the pair inherits it by taking the maximum.

This also shows that summed changes, divided by $\log N$, tend to
infinity on the gcd-one side and have infinite limsup on the independent
side, with the corresponding nonzero-digit conclusions by (1.2).
The proof requires neither algebraicity of $x$ nor a bound on its
irrationality exponent. It concerns joint obstructions. It does not
give divergence for a specified single base in the forward case.

## 8. What a paper could claim

The elementary positive limsup is close to Bugeaud's method once the
orientation, reflected indices and disjoint blocks are supplied. The
universal divergence theorem and its digit-change version give a distinct
mathematical result beyond the checked 2012 theorem, and support a separate
paper with the two elementary converses. The decisive difference is the
exclusion of boundedly many groups on fixed-ratio windows for real orbits.
An abstract Fibonacci or generalized-plastic scheduling recursion has no
such arithmetic obstruction. No finite list of schedules could establish
this exclusion.

This is a bounded priority comparison. Searches for simultaneous digit
changes, nonzero digits and independent bases, together with an OpenAlex
forward query for [W2007777736](https://openalex.org/W2007777736), returned
ten citing records in the filtered response (the work record reported
twelve). In particular [Bugeaud–Kim (2017), Theorem 1.3](https://www.numdam.org/article/AIF_2017__67_5_2225_0.pdf)
uses an $S$-unit theorem to exclude simultaneous quasi-Sturmian expansions
via factor complexity, and Bugeaud (2018) / Bugeaud–Kaneko (2018) provide
smooth-integer context. In addition, an independent cross-provider audit
surfaced two unrefereed December 2026 ResearchGate preprints by Irina
Yaroshevskaya (*Digit Changes in Several Coprime Bases: Above and at the
Critical Ratio*, 2026-12-03, DOI `10.13140/rg.2.2.14607.21924`, missed by
the OpenAlex citation query because `referenced_works` is empty; and
*Digit Changes at the Critical Ratio*, Dec 2026) that already claim
Subspace-Theorem superlogarithmic bare digit-change counts on fixed-ratio
windows $(Y,RY]$ for pairwise coprime bases (and study $x^s=x+1$ and
non-pairwise-coprime bases). Consequently, any bare digit-change count
claim for pairwise coprime bases must be narrowed pending full-text
inspection and citation of those preprints; the clearly distinct
contributions here are (i) $s$-separated cluster packing translating
multi-base dynamics into extreme interval discrepancy $R_d(N)$ (not
merely bare change counts), (ii) the full setwise-coprime tuple theorem
($\gcd(b_1,\ldots,b_r)=1$ without pairwise coprimality, e.g. $(6,10,15)$),
(iii) the non-coprime Reverse Lemma giving $\limsup M_B=+\infty$ for
every multiplicatively independent pair such as $(6,12)$, (iv) the exact
two-tier discrepancy converses (`liminf` vs. `limsup`), and (v) the
audit and repair of Bugeaud (2012) §5 eq. (5.3). This comparison does
not establish global novelty; full-text inspection of the Yaroshevskaya
preprints, independent human review of §§6–7, and a broader priority
search should precede any external submission.

## 9. Finite certificate and verification receipt

[Exact checker](../../scripts/phase62_w1_c1_multibase_limsup_astra.py).
The script uses integers and fractions, explicit exceptions in both
execution modes, and no network, data files or random sampling.
It starts with the two orientations of $(6,12)$, then checks the following.

* Five lengths $32,80,192,512,1024$, padded (5.3), true prefixes of
  $6^{-n},12^{-n}$, reversal, all admissible tested $J$ with $t=2$,
  and samples of the reverse product estimate.
* Every unequal two-digit cylinder in bases $2$ through $16$, all $5^4$
  ordered samples on the grid of fifths for the discrepancy identity,
  and 72 packing tests with $N=8192$, six bases, three rational inputs
  and four block lengths. The independent arc check compares the full
  range of the empirical distribution function minus the identity
  (including one-sided limits) with the minimum cost over all closed
  circular arcs spanned by sample endpoints.
* All $9^3$ denominator triples of exponents $0$ through $8$ for
  $(6,10,15)$. Exact digits of $\sqrt2-1$ by integer square root test
  telescoping and the forward product bound for five pairs at five
  scales in bits. At $U=12\log2$ the true approximants for $10,15$
  coincide at $466/1125$, whereas the base-$6$ one differs. The latter
  two-base equality is allowed. The forward lemma uses a distinct pair.
* Grouping in $a=2,3,6$ with exponents $1,2,5,17$ at 46 horizons up to
  $512$. Integer bounds on the entire omitted tail certify the half-open
  test at every start. The separately computed exact gap is for the
  rational truncation. The infinite-series estimate uses the interval
  enclosures in §5.
* The doubling coefficient lies strictly between $1442/1000$ and
  $1443/1000$. The lower thousandths for $1/\log\lambda_r$ are
  $2078,3556,5013$ for $r=2,3,4$. The script brackets the roots by
  polynomial signs and the logarithms by a positive series with a
  geometric remainder.
* In a single specified Fibonacci test use $F=1,2,3,5,8,13,21,34$,
  alternating bases $3,2$ from the first term. Schedule the change at
  the least $k$ with $d^k\ge2^F$. At each horizon $h=d^k$ require
  exactly the scheduled changes through $\lfloor\log_f h\rfloor$ in
  each base $f=2,3$. Enumerating all allowed constant-run words and
  intersecting their half-open cylinders gives **4, 4, 4, 4, 0, 0, 0, 0**
  surviving cylinder pairs. A positive-length intersection contains
  irrationals. This test excludes only this particular alignment.
  Section 7 supplies the general obstruction.

Executed on Windows AMD64 with CPython 3.13.13 from the project root.

```powershell
python -I -B scripts/phase62_w1_c1_multibase_limsup_astra.py
python -I -B -O scripts/phase62_w1_c1_multibase_limsup_astra.py
```

Both exited 0 with empty stderr and identical 755-byte stdout ending
in **PASS 296474 checks**. Raw-byte SHA-256 digests follow.

| Item | SHA-256 |
|---|---|
| Script | `08f6b1fa8c362b0433ac127da7a96dc7ccd4d36d99d654c9bd35eda9d2d65e7f` |
| Stdout, both runs | `d86544ff6abf60a18eaf2ec2e55cd94761d18fb23233fa171ef0a241392ce54e` |
| Stderr, both runs | `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` |

The note's own digest is reported separately to avoid a self-reference.
