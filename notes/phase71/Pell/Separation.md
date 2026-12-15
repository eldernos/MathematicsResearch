# A multiplicative bound for the initialized pair

**Paper proof with External input.** Write $\alpha=\sqrt2$, $p+q\alpha=(1+\alpha)^\ell$, $P=pq$, $\epsilon=(-1)^\ell$, $j=\lfloor\log_3 P\rfloor$, $t=3^j$, $a=\{tp/q\}$ and $\tau=t/P$. For a fixed finite set $S$ of rational primes containing 3, let $b_*$ mean $|b|$ stripped of all prime factors in $S$. Set $0_*=1$.

**Theorem.** Fix $C,\delta>0$. For every sufficiently large $\ell$ and all integers $|b|,|c|\le P^C$, either

$$
 P\mid t(bp^2+c)
 \quad\text{or}\quad
 b_*c_*\,\|ba+c\tau\|>P^{-\delta}.
 \tag{1}
$$

The norm here is distance to the nearest integer. On a fixed rational line $(b,c)=h(B,D)$ one may replace $b_*c_*$ by $h_*$. More strongly, if $(b,c)=\sum_i h_i(B_i,D_i)$ for a fixed finite list of integer vectors and $|h_i|\le P^C$, one can replace that factor by $\prod_i(h_i)_*$, even for repeated vectors. The onset is ineffective. This is a pointwise lower bound even for moving coefficients. It provides no positive lower bound for the number of visits to a given open set.

Put $p'=p/\gcd(p,t)$ and $q'=q/\gcd(q,t)$. The exact alternative is equivalent to

$$
 p'\mid c,\qquad q'\mid\epsilon b+c .
 \tag{2}
$$

Indeed $p,q$ are coprime and $p^2\equiv\epsilon\pmod q$. Both reduced factors are $P^{1/2+o(1)}$ by the lemma below applied to $P$.

## 1. Unit coordinates

Use Schlickewei's $p$-adic Subspace Theorem in [Bilu, Theorem 2.3, p. 4](https://arxiv.org/pdf/0907.2098v1#page=4). At infinity and each prime in $S$ take a fixed basis of algebraic linear forms in $d\ge2$ variables. Integer vectors with product of all the absolute values at most their maximum coordinate norm to a fixed negative power lie in finitely many proper rational subspaces. Use $|x|_s=s^{-v_s(x)}$ at a prime $s$. This integer-vector version allows content.

Fix either parity. Set $K=\mathbb Q(\alpha)$ and $Z=(1+\alpha)^{2\ell}$. Then $\bar Z=Z^{-1}$, $P=(Z-Z^{-1})/(4\alpha)$ and $p^2=(Z+2\epsilon+Z^{-1})/4$. Thus $Z\asymp P$.

**Lemma.** At a fixed place over 3 a fixed nonzero Laurent polynomial $D$ over $K$ has $|D(Z)|_3>P^{-\eta}$ eventually for every $\eta>0$. This holds at any fixed finite place.

For fixed $m\ge1$ take the integer coordinates

$$
 1,\quad (Z^k+Z^{-k})/2,\quad (Z^k-Z^{-k})/(2\alpha)
 \quad(1\le k\le m).
 \tag{3}
$$

These are 1 and the Pell coordinates at $2k\ell$. At infinity the forms $Z^k$ for $-m\le k\le m$ are a basis with product one. At the prime replace one coordinate form by $D$ using a nonzero coefficient in this basis of integer coordinates and $m$ large enough. The other finite factors are bounded. Exponential smallness would give a fixed rational relation on infinitely many rows by the theorem, since the norm is at most $P^{O_m(1)}$. A nonzero Laurent polynomial cannot vanish at infinitely many distinct $Z$. This proves the lemma. Consequently a fixed rational function in $K(Z)$ has finite-place absolute value at most $P^{o(1)}$, by the denominator bound and the unit property of $Z$.

## 2. Exceptional relations and the actual denominator

More generally let $F_i$ be a fixed finite list of Laurent polynomials over $K$ taking integer values on these rows. For $|b_i|\le P^C$ set $u_i=t b_i$ and take a nearest integer $n$ to $\sum_i u_i F_i(Z)/P$. Write

$$
 L=n-\sum_i u_i F_i(Z)/P .
$$

We prove $L=0$ or $|L|\prod_i(b_i)_*>P^{-\delta}$ eventually. Use $F_1=p^2,F_2=1$ for (1), or $F_i=B_i p^2+D_i$ for the sum version. In particular, a difference of two powers of 3 costs **one**, regardless of the gap, by using two copies of a vector with opposite signs.

Suppose $0<|L|\prod_i(b_i)_*\le P^{-\delta}$ on infinitely many rows. Pass to fixed nonzero support, dropping zero coefficients. All coordinates have size $P^{O(1)}$ or less. There is no relation on an infinite subsequence of the form

$$
 n=\sum_i R_i(Z)u_i,\qquad R_i\in K(Z)
 \tag{4}
$$

with fixed functions. Indeed the lemma would give $v_3(n)\ge j-o(\ell)$, including $n=0$. Then $n/t$ has ordinary denominator at most $P^{o(1)}$ in lowest terms. The nonzero number

$$
 L=(t/P)\left(Pn/t-\sum_i b_i F_i(Z)\right)
$$

has absolute value at least $(1/3)P^{-o(1)}$, since the $F_i(Z)$ are integers. This contradicts the assumed saving. The comparison $t>P/3$ is crucial here.

If the $u_i$ have a nontrivial fixed linear relation over $K(Z)$ on infinitely many rows, restrict to those rows and solve for one coordinate. A nonzero pivot has at most finitely many zeros or poles. Repeat until the remaining original coordinates $u_1,\ldots,u_r$ after relabeling have no such relation on any infinite subsequence. At least one survives. By (4), the enlarged list $n,u_1,\ldots,u_r$ has the same independence. Substitution gives

$$
 L=n-\sum_{i=1}^r H_i(Z)u_i,\quad H_i\in K(Z),
 \qquad 0<|L|\prod_{i=1}^r(b_i)_*\le P^{-\delta}.
$$

Removing factors at least one only weakens the assumed upper bound.

## 3. Repeating the small form at many unit powers

Truncate the Laurent expansions of $H_i$ at infinity to fixed Laurent polynomials $G_i$ with $\sum_i|(H_i-G_i)u_i|\le P^{-\delta-1-Cr}$. This is possible because $|u_i|\le P^{C+1}$. Let $w$ bound all absolute exponents in the truncations. Thus

$$
 L'=n-\sum_i G_i(Z)u_i,\qquad
 |L'|\prod_i(b_i)_*\le 2P^{-\delta}.
$$

Choose a sufficiently large fixed $M>w$. Form the integer vector (3) with $m=M$ multiplied separately by each of $n,u_1,\ldots,u_r$. At every finite place use coordinate forms. The product there, over all primes in $S$, is at most

$$
 \left(\prod_i\frac{(b_i)_*}{|u_i|}\right)^{2M+1}.
$$

All of $t$ is removed since $3\in S$. At infinity first use all $nZ^k,u_iZ^k$ with $|k|\le M$. For $|k|\le M-w$ replace only $nZ^k$ by $L'Z^k$. These forms are independent since each replacement contains its own $nZ^k$ with coefficient one and otherwise only $u_i$ shifts. Powers of $Z$ multiply to one in each full block. With $m_0=2M+1-2w$ the combined product is at most

$$
 \left(|L'|\prod_i(b_i)_*\right)^{m_0}
 \left(|n|\prod_i(b_i)_*\right)^{2w}
 \le (2P^{-\delta})^{m_0} P^{O(w)} .
$$

The constant in the last exponent is independent of $M$. Fix $M$ making the power strictly negative. The norm is at most $P^{O_M(1)}$, so the theorem gives a fixed nonzero rational relation on infinitely many vectors. The independence of the formal Laurent basis (3) turns it into a nontrivial relation over $K(Z)$ on $n,u_1,\ldots,u_r$. This contradicts §2.

## 4. No linear-length collisions, including overlaps

Let $z=\{2a-\epsilon\tau\}$. Fix $C>0$. Among all blocks of the three ordinary ternary expansions $a,\tau,z$ starting at offsets $0\le m\le Cj$, the maximum common prefix length for two distinct (coordinate, offset) pairs is $o(j)$. The same holds for digitwise complements. This includes two offsets within the same rational expansion, even if the blocks overlap.

Indeed the three coordinate vectors are $(1,0),(0,1),(2,-\epsilon)$ on $(a,\tau)$. A match or complement of length $h$ between coordinates $v,w$ at offsets $m,n$ gives

$$
 \|3^m v\mp3^n w\|\le3^{-h}.
$$

Use two terms in §2, with coefficients $3^m,\mp3^n$ and the corresponding fixed Laurent polynomials. The product of the stripped parts is one. We check every exact-zero exception.

* For $a$ against either other coordinate, $p'\mid c$ fails since $c$ is a signed power of 3.
* For $\tau$ against $z$, $c=3^m\mp\epsilon3^n$ and $\epsilon b+c=3^m\pm\epsilon3^n$ with opposite signs. At $m=n$ one of these is twice a power of 3 and its required divisor exceeds two. Otherwise the $q'$ condition implies $q'\mid3^{2|m-n|}-1$.
* For the same coordinate at distinct offsets the denominator is $q'$ for $a$ and $p'q'$ for $\tau,z$. Again $q'\mid3^{2|m-n|}-1$ would be necessary.

The order result below excludes both remaining cases. Therefore $3^{-h}>P^{-\delta}$ for every fixed $\delta>0$ eventually, as claimed. In particular **every block of period $r<h$ satisfies $h-r=o(j)$**, with start and period bounded by $Cj$. Applying (1) only to the combined coefficient $3^r-1$ would lose a further $r$ places.

**Additional external input for exact periods.** The [Phase 58 order deduction](https://github.com/eldernos/MathematicsResearch/blob/08e3993e78bb142a4778ea21fd77c720bedaba0f/notes/phase58/w1-a2-pell-convergents-astra.md#2-how-much-of-a-pell-modulus-can-have-a-short-period) gives $\operatorname{ord}_{q'}(3)/\ell\to\infty$. Indeed $Z^2\equiv1\bmod q'$ since $(p+q\alpha)^2\equiv\epsilon\bmod q'$. If $q'\mid3^r-1$ with $1\le r=O(j)$, the finite-place common divisor of $Z^2-1,3^r-1$ contributes at least $\log q'$ using normalized absolute values. The two units have heights $O(\ell)$ and are multiplicatively independent by field norm. This contradicts [Corvaja and Zannier, Proposition 2, (2.8)](https://arxiv.org/pdf/math/0311030v2#page=7) for a sufficiently small fixed exponent.

**Transfer to the irrational.** The $z$ coordinate can be replaced by $\{2t\sqrt2\}$ at offsets $n\le(1-\kappa)j$ for any fixed $0<\kappa<1$. Its circle error there is at most $3^n/(3P)\le P^{-\kappa}/3$. A linear-length match would still give a power saving in the same two-term form, using the triangle inequality, with no assumption on continuity of digits. The comparison uses distinct pairs from the three labels as before. The two versions of $z$ at the same offset are deliberately excluded.

**Rational approximations.** If $0<|b|\le P^C$ and $q'\nmid b$, then for all integers $s$ one has $|a-s/b|>P^{-\delta}/(|b|b_*)$ eventually. In particular all partial quotients after the integer part of $a$ are $P^{o(1)}$, uniformly even on replacing $a$ by $\{3^m a\}$ for $0\le m\le Cj$. Indeed the denominator stays $q'$. For any convergent before the last, with denominator $d<q'$, the distance of $d\,3^m a$ to an integer is at most the reciprocal of the next denominator, by the consecutive-convergent determinant and bracketing. Apply (1) to $b=d\,3^m$, whose stripped part is at most $d$. Thus the ratio of successive denominators is at most $P^\delta$, which bounds the next partial quotient. Use the finite expansion with last quotient at least two.

These restrictions concern actual rational residues even beyond the range where the nearby irrational determines their trits. None controls the sign of a fixed-width return sum.
