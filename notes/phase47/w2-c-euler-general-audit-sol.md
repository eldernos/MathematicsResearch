# Euler cube coverage across radices and starting phases

Phase 47, Wave 2, Lane W2-C-Gen (Codex/Sol). The arguments below are **Paper proofs**, with Jacobi's identity as **External input** and the replay labeled **Finite certificate**. Cross-model review is not independent human peer review. The arithmetic research engine catalogue reported a missing data root and no available databases.

Let $E_b=\prod_{m\ge1}(1-b^{-m})$ for an integer $b\ge2$. For every stride $r\ge1$ and starting phase $0\le a<r$, all words of length $L$ occur on that phase in a prefix of $E_b^3$ of length at most $C_{b,r}^2b^{2L}$, and any prefix covering them has length at least $c_b b^{2L}$. Both constants are explicit in §2. In base 3 the normalized thresholds have sharp limits $9/32$ for even $L$ and $81/200$ for odd $L$. In base 2 with stride $r=2$ or $4$, the normalized threshold tends to $r^2/2$ on each phase. [Lane C proof](w1-c-euler-cube-coverage-sonnet.md) · [Integer replay](../../scripts/phase47_w2_c_euler_general_sol.py)

## 1. Digit blocks in every radix

Write $X=E_b^3$ and $T_n=n(n+1)/2$. The block with index $n\ge1$ consists of digits $T_{n-1}+1$ through $T_n$ in the greedy base-$b$ expansion of $X$. The product has $0<X<1$ since each factor is positive and the sum of their deviations from 1 converges. **External input.** Jacobi's identity gives the series in the first display below. To see the exact normalization, differentiate the product and the sine series for $\theta_1$ at zero with $q=b^{-1/2}$, then divide by $2q^{1/4}$. [DLMF 20.5.1](https://dlmf.nist.gov/20.5.E1) · [DLMF 20.2.1](https://dlmf.nist.gov/20.2.E1)

```math
X=\sum_{n\ge0}(-1)^n(2n+1)b^{-T_n},\qquad
A_n=\begin{cases}
2n & n\text{ even},\\
-(2n+1) & n\text{ odd}.
\end{cases}
```

**Block theorem.** For $b\ge3$ the block formula holds for every $n\ge1$, and for $b=2$ it holds for every $n\ge2$. The block is the $n$-digit expansion of $A_n\bmod b^n$, padded with leading zeros. An interior word of width $L\ge1$, ending at $J=T_n-h$ with $0\le h\le n-L$, has code $\lfloor A_n/b^h\rfloor\bmod b^L$. In base 2 the initial digit is zero.

*Proof.* In $b^{T_n}X$, the earlier terms are integer multiples of $b^n$. The tail after term $n$ begins with sign $(-1)^{n+1}$, is strictly alternating in decreasing magnitude, and has magnitude strictly below $(2n+3)b^{-(n+1)}$. In fact $(2m+3)/(2m+1)<b^{m+1}$ for $m\ge1$, and the bound decreases in $n$ starting at $n=1$. Its first applicable values are at most $5/9<1$ for $b\ge3,n=1$ and $7/8<1$ for $b=2,n=2$. Therefore the floor of the coefficient plus the tail is $2n$ in even blocks and $-(2n+1)$ in odd blocks. For every real $y$ and positive integer $q$, $\lfloor y/q\rfloor=\lfloor\lfloor y\rfloor/q\rfloor$, by Euclidean division of $\lfloor y\rfloor$, including for negative $y$. Apply this with $q=b^h$. The earlier terms remain multiples of $b^L$ since $h+L\le n$, which gives the code formula. Taking $h=0,L=n$ gives the whole block. In base 2 the second and third partial sums bound $X$ strictly between $1/64$ and $1/8$, so $d_1=0$. In block 2 the residue is $4\bmod4=0$, giving `00`. For $b\ge3$, block 1 is $-3\bmod b$, including digit 0 in base 3.

In every valid block one can also use the positive coefficient $2n$. For even $n$ the code is $\lfloor 2n/b^h\rfloor\bmod b^L$. For odd $n$ the code is $b^L-1-(\lfloor 2n/b^h\rfloor\bmod b^L)$, since $\lfloor-(2n+1)/q\rfloor=-1-\lfloor2n/q\rfloor$ for every positive integer $q$. Thus, once $2n<b^{n-s}$, the first $s$ digits of block $n$ are all 0 for even $n$ and all $b-1$ for odd $n$.

## 2. Effective coverage in radix $b$ at stride $r$

A start $j$ reads digits $j+1,\dots,j+L$, and is eligible on phase $a$ when $j\equiv a\pmod r$. Let $U_{b,r,a}(N)$ be the largest positive $L$ for which every length-$L$ word has an eligible start $0\le j\le N-L$, with value zero if there is no such positive $L$. Let $N_{\min}^{(b,r,a)}(L)$ be the least such prefix length for width $L\ge1$. Coverage is monotone in $N$ and downward closed in $L$ because one may extend a shorter word on the right and keep its start. Write $U_b$ and $N_{\min}^{(b)}$ for $r=1,a=0$.

### Covering bound

Fix a class $c$ with $0\le c<2r$. At $n\equiv c\pmod{2r}$, the parity is fixed and $T_n\equiv T_c\pmod r$. Indeed $T_{n+2r}-T_n=r(2n+2r+1)$. For an interior end $J=T_n-h$, eligibility requires $h\equiv T_c-a-L\pmod r$.

Let $G$ be the product of the full prime powers in $4r$ whose primes divide $b$, with the empty product equal to 1. Let $h_0$ be the least nonnegative integer with $G\mid b^{h_0}$. Choose $h_c$ in $[h_0,h_0+r-1]$ with the required residue. More generally any $h\ge h_0$ with that residue works. Then $\gcd(4r,b^{h+L})=G$. Let $n_*$ be the smallest positive index in the class with $n_*\ge L+h$, and require $n_*\ge2$ if $b=2$. When $b=2$, $h_0\ge2$ so the latter requirement is automatic.

Over any $P=b^{h+L}/G$ consecutive indices of this class, the signed coefficients $A_n$ have step $4r$ or $-4r$. Their residues modulo $b^{h+L}$ are exactly one complete coset modulo $G$. Each cylinder $[vb^h,(v+1)b^h)$, for $0\le v<b^L$, contains $b^h/G$ elements of that coset. Membership in the cylinder gives precisely code $v$, since adding a multiple of $b^{h+L}$ to the coefficient changes its floored quotient by a multiple of $b^L$. This proves coverage, including both extreme codes, by the last index $n_*+2r(P-1)$. A phase-dependent effective upper bound is

```math
N_{\min}^{(b,r,a)}(L)
\le \min_{0\le c<2r} T_{\,L+h_c+2r b^{h_c+L}/G-1}.
```

Here the first index is at most $L+h_c+2r-1$. With $H=h_0+r-1$ and $C_{b,r}=2r b^H/G+H+1$, the last index plus 1 is at most $L+H+2r b^{H+L}/G\le C_{b,r} b^L$. Hence the prefix bound $C_{b,r}^2 b^{2L}$ holds in all phases. This is the progression of Phase 46 Theorem 11 with its period retained explicitly as $L$ grows. The fixed-word count in that theorem has an $L$-dependent error. [Phase 46 Theorem 11](../phase46/w1-a-digit-recurrence-sol.md#a6-quantitative-occurrence)

For example, when $(b,r)=(2,3)$, $G=4$, $h_0=2$, and $T_c\bmod3$ takes only 0 and 1. For $p=a+L\bmod3$ equal to 1 or 2, take $h=2$ with class $c=0$ or 4 respectively. For $p=0$, take $h=3$ and $c=0$. The periods are respectively $2^L$ and $2^{L+1}$ indices in one class, corresponding to block-index spans bounded by $6\cdot2^L$ and $12\cdot2^L$. These are constructive bounds. The measured phases can also use the smaller offsets and seams.

### Necessary prefix length

For binary, take $c_2=1/8$. At $L\ge6$, the proof in §5 gives the necessary depth $T_{M-18}-2$ with $M=2^L$, and $M-18\ge M/2+2$ gives $T_{M-18}-2\ge M^2/8$. At $L\le3$, the start count gives $N\ge2^L\ge4^L/8$. At $L=4$ the first 31 digits from the block formula are `0000011000101010011001110001000` and omit `1011`, so $N\ge32$. At $L=5$ use $w_{5,2}=\texttt{01011}$. Parts (a) and (b) of Proposition 5 as proved below apply to this word. The positive leading run has length 1 and no odd $n\ge7$ has so short a leading run, so there is no seam hit. The first end is $T_{22}-2=251\ge4^5/8$.

For $b\ge3$, take the $b^{L-2}$ words beginning and ending in digit 1, with $L\ge6$. Call an end in block $n$ a seam end if the window begins before that block, and let $s$ be the number of digits read in the last block. Then $1\le s\le L-1$, even for windows crossing several boundaries. For $n\ge2L+4$,

```math
2n+1\le2^{n-L}\le b^{n-L}.
```

The first inequality holds at $n=2L+4$ since $4L+9\le2^{L+4}$, and doubling the right side preserves it. Thus a seam in any such block ends in digit 0 or $b-1$. There are at most $(L-1)(2L+3)$ earlier seam ends. This is smaller than $b^{L-2}$ at $L=6$ since $75<81$, and the ratio of successive polynomial counts is less than 3 for $L\ge6$. At least one chosen word therefore has no seam occurrence anywhere.

Put $M=b^L$. If $n<M/(2b)$, the interior positive quotients are smaller than $M/b$. In odd blocks their complements are at least $M-M/b$, hence at least $2M/b$. A code starting with digit 1 lies in $[M/b,2M/b)$, so the word without seam occurrences needs a block $n\ge M/(2b)$. With $m=\lceil M/(2b)\rceil\ge2$, its end is at least $T_{m-1}+1\ge m^2/4\ge M^2/(16b^2)$. For $L\le5$, at least $b^L$ eligible starts are necessary and $N\ge b^L\ge b^{-5}b^{2L}$. Since $b^3\ge27>16$, we can use $c_b=b^{-5}$ for every $L\ge1$ when $b\ge3$. The unrestricted necessary bound also applies on each phase.

### Coverage lengths and grouped radix

For every integer $N\ge1$ the two prefix bounds give

```math
\tfrac12\log_b N-\log_b C_{b,r}-1
\le U_{b,r,a}(N)
\le \tfrac12\log_b N+\tfrac12\log_b(1/c_b).
```

For the left inequality take the floor of $\tfrac12\log_b N-\log_b C_{b,r}$ when it is positive, and use $U\ge0$ otherwise. For the right inequality apply the necessary bound at $L=U$ when $U\ge1$. For $B=b^r$, let $U^{(B)}$ denote coverage of the same number $E_b^3$ written in radix $B$. Each base-$B$ digit groups exactly $r$ base-$b$ digits, and greedy floors agree at group boundaries. Thus

```math
U^{(B)}(N')=\left\lfloor U_{b,r,0}(rN')/r\right\rfloor,\qquad
N_{\min}^{(B)}(K;E_b^3)=\left\lceil N_{\min}^{(b,r,0)}(rK)/r\right\rceil.
```

Here the grouped version has the explicit lower additive constant $\tfrac12\log_B r-(\log_b C_{b,r}+1)/r-1$ and the upper additive constant $\tfrac12\log_B(r/c_b)$ relative to $\tfrac12\log_B N'$. Coverage of $E_B^3$ itself follows by taking $b=B$ and stride 1 in the main bound.

## 3. Sharp ternary oscillation

Let $M=3^L$, $v$ be the word code, $w=M-1-v$, and $x=v/M$. The possible interior hits with offset $h$ come from intervals

```math
[3^h(u+jM),\,3^h(u+jM+1)),\qquad j\ge0,
```

for the integer $2n$, with $u=v$, $2n\equiv0\pmod4$ in even blocks, and $u=w$, $2n\equiv2\pmod4$ in odd blocks. For $h=0$ the required wrap $j$ is unique modulo 4. For $h=1$ the interval with $j=0$ contains three integers, so eligibility is decided by its one missing residue modulo 4. The following table lists the least wraps for $h=0$ and whether $h=1,j=0$ works. At $h=2,j=0$ both parities always admit an integer, since the interval contains nine integers.

| $M\bmod4$ | $v\bmod4$ | Least even, odd wraps at $h=0$ | Even, odd at $h=1,j=0$ |
|---|---|---|---|
| 1 | 0 | 0, 2 | yes, yes |
| 1 | 1 | 3, 3 | yes, yes |
| 1 | 2 | 2, 0 | yes, yes |
| 1 | 3 | 1, 1 | no, no |
| 3 | 0 | 0, 0 | yes, yes |
| 3 | 1 | 1, 3 | yes, no |
| 3 | 2 | 2, 2 | yes, yes |
| 3 | 3 | 3, 1 | no, yes |

**Covering side.** First take $v,w\ge2(L+2)$, so all candidates with $h\le2$ are interior. A candidate with $h$ and $j$ gives block index $n=3^h(u+jM)/2+O(1)$, uniformly for $h\le2$. Replacing $w/M$ by $1-x$ changes these estimates by $O(1)$ in $n$. For even $L$, the classes 0 and 2 each have a no-wrap $h=0$ hit, at cost at most $M/2+O(1)$. For class 1, use the smaller of the two no-wrap $h=1$ costs, whose scale is $\min(3x,3(1-x))/2\le3/4$. Class 3 uses the two $h=0$ costs, with scale $\min(1+x,2-x)/2\le3/4$. For odd $L$, classes 0 and 2 use their available no-wrap hits at $h=0$ and $h=1$, respectively, at cost at most $3M/4+O(1)$. Class 1 uses even $h=0,j=1$ or odd $h=2,j=0$, with scale $\min(1+x,9(1-x))/2\le9/10$. Class 3 uses the reflected pair, with scale $\min(2-x,9x)/2\le9/10$.

For the omitted codes take the parity with $u=\min(v,w)$ and choose $h$ least with $p=3^h\ge16(L+4)$. Then $h\le L+4$ since $3^{L+4}\ge16(L+4)$, and $p<48(L+4)$. The top half of $[pu,p(u+1))$ contains four consecutive integers and begins at $pu+\lceil p/2\rceil$, so one finds $2n$ of the required residue with $n\ge p/4\ge L+h$. This costs $O(L^2)$ blocks because $u<2(L+2)$. Hence the covering block indices are bounded by $\lambda_L M+O(L^2)$ with $\lambda_L=3/4$ for even $L$ and $9/10$ for odd $L$.

**Necessary side.** Use words with last digit 1, so only the at most $(L-1)(2L+3)$ early ternary seam ends from §2 could hit them. For even $L$, choose $v\equiv7\pmod{12}$ within $12((L-1)(2L+3)+2)$ of $M/2$ and exclude the codes hit at those early seams. For odd $L$, choose $v\equiv1\pmod{12}$ within the same distance of $4M/5$, excluding the same number of codes. For all sufficiently large $L$, an interval of that radius around the center contains more candidates in the given class than the number excluded, and lies inside $[0,M)$ eventually.

In the even case, $v\equiv3\pmod4$ and $x=1/2+O(L^2/M)$. The two $h=0$ wraps are 1, giving $n\ge3M/4-O(L^2)$. At $h=1$ both choices need $j\ge1$, and at $h\ge2$ the lower bound $2n\ge9\min(v,w)$ suffices. In the odd case, $v\equiv1\pmod4$ and $x=4/5+O(L^2/M)$. At $h=0$ the wraps 1 and 3 give $n\ge9M/10-O(L^2)$. At $h=1$ the even choice has $2n\ge3v$ and the odd choice needs $j\ge1$, giving $2n\ge3(w+M)$. At $h\ge2$ both satisfy $2n\ge9\min(v,w)$, giving $n\ge9M/10-O(L^2)$. This excludes every earlier interior hit and treats all seams by construction.

The last available end in block $n$ is $T_n$, and the first is $T_{n-1}+1$. Consequently the sharp parity-dependent thresholds are

```math
N_{\min}^{(3)}(L)=
\begin{cases}
\dfrac{9}{32}\,3^{2L}+O(L^2 3^L) & L\text{ even},\\
\dfrac{81}{200}\,3^{2L}+O(L^2 3^L) & L\text{ odd}.
\end{cases}
```

Both leading constants are sharp. They yield the optimal lower and upper limits of $N_{\min}^{(3)}(L)/3^{2L}$, and explain why the finite ratios in Lane C approach different values. The difference $U_3(N)-\tfrac12\log_3 N$ decreases on each interval $[N_{\min}^{(3)}(L),N_{\min}^{(3)}(L+1)-1]$ for all sufficiently large $L$, since the threshold asymptotics make successive thresholds strictly increasing. Its limiting upper endpoint is $\tfrac12\log_3(32/9)$ from the even-width threshold. Its limiting lower endpoint is $-1+\tfrac12\log_3(200/81)$ from the last prefix before the next odd-width threshold.

## 4. Sharp binary alignment for strides 2 and 4

Fix $r\in\{2,4\}$ and write $M=2^L$, $p=a+L\bmod r$, and $H=\log_2(4r)$. For every fixed $h$, precisely one even and one odd class of $n\bmod 2r$ satisfy $T_n\equiv p+h\bmod r$. For even $n=2i$, the triangular index is $i(2i+1)$, and for odd $n=2i+1$ it is $(2i+1)(i+1)$. The differences at $i,i'$ factor as $(i-i')(2i+2i'+1)$ and $(i-i')(2i+2i'+3)$ respectively. The second factors are odd, so each map permutes residues modulo $r$.

For $h=H$ the interval $[4r u,4r(u+1))$ contains precisely one admissible $2n$ in the chosen parity class, where $u=v$ for even blocks and $u=M-1-v$ for odd blocks. Pick the parity for $u=\min(v,M-1-v)$. If $u\ge L+H$, then $n\ge L+H$ and $n<rM+2r$. For $u<L+H$ choose $h$ least with $2^h\ge16(L+H+4)$. The upper half of the cylinder $[2^h u,2^h(u+1))$ contains an admissible $2n$ in the required phase and parity, since its length is at least $4r$ and the eligible coefficients step by $4r$. It gives $n\ge 2^{h-2}\ge L+h$, using $h\le L+H+4$. This costs $O_r(L^2)$ blocks. All words therefore occur by block $rM+O_r(L^2)$.

For necessity, at a fixed $h<H$ each eligible class contributes just one residue of the code modulo $4r/2^h$, once $L\ge H$. For each $p$, the following residue $v\bmod 4r$ misses every such class. Entries can be checked by evaluating $\lfloor A_c/2^h\rfloor$ at the two eligible classes $0\le c<2r$. The signed formula here is used for arithmetic residues, including $c=0$.

| $r$ | $p=0$ | $p=1$ | $p=2$ | $p=3$ |
|---|---|---|---|---|
| 2 | 5 | 6 | | |
| 4 | 5 | 11 | 6 | 6 |

For residue 5 or 6 the suffix is `101` or `110`. For residue 11 modulo 16 the suffix is `1011`. All these suffixes exclude seams in blocks $n\ge2L+4$. Such seams read constant digits in the incoming block, and for $s=1$ they end in `010` or `001`. For $\texttt{1011}$, any seam with $s\ge2$ in an odd block ends in `11`, giving suffix `0011` ($s=2$, since the preceding even block ends in `00`), `0111` ($s=3$, preceding even block ends in `0`), or `1111` ($s\ge4$) — never `1011`. Exclude the at most $(L-1)(2L+3)$ earlier seam ends. In the required residue class there is a remaining code within $4r((L-1)(2L+3)+2)$ of $M/2$ for all sufficiently large $L$. Its interior hit requires $h\ge H$, so

```math
2n\ge2^H\min(v,M-1-v)=2rM-O_r(L^2).
```

This proves $N_{\min}^{(2,r,a)}(L)=\tfrac12r^2 4^L+O_r(L^2 2^L)$, uniformly in phase. Since the unrestricted threshold is $\tfrac12 4^L+O(2^L)$ by Lane C's sandwich, the depth ratio tends to $r^2$. On the $\tfrac12\log_2 N$ scale the transition shift is $\log_2 r$.

## 5. Independent audit of Lane C

**Verdict.** Theorem 1, the coverage sandwich of Theorem 2, and the displayed bounds of Corollary 3 pass. The main proof repair is in Proposition 5(b). It also lowers Proposition 5's common threshold from $L=16$ to $L=6$. The stated density of type A and the introductory error description require correction. The details and severities follow. [Lane C proof](w1-c-euler-cube-coverage-sonnet.md)

### Theorem 1 and Lemmas 2–3

**PASS.** Section 1 checks the exact tail signs and cutoff, the separate initial digit, and block 2. At $n=3$, $2n=6<8$ and $2n+1=7\le8$, so the padded-form description starts there. The inequality $2n<2^n$ persists by doubling, and the odd block is the complement of the zero-padded $2n$.

**PASS with a minor scope clarification.** For $h=0$, the even coefficient is divisible by 4 and the odd coefficient is 1 modulo 4. For $h=1$ the values $n$ and $-(n+1)$ are both even. The statements involving a code modulo 4 use $L\ge2$. For $h=g+2$, in even block $2i$ the positive quotient is $\lfloor i/2^g\rfloor=t$, and in odd block $2i+1$ the positive quotient is $\lfloor(4i+2)/2^{g+2}\rfloor=t$. The codes are $t\bmod2^L$ and $(-1-t)\bmod2^L$ respectively. The even case of the lemma's “code $t$” needs the indicated reduction for unrestricted $t$. For prefix `10` the even quotient must be at least $2^{L-1}$, giving $n\ge2^{h+L-2}$. In an odd block put $z=\lceil(2n+1)/2^h\rceil$. Its residue is in $(2^{L-2},2^{L-1}]$, so $z\ge2^{L-2}+1$. This yields $2n+1>2^{h+L-2}$ and $2n\ge2^{h+L-2}$.

**PASS for $L\ge3$.** The binary length $\ell_n$ of $2n$ gives leading run length $n-\ell_n$, nondecreasing because $\ell_{n+1}-\ell_n$ is 0 or 1. At $n=7$ the run has length 3. The exact condition for a leading constant prefix of length $s$ is $2n<2^{n-s}$ in either parity, which is equivalent to $2n+1\le2^{n-s}$ in the odd case. Put $k=\lceil\log_2(4L)\rceil$. The inequality $k\le3L-1$ follows from $4L\le2^{3L-1}$ by induction from $L=1$. At $n=L+k$ we have $2n+1\le8L-1<2^{k+1}$, and the right-hand side of $2n+1\le2^{n-L+1}$ doubles with each successive $n$. This proves the claimed $n_0(L)$ for all $s\le L-1$. At $s=1$, the previous two digits are `01` for an even incoming block and `00` for an odd one, and the next digit is respectively `0` and `1`. The resulting suffixes are `010` and `001`. At $s\ge2$ the last two digits agree. The $s=1$ three-bit formula requires $L\ge3$. For purposes of the suffix exclusion a window may cross multiple earlier boundaries.

### Proposition 4, all nine rows

**PASS.** Put $M=2^L$. The first two rows give $n=2v$ with $L+2\le n\le M-12$, and $n=2t+1$ with $t=M-1-v\ge\sigma$ and $L+2\le n\le M-11$. Both offsets are 2, and Lemma 2 gives the required codes. The cutoffs partition the code range into the two extreme rows, these two intervals, and the ten middle codes.

For the small and large rows the common offset is $g+2$. Their minima are $2^{g+1}-2$ and $2^{g+1}-1$, which are both at least $L+g+2$. Their respective maxima are $\tau2^{g+1}-2$ and $\sigma2^{g+1}-1$. The exact small-width checks are

| $L$ | $g$ | Small maximum | Large maximum | $2^L-11$ |
|---|---|---|---|---|
| 8 | 3 | 78 | 79 | 245 |
| 9 | 3 | 94 | 79 | 501 |
| 10 | 4 | 190 | 191 | 1013 |
| 11 | 4 | 222 | 191 | 2037 |
| 12 | 4 | 222 | 223 | 4085 |
| 13 | 4 | 254 | 223 | 8181 |
| 14 | 4 | 254 | 255 | 16373 |

For $L\ge14$, minimality gives $2^g<L+g+3$, and $g\le L$ since $2^{L+1}\ge2L+4$. The note's stated majorant $4(L+4)(L+g+3)$ is at most $4(L+4)(2L+3)<2^L-11$. For the strict inequality, check $L=14$ and use that each step increases the polynomial by a factor less than 2 while $2^L-11$ more than doubles.

For $d=-4,-2,0,2,4$, $n=v$ is even with $L+1\le n\le M/2+4\le M-11$ and $h=1$ gives $v$. For $d=-3,1$, $n=(M-v-1)/2$ is the odd index $M/4+1,M/4-1$, respectively. Both lie in $[L,M-11]$ for $L\ge8$, and $h=0$ gives $v$. For $d=-5$, $n=M-10\ge L+2$ and $h=2$ gives $v$. This row uses the unique latest end *of the table*.

For $d=-1$, block $n=2L+1$ is odd, begins with $L-1$ ones since $2n+1=4L+3\le2^{L+2}$, and follows an even block ending in zero. The seam has $s=L-1$ and $2L+1\le M-11$. For $d=3$, $n=2^{L-4}+1$ is odd, $2n+1\le2^{n-2}$ since $n\ge9$, and the even predecessor has length at least $L-2$ and coefficient $2^{L-3}$. Its last $L-2$ digits are `1` followed by $L-3$ zeros. The two leading ones of $n$ complete the word, with $n\le M-11$. This checks both seams including their first width in the table. Finally $T_{M-11}<T_{M-10}-2$. The finite thresholds at $L=5,6,7$ are $251,1483,7019$ and equal the asserted upper bound.

### Proposition 5, hard words and all seams

Write the terminal run length as $t\in\{2,3\}$ to distinguish it from stride. Assume $L\ge t+3$, so $w_{L,t}=0\,1^{L-2-t}\,0\,1^t$ has a nonempty first run.

**Part (a) PASS for $L\ge6$.** The target $v=M/2-2^t-1$ is 3 modulo 4. At even $n$, offsets 0 and 1 are excluded. At $h=2$, the block must have $n=2(v+jM)$ for $j\ge0$, so its sole index at most $M$ is $2v\ge L+2$. At $h\ge3$, $n\ge4v>M$ because $M>4\cdot2^t+4$. For odd $n$, write $z=\lceil(2n+1)/2^h\rceil$. The required congruence is $z\equiv M-v=M/2+2^t+1\pmod M$. At $h=0$, $n=(z-1)/2$ is even, and at $h=1$, $n=z-1$ is even. At $h=2$, $z=(n+1)/2$, giving $n\ge M+2^{t+1}+1$. At $h\ge3$, $n\ge4(z-1)>M$. For $L=5,t=2$ the same proof works. For $L=5,t=3$, $v=7$ occurs at $(n,h)=(28,3)$ as well as at $(14,2)$, so 6 is the smallest common threshold for part (a).

**Part (b), moderate proof repair, conclusion passes.** Use every crossed boundary in turn. Suppose a length-$L$ copy crosses a boundary immediately before block $n\ge7$. Let $k$ be the number of digits of the word before that boundary.

- For $k\ge2$ and $n$ odd, the even predecessor puts `00` inside the word. This applies even when the word starts in a block much earlier than the predecessor.
- For $k\ge2$ and $n$ even, the incoming block begins with at least two zeros. If the word has two or more digits after the boundary, it contains `00`. If it has just one digit after the boundary, it ends in `0`. Both cases are impossible.
- Thus $k=1$. The digit before the boundary is the first digit of the word and is zero. The predecessor therefore must be even, since an odd block ends in 1. This excludes a start inside an odd block. Any further crossed boundary has at least two preceding digits of the word and an incoming index above 7, so the preceding cases exclude it. An earlier crossed boundary is impossible because there is just one preceding digit. The remaining $L-1$ digits are exactly a prefix of this odd block.

On that prefix the leading run must have length $L-2-t$ because the word's next digit is zero. The low part of the odd block is the complement of the ordinary binary expansion of $2n$, which must begin `1` followed by $t$ zeros. Conversely these two conditions supply the required prefix, of length $L-1\le n$ since the low part has at least $t+1$ digits.

If no crossed boundary has $n\ge7$, the word ends by $T_6=21$. The exact prefix there is `000001100010101001100`. Its only runs of ones of length at least two end at 7 and 19 and both have length two. Immediately before each run are two zeros, whereas $w_{L,2}$ requires `10` there. Thus no $w_{L,t}$ with a nonempty first run and $t\in\{2,3\}$ fits. The first two-bit run crosses the boundary between blocks 3 and 4, so the original global description of maximal runs misses an early case. Also, a boundary with $n\le6$ can belong to a longer window extending past the first 28 digits. The important restriction is that every crossed boundary is early. The type A condition at an odd block $n\le5$ produces no extra witnesses, since $n=1$ is exceptional, block 3 has no leading run, and the ordinary binary expansion of $2\cdot5$ begins `101`. Hence part (b) holds from $L=t+3$, including both tails at $L=6$.

**Part (c) PASS for $L\ge6$.** On successive odd indices $n\ge7$, $\ell_n$ grows by at most 1, so $n-\ell_n$ strictly increases by 1 or 2. If both types occur, the two indices must differ by 2, with a binary length increase of exactly 1. The earlier $2n$ is then in $[2^{\ell_n}-4,2^{\ell_n})$, since the next $2n$ reaches the next power of two. Here $\ell_n\ge4$, so the earlier expansion starts `11`, incompatible with tail length 3. The monotonicity argument supplies the justification for the length difference used in Lane C.

**Part (d) PASS for $L\ge6$.** A word outside type A has no seam hit and its unique interior hit through block $M$ is from part (a). Interior hits beyond block $M$ have later ends. The least first-end lower bound over the two candidates is $T_{M-18}-2$. If $t=2$ is type A, the corresponding exceptional hit must be in a block $n\le2L+3$, since the first $L-1$ digits of a block $n\ge2L+4$ are constant. This makes the exceptional hit earlier than the table's last end for $L\ge8$, while every other row of that table also ends earlier.

### Theorem 2, Corollary 3, and related statements

**PASS for the sandwich and inverted endpoints.** The independently replayed small values and the bounds above give Theorem 2 for every $L\ge5$. With $N\ge251$, $U\ge5$ and $m=\max\{n:T_n\le N+2\}\ge22$. Put $L_0=\lfloor\log_2(m+10)\rfloor$, so $L_0\ge5$ and $T_{2^{L_0}-10}-2\le N$, proving the lower floor bound. Necessity at $L=U$ gives $2^U-18\le m$, proving the upper floor bound. Moreover $N<N_{\min}(U+1)\le T_{2^{U+1}-10}-2<2^{2U+1}$, giving the strict lower logarithmic endpoint.

For the upper logarithmic endpoint, set $L=U$, $x=2^L$, $y=\sqrt{2N}$. If $L\ge6$, write $z=x-18\ge46$. The necessary bound gives $y^2\ge z^2+z-4>(z+2/5)^2$. If $L=5$, $2N\ge502>(32-88/5)^2$. Therefore $x-y<88/5$. Use $\log(1+u)\le u$ for $u>-1$ with the natural logarithm. The exact bounds $\sqrt2>140/99$ and $\ln 2>2(1/3+1/81+1/1215)=842/1215$ imply $\sqrt2\ln 2>44/45$. The second bound follows by integrating the first three terms of the geometric series for $2/(1-z^2)$ from 0 to $1/3$. Consequently

```math
\sqrt N\bigl(L-\tfrac12\log_2 N-\tfrac12\bigr)
=\frac{y}{\sqrt2}\log_2(x/y)
\le\frac{x-y}{\sqrt2\ln 2}
<18 .
```

This proves the claimed constant for every $N\ge251$. In fact the bound $(88/5)/(\sqrt2\ln 2)$ is strictly below 18, so the sentence calling 18 a supremum is a **minor error**. On the lower envelope $N=T_{x-18}-2$, $y=x-35/2+O(x^{-1})$ and $y\ln(x/y)\to35/2$, giving the exact limit $35/(2\sqrt2\ln 2)$ for that envelope. The sandwich gives $N_{\min}(L)=4^L/2+O(2^L)$, so taking $N=N_{\min}(L)$ and $N=N_{\min}(L+1)-1$ proves the two limiting errors $+1/2$ and $-1/2$. The integer rounding transitions at $2^{2L-1}$, compared to $N_{\min}(L)$, also give the stated relative-width windows. The opening claim that the error is less than $1/2$ at all prefixes is a **minor wording error**. For example, at $N=251$ the error is greater than 1 since $251<2^8$ and $U=5$. The unqualified opening first-occurrence statement about $w_{L,2}$ also needs the type A exception.

The stated power-of-two samples follow from the thresholds. For $L\ge5$ and $M=2^L$, the upper bound at $L$ lies below $M^2/2$, and the lower bound at $L+1$ lies above $M^2$, because $T_{2M-18}-2-M^2=M^2-35M+151>0$ for $M\ge32$. Hence $U(2^{2L-1})=U(2^{2L})=L$. The earlier odd powers for $L=3,4$ follow by comparing 32 and 128 with the exact thresholds $24,43,251$.

**Moderate correction to the type A ($t=2$) density.** In the dyadic range $2^k\le n<2^{k+1}$, $\ell_n=k+2$ and the binary prefix `100` holds precisely for $2^k\le n<5\cdot2^{k-2}$. Exactly half the indices in that interval are odd for $k\ge3$. The resulting lengths are $L=n-(k+2)+4=n+O(\log n)$ and are distinct. At a length cutoff $2^k$ the count is $2^{k-3}+O(k)$ from previous ranges, and at $5\cdot2^{k-2}$ it is $2^{k-2}+O(k)$. The proportions approach $1/8$ and $1/5$, respectively. In each range the proportion increases during the qualifying quarter and decreases thereafter, up to the endpoint rounding and logarithmic shift. The claimed decay of density to zero is false.

**Minor gap in Proposition 6's capacity display.** Its seam exclusion, class size, per-block interior bound and large-$N$ conclusion follow from Lemmas 2–3. The intermediate total-capacity inequality needs the possible $(L-1)n_0(L)$ early seam ends added to its right-hand side. The separate argument that excludes all interior hits below $2^{L-3}$ already proves the stated large-$N$ result with the early seams counted. The finite digit counts and fixed-$L$ count from Phase 46 carry their own evidence labels.

## 6. Reproduction

**Finite certificate.** The standalone script compares exact alternating brackets with the binary block digits through $2^{21}$ digits, and with bases $3,4,5,6,10$ through 16,000 digits each. It scans the actual binary digits for thresholds through $L=11$ and independently scans block windows in end order through $L=18$. It checks all nine covering rows for every code through $L=16$ and the row boundaries through $L=64$, verifies the regular seam suffixes and hard-word seam classification against bracket digits, and enumerates interior hard-word hits through width 14. It also checks the integer ingredients of the bound 18, the ternary residue cases, and the binary stride omissions.

For the general bounds the script verifies covering witnesses for every code on every tested phase. It computes thresholds by a separate end-order scan, with a bracket-digit check when the threshold fits within 16,000 digits. The tested binary strides are 1–4 through width 9, and ternary strides are 1 through width 7 and 2 through width 6. The remaining unrestricted tests go through width 4 in base 4, width 3 in bases 5 and 6, and width 2 in base 10. The normal and optimized Python runs produced identical passing output on Windows and on Hail. [Integer replay](../../scripts/phase47_w2_c_euler_general_sol.py)

```sh
python scripts/phase47_w2_c_euler_general_sol.py
python -O scripts/phase47_w2_c_euler_general_sol.py
```
