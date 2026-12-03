# Residue frequencies of Stern partial sums and digit laws on polynomial gaps

Let $s(0)=0$, $s(1)=1$, $s(2n)=s(n)$ and $s(2n+1)=s(n)+s(n+1)$. Write $H(n)=\sum_{j<n}s(j)$, starting at $j=0$. **The partial sums $H(n)$ are uniformly distributed modulo $d$ exactly when $\gcd(d,6)=1$.** At every modulus the departures from uniformity factor into independent corrections modulo 4 and modulo 3. In particular, $H(n)$ never equals 3 modulo 4, and each of the other three classes has density $1/3$. Theorem 1 gives every density.

As a digit application, take $Q(n)=2n^3$, where $2=\mathrm{ord}_3 2$. The irrational number $X=\frac13\sum_{n\ge1}s(n)2^{-2n^3}$ has binary zero frequency $5/8$ and limiting extreme interval discrepancy $5/12$. Corollary 3 gives both numbers for every odd denominator in the corresponding family.

## Campaign VII, W1-W-Wildcard-Astra · §6 research header

- **Exact mathematical target.** Classify the distribution of the summatory coordinate in the Stern tree modulo every integer, then determine the overlapping digit laws that this coordinate induces.
- **Established inputs.** Reznick proved the primitive-pair law for consecutive Stern values. GF-255 gives a digit transfer for sparse quadratic exponents with quasipolynomial coefficients. Here the coefficients follow the Stern recursion and the exponents can have any degree at least two. [Reznick (2008)](https://cs.uwaterloo.ca/journals/JIS/VOL11/Reznick/reznick4.html) · [GF-255 proof](../phase41/w1-qseries-automata-wildcard-astra.md)
- **Current decisive obstruction.** Appending a binary digit multiplies the old partial sum by three. Modulo powers of 3 this operation loses information. Even where it is invertible, the two generators preserve a congruence modulo 4.
- **Proposed method.** Compute translations in the group acting on the partial sum, determine their exact orbits, then condition on a binary suffix to recover the component at 3.
- **Independent alternative.** Construct reachable finite graphs by breadth-first search, check exact stationarity by counting incoming edges with multiplicity, and compare digit predictions with direct long division of a truncated series.
- **Weakest sufficient new theorem.** Even at modulus 5, independence of the partial sum from the consecutive Stern pair gives a digit law outside the quasipolynomial coefficient hypothesis.
- **Evidence classification.** **Paper proof** for Theorems 1–2 and Corollary 3. **Finite certificate** for the replay in §4. **External input** for the historical comparisons. **Open** for the extension in §4. All stated theorems are unconditional. Cross-model review is not independent human peer review.

## §W3 opportunity selection

1. **What structure was noticed?** In the Phase 41 theta calculation the rational site is a partial sum modulo the denominator. Stern's two elementary shears give a third, summatory coordinate with a different determinant.
2. **Which project theorem applies?** The density-one approximation by oriented rational sites in GF-255 suggests the transfer. Its periodic coefficient-state argument needs replacement. The positive Stern tail picks the right side of every site. [Phase 41 opportunity Q1](../phase41/opportunistic-ledger.md) · [Registry](../../docs/registry/GF.toml)
3. **Why is it interesting?** An arithmetic obstruction in the partial sums survives at every multiple of 4. A different obstruction at 3 changes digit discrepancy by an exact factor $5/4$ in the binary family.
4. **What is the literature context?** Reznick established equidistribution of the first two coordinates on primitive pairs. The closest related work we identified is Northshield’s generalization of Reznick’s residue formula for Stern values to related sequences. Heuberger, Krenn and Lipnik analyze the real growth of the Stern summatory function. The result addressed here is the natural-density law of that summatory function modulo an arbitrary integer. Historical priority of this formula has not been established. [Reznick](https://cs.uwaterloo.ca/journals/JIS/VOL11/Reznick/reznick4.html) · [Northshield, *Some Generalizations of a Formula of Reznick* (2022)](https://www.mathstat.dal.ca/FQ/Papers1/60-5/northshield.pdf) · [Heuberger, Krenn and Lipnik, §5](https://link.springer.com/article/10.1007/s00453-022-00950-y)
5. **Strongest plausible theorem?** A closed density formula for every modulus, with independence across its prime-power components and an all-prefix error saving for each fixed modulus.
6. **Weakest useful result?** A single nonperiodic coefficient family whose modular summatory states have provable frequencies and give an exact overlapping word law after rational division.
7. **What obstacle remained?** Uniformity of a primitive pair alone says nothing about the extra coordinate. The two-generator orbit, including its possible dependence on the same binary suffix at different primes, must be determined.
8. **Fast falsification test?** Enumerate the orbits modulo 3, 4 and 5. The modulus-4 graph falsifies unrestricted fiber mixing. At modulus 3, counting reachable vertices with equal weights gives the wrong answer.

## 1. The modular classification

**Theorem 1 (Paper proof).** For integers $d\ge1$ and $r$, the natural density of $H(n)\equiv r\bmod d$ is

$$
p_d(r)=\frac{A_d(r)B_d(r)}{d}.
$$

- For odd $d$, $A_d=1$. For $d\equiv2\bmod4$, $A_d$ takes the values $4/3,2/3$ on even and odd residues respectively. For $4\mid d$, it is $4/3$ on $r\equiv0,1,2\bmod4$ and zero on $r\equiv3\bmod4$.
- For $3\nmid d$, $B_d=1$. Otherwise $B_d$ is $3/4$ when $3\mid r$ and $9/8$ when $3\nmid r$.

The count for $0\le n<N$ equals $Np_d(r)+O_d(N^{1-\eta_d})$ for some $\eta_d>0$. The formula gives independence across coprime factors by the Chinese remainder theorem. In particular the projections at 2 and 3 each detect nonuniformity whenever their prime divides $d$.

**Proof.** Put $v=(a,b)^t=(s(n),s(n+1))^t$ and $h=H(n)$. A pair is *primitive modulo $d$* if $\gcd(a,b,d)=1$. Appending binary digit 0 or 1 applies one of the following maps, respectively:

$$
L(a,b,h)=(a,a+b,3h+a),\qquad R(a,b,h)=(a+b,b,3h+2a).
$$

Indeed the two children at $2j,2j+1$ sum to $2s(j)+s(j+1)$, which telescopes after summing on $j<n$. The initial triple is $(0,1,0)$, fixed by $L$.

**The invertible part.** Write $d=mq$, $q=3^e$ and $3\nmid m$. Keep $v$ modulo $d$ and $h$ modulo $m$. Both maps permute this finite ambient set. Every inverse can therefore be realized by a positive power of its generator. The projection of the orbit of the initial triple is the set of all primitive pairs. In fact powers of the projected generators add an arbitrary multiple of one coordinate to the other. For a primitive pair choose $t$ such that $a+tb=u$ is a unit modulo $d$ by avoiding at most one forbidden value of $t$ at each prime dividing $d$. From $(u,b)$ add $(1-b)u^{-1}$ times the first coordinate to the second, then subtract $u$ times the second from the first. This gives $(0,1)$. The singleton case $d=1$ is immediate.

For a row $w$, write $T_w(v,h)=(v,h+wv)$, taking its coefficients modulo $m$. Products of maps act from right to left. Direct multiplication gives

$$
C=(LR^{-1})^3,\qquad C(v,h)=(-v,h+2b),\qquad CLC^{-1}L^{-1}=T_{(-8,4)}.
$$

These identities hold also with the two different moduli since $m\mid d$ and only the height inversion uses $3^{-1}$. If $M$ is the pair matrix of either generator, conjugating $T_w$ by that generator gives $T_{3wM^{-1}}$. Taking a power removes the factor 3 modulo $m$. For the matrix of $L$, $(-8,4)M^{-1}-(-8,4)=(-4,0)$. For the matrix of $R$, applying the same difference to $(-4,0)$ gives $(0,4)$. Thus all translations by $4(xa+yb)$ occur. At any primitive pair they move the height through its whole congruence class modulo $g=\gcd(4,m)$.

It remains to determine that congruence class. The following array gives the height $F(a,b)$ modulo 4, indexed by rows $a=0,1,2,3$ and columns $b=0,1,2,3$. Dashes are nonprimitive pairs.

$$
\begin{pmatrix}
-&0&-&2\\
1&0&1&0\\
-&2&-&0\\
1&2&1&2
\end{pmatrix}
$$

The initial entry is zero. Substitution in the twelve entries gives $F(a,a+b)=3F(a,b)+a$ and $F(a+b,b)=3F(a,b)+2a$ modulo 4. Hence this graph is invariant for all integer indices, including the literal exclusion of 3. Reduction modulo 2 gives $F=1$ exactly when $b$ is even. For $g=1$ use the constant zero modulo 1. Write $F_g$ for these functions at $g=1,2,4$.

Together, transitivity on pairs, invariance of the graph, and the translations show that the reversible orbit consists **exactly** of all primitive $v\bmod d$ with $h\bmod m$ satisfying $h\equiv F_g(v)\bmod g$. In its uniform measure the pair modulo $q$ is independent of the pair and height modulo $m$, since the description is a Cartesian product under the Chinese remainder theorem. All fibers over primitive pairs have size $m/g$. Modulo 4 the three height classes each occur four times in the array. Modulo 2 the two classes occur with multiplicities 2 and 1. Lifting primitive pairs to a higher power of 2 gives the same number of lifts for each pair, and the odd components are independent. Thus the marginal of $h\bmod m$ equals $A_d(r)/m$.

**Averages along integer prefixes.** Under independent fair binary digits the uniform measure on the reversible orbit is stationary, since both generators permute it. To see convergence with a rate, join every state to the seed and the seed to every state, and pad the paths at the seed with its loop $L$. For a common length $k\ge1$, every entry of the $k$-step transition matrix is at least $2^{-k}$. Every row therefore contains the same positive multiple of the uniform measure. Subtracting this common part gives a contraction in total variation by a factor strictly below one (or immediate mixing). Consequently the endpoint law after $j$ bits differs from uniform by $O_d(\rho^j)$, uniformly in the starting state, for some $0<\rho<1$.

The states in any aligned block $[u2^j,(u+1)2^j)$ are exactly the endpoints of the $j$-bit walks from the state of $u$, counted with multiplicity. Tile $[0,N)$ by these blocks for $j=\lfloor(\log_2 N)/2\rfloor$, leaving fewer than $2^j$ indices. The normalized error is $O_d(\rho^j+2^j/N)$, a power saving. This argument also allows any fixed suffix after the walk, separately for each suffix.

**Recovering the power of 3.** For $e>0$ write $n=2^e u+j$ and fix the $e$ bits of $j$, including leading zeros. On this suffix the final height is $3^eH(u)+\lambda v(u)$ for an integral row $\lambda$. Modulo 3 only the final update survives. Thus $\lambda\bmod3$ is 1 or 2 times the first row of the invertible pair matrix of the preceding $e-1$ steps. In particular $\lambda$ has a unit entry modulo $q$. Complete it to an invertible matrix modulo $q$ (take a coordinate row as the other row). Its evaluation on a uniform primitive pair has the law of the first coordinate. Of the $q^2(1-1/9)$ primitive pairs, a given coordinate has $q$ completions if it is a unit and $2q/3$ if it is divisible by 3. This gives $B_d(r)/q$.

For the same fixed suffix the final state modulo $m$ is a permutation of its reversible orbit and stays uniform. It depends only on the initial state modulo $m$, independent of the initial pair modulo $q$. This proves the product formula conditionally on **every** suffix; averaging preserves it and the fixed-modulus power saving. For $e=0$ the reversible calculation already proves the assertion. ∎

## 2. From partial sums to digits

**Theorem 2 (Paper proof).** Let $b,d\ge2$ be coprime, let $o$ be the multiplicative order of $b$ modulo $d$, and let $k\ge2$ be an integer. Define

$$
Q(n)=o n^k,\qquad X=\frac1d\sum_{n\ge1}s(n)b^{-Q(n)},\qquad
w(r)=\frac1o\sum_{u=0}^{o-1}p_d(b^{-u}r).
$$

Here the inverse powers are residues modulo $d$. The number $X$ is irrational. For each length $\ell\ge1$, the frequency of the overlapping word of radix value $j$ in its fractional part is

$$
\sum_{\substack{0\le r<d\\ \lfloor b^\ell r/d\rfloor=j}} w(r).
$$

In particular at most $d$ words have positive frequency at any length. The extreme interval discrepancy of the first $N$ shifts converges to

$$
\max_{0\le a<d,\ 1\le h\le d}
\left(\sum_{i=0}^{h-1}w((a+i)\bmod d)-\frac{h-1}{d}\right).
$$

**Proof.** The Stern recurrence gives $1\le s(n)\le n$ for $n\ge1$ by induction. At shifts $Q(n)\le t<Q(n+1)$ the contribution of terms through $n$ to $b^t X$ has fractional part $r/d$, where $r=b^t H(n+1)\bmod d$, because $b^{Q(i)}\equiv1\bmod d$. The omitted part is strictly positive and at most

$$
\frac{b^{t-Q(n+1)}}{d}\sum_{j\ge0}(n+1+j)b^{-j}
\ \le\ \frac{(2n+4)b^{t-Q(n+1)}}{d}.
$$

At $t=Q(n)$ this tends to zero. If $X$ were rational of denominator $D$, the positive omitted part at these shifts would belong to $(dD)^{-1}\mathbb Z$, an impossibility. Outside the last $O_{b,\ell}(\log(n+2))$ shifts of each gap, the bound is smaller than $1/(db^\ell)$. Thus adding the tail cannot cross the next word boundary, including when the site is zero. Omitting these edge shifts costs $O(M\log(M+2))$ up to $Q(M)$, which is $o(Q(M))$.

The gap $\Delta_n=Q(n+1)-Q(n)$ has exactly $\Delta_n/o$ shifts in each clock class modulo $o$. Weighting the frequencies of $H(n+1)$ by $\Delta_n$ preserves their limits. Indeed for the centered residue indicator the partial sums are $O_d(M^{1-\eta_d})$ by Theorem 1 (decrease $\eta_d$ below one if necessary). Summation by parts against the degree-$(k-1)$ polynomial $\Delta_n$ bounds the weighted error by $O_{d,k,b}(M^{k-\eta_d})$. An incomplete last gap costs $O(M^{k-1})$. These bounds establish the stated word law for arbitrary prefix lengths.

For discrepancy take the supremum of $|P_N(I)-|I||$ over half-open intervals in $[0,1)$, where $P_N$ gives each of the first $N$ shifts mass $1/N$ and $|I|$ denotes length. Equivalently maximize positive excess over circular arcs, using complements for deficits and for arcs crossing zero. Except on a proportion tending to zero the orbit is within any fixed $\epsilon>0$ of its assigned site, by the same tail estimate. Enlarging an arc by $\epsilon$ on each side bounds its empirical mass above by the assigned mass of the enlarged arc plus $o(1)$, uniformly since there are finitely many consecutive site sets. A shortest arc spanning $h$ consecutive sites has length $(h-1)/d$. This gives the displayed upper bound with error $2\epsilon+o(1)$ (an enlargement covering the whole circle has excess at most $2\epsilon+o(1)$). Conversely enlarge a shortest arc for a maximizing set by $\epsilon$ at each end to capture its assigned mass up to $o(1)$. Let $\epsilon$ decrease to zero. ∎

## 3. Binary discrepancy and bias

**Corollary 3 (Paper proof).** Take $b=2$ and any odd $d\ge3$ in Theorem 2. For $Q(n)=(\mathrm{ord}_d 2)n^k$ with $k\ge2$, the binary zero frequency and limiting extreme discrepancy are respectively

$$
\begin{cases}
\frac12+\frac1{2d},\quad \frac1d & (3\nmid d),\\[3pt]
\frac12+\frac3{8d},\quad \frac5{4d} & (3\mid d).
\end{cases}
$$

**Proof.** Multiplication by 2 preserves the residue law for odd $d$, since its only possible bias distinguishes multiples of 3. Reflection $r\mapsto-r$ also preserves it. Exactly one member of each nonzero reflected pair lies below $d/2$, so the zero frequency is $(1+p_d(0))/2$.

For uniform weights the arc expression in Theorem 2 is always $1/d$. If $3\mid d$, subtract $1/d$ from each weight and multiply by $8d$. In cyclic order the deviations are $-2,1,1$ repeated. Their largest consecutive sum is 2, attained by the two units between multiples of 3. Restoring the endpoint contribution gives $1/d+2/(8d)=5/(4d)$. ∎

## 4. Falsified routes, finite replay and scope

**Finite certificate.** The script independently forms 8,192 child triples from directly summed Stern values, then checks the full reachable graphs for $1\le d\le32$ and $d=36,45,60,72$ (211,200 states in total). For each graph it reconstructs integer stationary masses by suffix enumeration, verifies the incoming mass equation at each state, and compares each height marginal with Theorem 1. The source audits its own AST for floating-point and complex literals, true division and floating-point calls. [Exact replay script](../../scripts/phase42_wildcard_astra.py)

Separately, the cross-model reviewer compared brute-force prefix counts of $H(n)$ over $2^{24}$ indices with Theorem 1 at every $d\le60$ and at $d=72,81,96,100,144,162$. The largest reported absolute frequency deviation was $1.1\times10^{-3}$. [Review, §0, check 1](r3-review-dghw-sonnet.md)

The first failed guess was uniformity at every modulus prime to 3. The twelve-state graph modulo 4 excludes a whole height class. A second failed shortcut was to sample all reachable states uniformly even at 3. The replay counts reachable vertices by height modulo 3 and gives $(4,5,5)$, whereas the stationary marginal is $(2,3,3)/8$. The singular generator makes vertex counts insufficient there.

For the binary cubic examples with $d=3,5,9,15$, direct long division through $Q(15)$ checks respectively 6,596, 13,344, 20,092 and 13,344 interior five-bit words. At that depth the omitted tail lies strictly below $1/d$ after scaling, by the bound in Theorem 2, so the integer division recovers the actual prefix. The limiting discrepancies from the finite site formula are respectively $5/12,1/5,5/36,1/12$. The finite comparisons check implementation and indexing. The infinite limits follow from the proofs.

**Open.** Removing the factor $o$ from $Q(n)$ at general coprime $(b,d)$ changes the height to a sum twisted by $b^{-n^k}\bmod d$. Theorem 1 classifies the untwisted height. A comparable all-modulus law for these twists would give digit frequencies for the undilated series across denominators. This track concerns an arithmetic family and claims no change to a classical-constant benchmark.
