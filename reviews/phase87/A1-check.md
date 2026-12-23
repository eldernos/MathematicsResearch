# Phase 87 A1 · Independent challenge of the binary waiting bound

**Verified for revision.** The one-run saving and the terminal singleton both hold. For the actual binary shifts of $\ln 2$ the elementary open range doubles from $\log_{36}2$ to $\log_6 2$. The published measure gives the open range up to $\log_{3.57455391}2$, in particular a hit with allowance $2^{-\sqrt N}$ for every sufficiently large $N$. These are one-sided lower thresholds. The improvement concerns accuracy. The polynomial count still has lower bound of order $\log N/\log\log N$. A1 leaves a superlogarithmic fixed-target count for $\ln 2$ unsettled.

Review base `90e2b497e79f985eae9718085112eb0fa12d9626`. I read the three blobs of `3ee49e17f5baa278b6f06e9b11ccb0a32801e646:notes/phase87/Visits` with `git show` (subtree `e5cab9904c2e0c13239be9726abba9c19c44f502`) and compared [CC-76](../../notes/phase86/Logarithm/Moving.md), [Literal](../../notes/phase86/Logarithm/Literal.md), the [previous challenge](../phase86/F-moving.md) and the separate reconstruction at `eb934fda8952948b68fa6d1bc121952894cb006d:reviews/phase87/A-blind.md`. This verdict applies to A1 at that pin, independently of the extra refinements below. **Paper proof** with a separate **External input** corollary. Cross-model review is not independent human peer review.

## Finite trajectory and endpoints

Write $w_n=2\|2^n x\|$. Folding $2y$ for $0\le y\le1/2$ gives $w_{n+1}=F_2(w_n)$ with $F_b(w)=b\min(w,1-w)$. Set $a=b/(b+1)$, $d=(b-1)/(b+1)$, $g(z)=a-dz$. The height recurrence is just $h_b(0)=a$ and $h_b(k+1)=H_b(h_{b^2}(k))$ with $H_b(z)=1-g(z)/b=a+dz/b$. Its positive slope gives strict increase by induction and $H_b(1)=1-1/(b(b+1))<1$. For $E_b(k)=1-(2h_b(k)-1)/(b-1)$, substitution gives $E_b(0)=1/(1+1/b)$ and $E_b(k+1)=(1-1/b)E_{b^2}(k)$. Thus at $b=2$ the stated product for $c_r=h_2(r)/2$ follows, starting at $1/3$.

* Split strictly left at $w<1/2$. The midpoint is right and must be last since it maps to $b/2\ge1$. An empty left run has zero cost in samples. An all-left or all-right string ends immediately after charging that run. At remaining depth zero a right value below $a$ maps above $a$, so at most the last sample can be right. Strict ceilings matter. The orbit from $3/17$ cycles in distance through $(3,6,5,7)/17$, surviving forever under a weak ceiling $c_2$.
* At positive depth put $h=h_b(k)$ and $\ell=b(1-h)=g(h_{b^2}(k-1))$. Then $1/(b+1)<\ell<1/2$. The first left after a right is in $(\ell,1/2)$ and is retained even if last. From any retained $w\in(\ell,a]$ the intermediate sample, if present, is in $[a,h)$, so the next retained value, if present, is in $(\ell,a]$. In particular $a$ is allowed and transforms to zero. Equality at $\ell$ would require a forbidden predecessor. On pairs the next retained value is $b-b^2\min(w,1-w)$, which at $w=g(z)$ equals $g(F_{b^2}(z))$ since $\min(g(z),1-g(z))=1/(b+1)+d\min(z,1-z)$. The decreasing inverse sends the first left to a **strictly right** first child. No additional left run appears.
* The inverse construction works for every depth. Lift child entries by $g$, prefix each image $w$ with $1-w/b\in[a,h)$ and use the pair identity to join adjacent pairs. The first image is left, so every lift adds one initial right singleton and doubles the length. Beginning strictly between $1/2$ and the terminal $a$, then prepending one root half-value, gives $2^r+1$ samples and $r+2$ nonempty runs. This certifies the run count only.

## Arithmetic charge and exact last step

Assume $\nu>2$ and $|x-P/Q|>Q^{-\nu}$ for all integers $P$ and $Q\ge Q_0\ge1$, allowing unreduced fractions. Take $p\ge\lceil\log_2 Q_0\rceil$. At depth $i$, $u=2^i$, $b=2^u$. On a branch of length $m\ge2$ starting at $v$, distance to its fixed point $0$ or $a$ expands by $b^{m-1}$ through the last sample. Each inverse $g_B$ contracts and adds at most a factor $B+1$ to the denominator. Their product including the current factor telescopes to $2^{2u}-1$. Undo the factor two and the nearest-integer sign at time $v$. This gives

~~~math
Q=2^{v+1}(2^{2u}-1)\ge 2^p,\qquad
|x-P/Q|\le 2^{-v-1-u(m-1)}.
~~~

Hence $v+um<\nu v+(2\nu+1)u+\nu-1\le\nu v+Du$ for $D=3\nu+1$. For $m=0,1$ the last strict bound follows from $v\ge0,D>1$. The same cutoff works for all $i$, even when the reduced fraction has a small denominator.

The next time is $v+um$, exactly one **old** spacing beyond the last right sample. Retaining it and every other sample leaves a full progression through $t$. At exhaustion $0\le t-(v+(m-1)u)\le u-1$ for the final nonempty run, so $t+1\le v+um$. This includes an unpaired intermediate sample. For example the folded prefix $(41,18,36)/50$ at $r=2$ ends one original step past its sole child sample.

After the root left run bound the next time by $V_0=\nu p+D$, then $V_{i+1}=\nu V_i+D2^i$. These bounds increase and cover early exhaustion, even before any right sample. Solving gives

~~~math
V_j=\nu^{j+1}(p+C_\nu)-D2^j/(\nu-2),\qquad
C_\nu=\frac{D(\nu-1)}{\nu(\nu-2)}.
~~~

Thus $t+1\le V_{r+1}$ as requested. The terminal right run has at most one sample, so actually
$t+1\le V_r+2^r=\nu^{r+1}(p+C_\nu)-(D/(\nu-2)-1)2^r<\nu^{r+1}(p+C_\nu)$.
This includes $r=0$ and $p=0$ if allowed. At six $C_6=19\cdot5/24=95/24<4$. The requested $6^{r+2}(p+4)$ is safe. The sharper proof does not depend on any smaller denominator from the blind reconstruction.

## Two independent inputs for the logarithm

**Paper proof without the prime number theorem.** For the factorial quotient $B_m$ in the note, nesting the integer floors at a prime power $d$ gives the valuation summand $f(a)=a+\lfloor a/30\rfloor-\lfloor a/2\rfloor-\lfloor a/3\rfloor-\lfloor a/5\rfloor$, $a=\lfloor m/d\rfloor$. Its increment over 30 is $30+1-15-10-6=0$. On residues 1 through 29 it is at least $a/30>0$, hence at least one. Residue zero contributes zero. Every prime power in $(\lfloor m/6\rfloor,m]$ therefore contributes at least once and all smaller powers are covered by the smaller lcm. This proves $L_m\mid B_m L_{\lfloor m/6\rfloor}$.

Integral comparison for $\log(m!)$ costs $O(\log(m+1))$ including floor errors. The linear coefficient in $\log B_m$ is $\lambda=(15\log 2+10\log 3+6\log 5-\log 30)/30$. Iterating costs $O(\log^2(m+1))$ and gives leading coefficient at most $6\lambda/5<\log(31/10)$ by the exact power comparison in the checker.

For $K(z)=3-z-2/z$, $K(\sqrt2)=3-2\sqrt2$ lies strictly between $1/6$ and $172/1000$ and is the maximum on $[1,2]$. Negative Laurent degree $-i$ requires at least $i$ factors of $-2/z$, clearing $2^i$ on integration against $dz/z$. Thus $I_m=A\ln 2+B/L_m$, $|A|\le(3+1+2)^m$ and $I_m\gg6^{-m}$ on a fixed neighborhood. With $m=\lceil(8/7)\log_2 Q\rceil$ the upper geometric factor is $2^{7/8}(31/10)(172/1000)<1$. Eventually $0<QL_mI_m<1/2$. Its distance to $L_m AP+QB$ is at least $QL_mI_m$, so $|\ln 2-P/Q|\gg36^{-m}\gg Q^{-(8/7)\log_2 36}$. The ceiling costs at most a factor of 36. Since $36^8<2^{42}$, the strict exponent six follows uniformly in $P$.

**External input.** I checked [Marcovecchio, Acta Arith. 139 (2009), printed p. 147, Theorem 1.1, display (1)](https://www.impan.pl/shop/publication/transaction/download/product/82234#page=1), DOI 10.4064/aa139-2-5. The printed bound is strictly $\mu(\ln 2)<3.57455391$. The definition immediately above uses every positive excess and all integer numerators and sufficiently large integer denominators, with a strict lower bound. The difference between this decimal and the measure is a valid excess. No coprimality, smoothness, effective numerical cutoff or unrefereed input is needed. Since $3.57455391<4$, the square-root example is interior. I checked the published statement and its application, without re-proving the source theorem.

## Deadlines and the two literal heads

For $s=2^r$, $q=2^{-s}$, the remaining infinite product is positive by summability, at most $1-q<1/(1+q)$ and at least $(1-q)(1-q^2/(1-q^2))$. Subtracting gives $0<\theta-c_r\le P_r q^2/(2(1+q))<q^2$ with $P_r=\prod_{j<r}(1-2^{-2^j})$. The least dyadic $s\ge1+\log_2(1/\epsilon)$ is strictly below twice that argument. Thus the loss is below $\epsilon^2/4\le\epsilon/4$ for $0<\epsilon\le1$.

Freeze this depth at $N$. Even with $R=\nu^{r+2}=\nu^2s^{\log_2\nu}$ and integer $p_0\ge\max(1,\lceil\log_2 Q_0\rceil,C_\nu)$, each $[p_j,p_{j+1})$ with $p_{j+1}=\lceil3Rp_j\rceil$ contains a hit. Otherwise $p_{j+1}<R(p_j+C_\nu)\le2Rp_j$. Since $p_{j+1}\le4Rp_j$, at least $\lfloor\log(N/p_0)/\log(4R)\rfloor$ windows end by $N\ge p_0$. An endpoint equal to $N$ is allowed and an unfinished window contributes nothing. Fixed depth gives $\gg\log N$. With $\epsilon=N^{-A}$, $A>0$ fixed, the denominator is $O_{A,\nu}(\log\log N)$. With $\epsilon=2^{-N^\delta}$ the first rounded endpoint is $o(N)$ for $0<\delta<1/\log_2\nu$. No uniformity as $\delta$ varies is asserted.

On $[1/3,1/2]$ the triple distance is $3y-1$ by reflection about an integer, including both endpoints. This gives $61/257$ at $106/257$. The [frozen interface](../../notes/phase86/Logarithm/Interface.md) calls the start limit $M$ and the odd cut $R$. In A1 these are $N=3^j$ and $M=N+2\lfloor N/24\rfloor$. The binary cut $U=\lceil M\log_2 3\rceil$ gives $2^{-U}\le3^{-M}$ with the required direction. The binary tail is strictly below $2^{-U}/(U+1)$. The odd tail is strictly below $2\cdot3^{-M-2}/((M+2)(1-1/9))=3^{-M}/(4(M+2))$. Both heads underestimate. Multiplication by $k2^n$ for $k=1,3$ and $n<N$ costs less than $3(2/3)^N/M<\epsilon/2$ eventually in either regime. Distance to the integers is 1-Lipschitz. Adding that loss to $\epsilon/4$ and $3\epsilon/4$ stays below $\epsilon$ and $3\epsilon$ respectively. This transfers every selected start to both heads with both multipliers.

## Comparison and limits

The blind note independently puts the child at $v+um$. It also looks back from depth $i$ at $v$ to $q=v-2^i+1\ge p$. Each retained point has a right predecessor at the parent spacing, giving the affine lift $H_b$ there. The lookback sums to $2^i-1$. Thus for $b=2^{2^i}$ the centre at $q$ is $c_i$, with denominator dividing $b+1$ since $2c_i=1-\prod_{j<i}(2^{2^j}-1)/(b+1)$. This explains its smaller denominator $2^q(b+1)$. Its stronger terminal assertion also checks out. With $D_i$ the product of earlier contractions and $L_i$ the corresponding composition of $H$ maps, a right sample $z$ at $v$ gives $2y_{v+1}=1-2D_i(z-1/2)=L_i(F_b(z))$ by the affine formulas. At depth $r$ this exceeds $L_r(a)=2c_r$, forcing $t=v$ if reached. A1 only needs $t<v+2^r$. The blind note's integer envelopes and prime-number-theorem optimization are separate from this verdict.

The first obstruction at $\delta=\log_\nu2$ **for the same fixed input exponent** is that the rounded deadline loses the little-oh saving. This is no impossibility result. In fact each named numerical endpoint can separately be included by changing the exponent. For six choose any $\nu'$ strictly between $(8/7)\log_2 36$ and six. For the published decimal choose $\max(2,\mu(\ln2))<\nu'<3.57455391$. In either case $\log_\nu2<\log_{\nu'}2$. This optional consequence needs no change to the stated open ranges.

For the GF-28 control the next binary one is one place ahead precisely at $2^j-1$, where the distance tends to $1/2$. All other late starts have fractional part at most $1/4+o(1)$. Hence there are $\log_2 N+O_c(1)$ hits at each fixed $1/3<c<1/2$. For the least dyadic $D'$ with $2^{D'}>4Q$, the odd truncation numerator prevents equality to $P/Q$. Subtracting the tail below $1/(2Q2^{D'})$ from separation at least $1/(Q2^{D'})$ gives error greater than $1/(32Q^3)$ since $2^{D'}\le(4Q)^2$. This suffices for both exponents. It obstructs a universal superlogarithmic count from these hypotheses alone. No sharpness for the moving count, crossing of $\theta$, density or digit law follows.

## Finite certificate and replay

LF SHA-256 of the pinned blobs, in order `README.md`, `checker.py`, `expected.txt`, is

~~~text
0c8816708202b62bbbb9b68c5f32783d8cd13a6c39125911c4308b41777ea3fc
cfcce716d608240d7b63f11323c79bdc2f7b123deb4b9580fd570f2cdc55e7f5
eb51a59bbe8c22247da8469faab6df9027318828e0ed5d970d43508b7e374547
~~~

The checker raises on failure even under optimization. It checks the weaker unfolded radius, not the extra factor one half, and exercises rounded first deadlines. I independently generated the grid by taking $x=a/(2q)$ and computing distances directly by modular doubling up to the first forbidden value or 60 samples. I recovered each depth coordinate from $1/2+(-1)^i(2y_n-1/2)/D_i$ and checked the earlier-index identity, integral numerator, the stronger radius and $v=t$ at full descent. For the designs I composed $H_b$ on the specified terminal singleton and tested both initial choices at depths 0 through 5. The independent calculation passed with counts 1434, 1476, 1477, 1478, 1478 for denominators 257, 509, 1024 combined at each depth, total 7343. These are one maximal capped prefix per surviving seed and depth. The depth-five design with leading left has 33 samples and seven runs. These are finite controls only.

~~~sh
pin=3ee49e17f5baa278b6f06e9b11ccb0a32801e646
d=$(mktemp -d)
for f in README.md checker.py expected.txt; do git show "$pin:notes/phase87/Visits/$f" > "$d/$f"; done
cd "$d" && sha256sum README.md checker.py expected.txt
python3 -I -B checker.py > normal && cmp normal expected.txt
python3 -I -B -O checker.py > optimized && cmp optimized expected.txt
~~~

**Hail replay passed.** After an SSH banner timeout, I transferred the exact Git bytes over SSH and verified all three hashes on Hail with Python 3.14.4 available. In separate clean directories both commands above exited zero and both outputs matched `expected.txt` byte for byte by `cmp` and SHA-256. The independent calculation also passed in both isolated modes with identical output. A supplemental local Windows check matched after CRLF normalization. The Hail comparisons used no normalization.
