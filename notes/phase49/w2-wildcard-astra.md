# When does the reciprocal Fermat expansion first contain every word?

**Paper proof.** Let $F=\sum_{j\ge0}(2^{2^j}+1)^{-1}$. For a binary word $v$ of length $L\ge1$, write $E_F(v)$ for the one-based position of its last digit at its **first** occurrence in $F$. Let $T_F(L)=\max_v E_F(v)$. Then

$$
\log_2 T_F(L)=\Theta(2^L),\qquad
\lim_{L\to\infty}\frac{\log_2\log_2 T_F(L)}{L}=1.
$$

Theorem 1 gives an exact integer formula for every $E_F(v)$ and hence for every $T_F(L)$. The geometric upper bound already appears in Candidate L v2, Open Problem 3. The new results are the first-endpoint formula and the matching waiting-time lower bound.

**Paper proof + exact formula evaluation.** The last binary word of length eight to appear is **10100000**. Its first occurrence ends at digit $2^{251}$. Section 4 obtains this endpoint by evaluating Theorem 1 for all 256 words. The proof treats every integer radix $b\ge2$ and clock $c\ge2$ in the geometric Lambert family

$$
R_{b,c}=\sum_{j\ge1}\frac{1}{b^{c^j}-1}.
$$

## 1. First endpoints from a single short block

Let $E(v)$ and $T(L)$ refer to the greedy radix-$b$ expansion of $R_{b,c}$. Identify each length-$L$ word with its integer $v\in[0,b^L)$, including leading zeros. Write $[x]_q$ for the residue in $\{0,\ldots,q-1\}$. Choose the least integer $s\ge2$ such that $P=c^{s-1}\ge L+2$, and set

$$
M=c^s,\quad H=b^L-1,\quad
W=(b^M-1)\sum_{j=1}^{s}\frac{1}{b^{c^j}-1}.
$$

Thus $M<c^2(L+2)$. Read $W$ as an $M$-digit block padded on the left. The following rule uses only this block.

**Theorem 1 (exact first endpoints, Paper proof).** For every $b,c,L,v$ as above, form the following pairs $(h,t)$.

1. For each $0\le d\le M-L$, use $t=-d$. Take $h=0$ if $[\lfloor W/b^d\rfloor]_{b^L}=v$. Otherwise take $h=[v b^d-W]_{b^{L+d}}$. Keep the pair if $h\le H$.
2. For each $1\le r<L$ satisfying $[v]_{b^r}=\lfloor W/b^{M-r}\rfloor$, use $t=r$ and $h=[\lfloor v/b^r\rfloor-W]_{b^{L-r}}$.

If $(h_v,t_v)$ is the lexicographically least retained pair, then

$$
E(v)=M c^{h_v}+t_v,\qquad
T(L)=\max_{0\le v<b^L}(M c^{h_v}+t_v).
$$

For $F$, use $b=c=2$ and replace $v$ by $2^L-1-v$ on the right. Complementation leaves the all-word threshold unchanged. Rule 1 examines $M-L+1$ offsets and Rule 2 examines $L-1$, giving exactly $M<c^2(L+2)$ candidate positions per word. This is $O(L)$ for fixed $c$. Each endpoint has the short exact representation $(M,h_v,t_v)$, even when writing out the endpoint in binary would require exponentially many bits.

### Proof

**Prefixes.** For $j\ge1$ put $A_j=\sum_{i=1}^j(b^{c^i}-1)^{-1}$, $Q=b^{c^j}$ and $w_j=(Q-1)A_j$. Divisibility gives $w_j\in\mathbb Z$. Since $c^i\ge2i$, $R_{b,c}\le\sum_{i\ge1}(4^i-1)^{-1}\le4/9$. The exponents of $Q$ in later denominators are distinct integers at least two, so

$$
Q(R_{b,c}-A_j)\le Q\sum_{m\ge2}\frac{Q^{-m}}{1-Q^{-2}}
=\frac{1}{(Q-1)(1-Q^{-2})}\le\frac{16}{45}.
$$

Consequently $0<Q R_{b,c}-w_j=A_j+Q(R_{b,c}-A_j)<1$. The first $c^j$ digits are exactly the padded representation of $w_j$.

**Aligned blocks (Candidate L v2, Theorem B(c)).** Candidate L proves the following block form whenever $W+J<b^M$. Fix the seed $s$, put $Q=b^M$, and take the prefix through level $s+J$ with $J=H+1$. In the integer $w_{s+J}$, the terms from $A_s$ repeat $W$ in each of $c^J$ base-$Q$ positions. For $1\le i\le J$ the remaining contribution $(Q^{c^J}-1)/(Q^{c^i}-1)$ adds one at each position $n$ divisible by $c^i$, numbering from the left starting at $n=1$. This follows by expanding the quotient as a geometric sum whose place exponents are $c^J-n$. Thus the coefficient in position $n$ is

$$
W+h(n),\qquad h(n)=\max\{i\ge0:c^i\mid n\},\qquad 1\le n\le c^J.
$$

**Fixed leading digits.** The refinement needed for crossing words is that every carry stays within the last $P$ digits. Indeed $q=b^P\ge4 b^L$ and $W=(1+q+\cdots+q^{c-1})w_{s-1}+1$, so its low $P$ digits have value $w_{s-1}+1$. Since $w_{s-1}\le(4/9)(q-1)$ and $q\ge8$, we have $w_{s-1}+1+J<q$. Hence raising $W$ by any height through $J$ changes only its last $P$ digits. This proves $W+J<b^M$ and fixes the first $M-P=(c-1)P\ge L+2$ digits of every block through height $J$. The first block of height $h$ is block $c^h$ for $0\le h\le J$.

**First hits.** At offset $d$ places up from the right edge of a block, the word wholly inside it has value $[\lfloor(W+h)/b^d\rfloor]_{b^L}$. If height zero misses $v$, the next matching residue of $W+h$ modulo $b^{L+d}$ is the *left endpoint* $v b^d$ of the desired interval. This gives rule 1. A word crossing a boundary with $r$ digits on its right takes these from the fixed leading digits of the next block. Its other $L-r$ digits have value $[W+h]_{b^{L-r}}$ in the left block, giving rule 2. The earliest block for either offset is the first block of the least eligible height. A block of larger height first appears later, even for composite $c$.

Rule 1 with $d=0$ guarantees a hit by endpoint $M c^H$. Every hit by that digit lies wholly inside one of the first $c^H$ blocks or crosses the boundary after some block $n<c^H$. A word crossing the right edge of block $c^H$ ends at $M c^H+r$ with $r\ge1$, too late to improve the bound. Thus every relevant block lies in the carry-free prefix. All offsets lie between $-(M-L)$ and $L-1$, a range of diameter $M-1$. Hence ordering endpoints $M c^h+t$ is precisely lexicographic ordering of the pairs. This proves both endpoint formulas.

Finally $1/(x+1)=1/(x-1)-2/(x^2-1)$ with $x=2^{2^j}$ gives $F=1-R_{2,2}$ by summation. The endpoint formula gives both $0^L$ and $1^L$ in $R_{2,2}$ for every $L$. If the digits were constant after position $N$, the opposite digit could have no run longer than $N$. Taking $L=N+1$ rules this out. Complementing each digit therefore yields an expansion of $1-R_{2,2}$ with infinitely many zeros and ones, which is its greedy binary expansion.

## 2. How many words still have not appeared?

**Theorem 2 (sharp exponential order of the logarithmic waiting time, Paper proof).** For fixed integers $b,c\ge2$, every $L\ge5$, and every integer $0\le j\le H$, at least

$$
\frac{b^L}{16}-\frac{b}{b-1}j-2M
$$

distinct length-$L$ words are still missing through digit $M c^j$ of $R_{b,c}$. The same bound applies to $F$ at $(2,2)$. Whenever $b^L\ge128M$, at least $b^L/64$ words are missing at $j=\lfloor b^L/64\rfloor$, while all have appeared by digit $M c^{b^L-1}=c^{s+b^L-1}$, the upper bound in Candidate L v2, Open Problem 3. In the binary Fermat case the condition holds for every $L\ge12$. Hence

$$
\log_c T(L)=\Theta_{b,c}(b^L),\qquad
\lim_{L\to\infty}\frac{\log_b\log_c T(L)}{L}=1 .
$$

**Proof.** Crossing words must end in a length-$r$ prefix of $W$ for some $1\le r<L$. Each such suffix condition covers $b^{L-r}$ words. For $b\ge3$, summing over $r$ covers at most $b^L/(b-1)\le b^L/2$. For $b=2,c=2$ the seed starts with $0110$ by the level-two prefix formula. Thus the condition for $r=4$ is contained in that for $r=1$. Dropping its redundant contribution from the geometric sum leaves at least $2^{L-4}$ words outside the union. For $b=2,c\ge3$ the prefix starts with $00$ by the level-one formula, so the condition for $r=2$ is redundant and leaves at least $2^{L-2}$ words outside. In all cases at least $b^L/16$ words can only appear inside a block in this prefix.

Through block $c^j$ all heights are at most $j$. At an internal offset $d$, the integer $\lfloor(W+h)/b^d\rfloor$ ranges over at most $2+j/b^d$ distinct values for $0\le h\le j$. Reduction modulo $b^L$ can only decrease this count. Summing for $0\le d\le M-L$ gives at most $2M+jb/(b-1)$ distinct internal words. Subtracting proves the bound. At $j=\lfloor b^L/64\rfloor$, use $b/(b-1)\le2$ to get at least $b^L/32-2M$ missing words. This is at least $b^L/64$ when $b^L\ge128M$. Since $M<c^2(L+2)$, the simpler condition $b^L\ge128c^2(L+2)$ suffices. At $(b,c)=(2,2)$ and $L=12$ we have $M=32$ and $2^{12}=128M$. As $L$ increases by one, $2^L$ doubles and the least admissible $M$ at most doubles, so the condition persists.

Rule 1 at $d=0$ recovers the cited upper bound. Together these estimates determine $\log_c T_{b,c}(L)=\Theta_{b,c}(b^L)$ up to a constant factor for geometric chains, with $T_{b,c}(L)=T(L)$. Taking logarithms yields the displayed limit. Whether $\log_c T_{b,c}(L)/b^L$ has a limiting leading constant remains open.

## 3. Comparison and scope

GF-297 and GF-298 give the geometric prefix recursion, a scheduled occurrence, positive limiting frequencies and binary disjunctivity of $F$. GF-342 and Candidate L v2 prove the carry-free block description at bounded depth and a waiting lower bound $2^{\Omega(b^{L/2})}$. GF-343 and Phase 45 give discrepancy enclosures. Phase 45 §3.2 and §4 even count a prescribed word exactly up to an arbitrary prefix. Those counts could be inverted by searching prefixes. Theorem 1 instead minimizes over one seed block's offsets, with an explicit first height for each. Theorem 2 replaces the exponent $L/2$ in the lower bound by $L$ for every geometric clock and supplies a positive fraction of late words. The repository's BA-152 records the older waiting bound in its obstruction to normality. BA-204 concerns noneffective choices of a general chain. The clock here is the explicit sequence $c^j$. [Registry](../../docs/registry/GF.toml) · [Barrier atlas](../../docs/atlas/barriers.toml) · [Candidate L v2, Theorems B–F and open problem 3](../../papers/candidate-l-divisibility-chain-v2/paper.tex) · [Candidate L priority ledger](../../papers/candidate-l-divisibility-chain-v2/PRIORITY_AND_READINESS.md) · [Phase 45 proof](../phase45/w1-hj-phases-chains-sol.md)

Golomb's published proof gives the Lambert identity and constructs long runs in the reciprocal Fermat expansion. Sude's public 2026 release gives the residue of a binary word ending at $2^k$, disjunctivity and positive lower frequencies. Knowing the first scheduled dyadic endpoint of a word still leaves earlier occurrences at other positions possible. The two offset rules minimize over those positions as well. The novelty comparison is relative to these identified works and the repository through Phase 48. [Golomb, *Canadian Journal of Mathematics* 15 (1963), 475–478](https://doi.org/10.4153/CJM-1963-051-0) · [Sude, pinned public release](https://github.com/CaptainSude/reciprocal-Fermat-constant-Nonnormal/tree/334679abee4f13d0b9e3761e221fc0df60b3fd62)

The cross-provider review reported seven minor findings and no major or critical findings. Cross-provider AI review is not independent human peer review. [Phase 49 review](r-wildcard-review-opus.md)

## 4. Exact finite replay

**Paper proof + exact formula evaluation.** At $L=4$ the binary seed is $M=16$, $W=26472$, with digits $0110011101101000$. The Fermat word $0000$ asks for $v=15$ in $R_{2,2}$. No crossing suffix matches. The first heights at internal offsets $d=0,\ldots,12$ before applying the cutoff are $7,22,20,16,136,120,88,24,1944,5784,5272,4248,34968$. Only height seven is eligible. Its endpoint is $16\cdot2^7=2048$. All fifteen other words end by digit 34. The verifier evaluates every binary threshold through $L=12$. At $L=8$, maximizing all 256 first endpoints gives the unique final Fermat word $10100000$ with $(M,h,t)=(32,246,0)$ and endpoint $2^{251}$.

An additional check reads windows directly from the earliest block of each height and across its two boundaries. A positive-height block has two zero-height neighbours. For $c\ge3$ the pair of zero-height blocks first occurs at blocks 1 and 2. These cases cover every possible adjacent height pair. This enumeration agrees with all 280 formula endpoints at $(b,c,L)=(2,5,6),(6,2,3)$. It also checks the missing-word inequality at 18 cutoffs across $(2,2,12),(2,5,10),(6,2,5)$. In the binary threshold case $L=12$, $j=64$, it counts 3,531 missing words against the proved bound of 64.

**Finite certificate (directly enclosed digits).** The verifier encloses 32,768 digits of $R_{2,2}$ and 4,096 digits for each of eight other chains, including $(2,5)$ and $(6,2)$. It compares all 15,573 word predictions for $1\le L\le5$ to these prefixes, covering 728 first hits and every predicted absence. It also encloses 4,096 digits directly from the reciprocal Fermat sum and checks every complement. For either real-series check with next exponent $e$, putting $a=b^e\ge4$ bounds the omitted positive tail by $\sum_{m\ge1}(a^m-1)^{-1}\le a/(a-1)^2<2/a$. The infinite conclusions use the two proofs above. [Exact verifier](../../scripts/phase49_w2_wildcard_astra.py)

Windows runs with `python -B` and `python -B -O` and Hail runs with `python3 -B` and `python3 -B -O` all exited 0. All four stdout byte streams were identical, 659 bytes with SHA-256 **c92f6450d3bd00d5f15b21104a9260650435c965986e12d0e435ce1e4d78269a**. The verifier uses integers and Fraction throughout.
