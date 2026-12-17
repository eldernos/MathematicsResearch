# Five first crossings from the law of one jump

**Paper proof with a finite certificate and external arithmetic input.** For the fractional binary digits of
$$
 x=\sum_{r\ge1}(2^{1000r}-1)^{-1}+3^{-100},
$$
write $p_n$ for the limiting law over all overlapping starts and $V_n$ for its total variation distance to the uniform law on $2^n$ words. The first lengths exceeding 10%, 25%, 50%, 70% and 80% are respectively **158, 159, 160, 161 and 163**. In particular the 80% crossing skips 162. Each row in the table is rounded outwards.

| Length | Lower | Upper |
|---:|---:|---:|
|154|0.01011218|0.01025342|
|155|0.02808774|0.02824267|
|156|0.04083110|0.04101414|
|157|0.04720285|0.04740865|
|158|0.16691751|0.16728649|
|159|0.44991976|0.45052095|
|160|0.64792517|0.64882934|
|161|0.74695927|0.74820482|
|162|0.79642700|0.79840387|
|163|0.82042313|0.82348108|

For each length the digit limit is taken first. Total variation is the greatest difference in probability of a group of words. Shortening a word by one bit projects both laws, so the distance is nondecreasing. The table alone then certifies all five first crossings. The limiting law gives positive frequency to every word. We make no finite sample-size claim.

## Arithmetic and mesh inputs

Use [CC-66, sections 2–3](https://github.com/eldernos/MathematicsResearch/blob/016bb4332cf3ab9c1659e6d2b0322f9df54374a1/notes/phase71/Words.md) with [Stefan Ringer's preprint, Theorem 3.6 and (3.12)](https://hexagonmath.org/pdf/2612.01141v1). This is the positive all-index row with independent compound Poisson columns of intensity $1/k$, $k=1000$. Each mark $U$ is the product of the odd parts of $1+v_p$, where the independent valuations have mass $(1-1/p)p^{-v}$ at $v\ge0$, including at two. Put $T=\sum_{i\ge1}2^{-i}S_i$ for these column sums. The transfer and binary offset argument identify the unshifted law, and total ergodicity gives independence of the phase of the rational addition. Indeed each subsequential decomposition by time residue averages to the given law and has components invariant under the corresponding power. Ergodicity for that power forces every component to be the same. This use of all starts matters.

Write $m=3^{99}$, $u=m/2^n$, and $\nu$ for the two equal atoms at $1/3,2/3$. The shifted law is the uniform lift through multiplication by $m$ of $\rho=\nu*\mathcal L(mT\bmod 1)$. For a finite measure $\mu$ on the circle extended periodically put
$$
 f_\mu(y)=\mu([y,y+u))/u-\mu(\mathbb T),\qquad
 \|f\|_*=\tfrac12\int_0^1 |f(y)|\,dy.
$$
Linearity includes subprobabilities. Each $f$ integrates to zero. Translation of $\mu$ translates $f_\mu$, so convolution by any probability contracts this norm. The coprime mesh comparison of CC-66 gives $|V_n-\|f_\rho\|_*|\le1/(2m)$. Indeed the mesh is a permutation of the uniform grid with spacing $2^{-n}$, and the periodic variation of $|f_\rho|$ is at most $2/u$. Compare with the integral on centered mesh cells, using the half-cell width and then the factor one half. Atomlessness gives the stated half-open convention.

## A bound using one conditional arrival law

The [finite mixture lemma](Mixture.md) explains the contraction step on finite cyclic grids. The argument below works directly on the circle.

Let $t=n+g$ for an integer guard $g\ge0$. Set $h=t/k$ and $\theta=e^{-h}$. Conditional on exactly one arrival through $t$, its index is uniform on $1,\ldots,t$. Its displacement $mU/2^i\bmod1$ has law $P$. Conditional on exactly $l$ arrivals the displacement law is $P^{*l}$, by Poisson splitting. This includes repeated indices. Write $P_0\le P$ for a retained submeasure of mass $b$. Define
$$
 G=\|f_\nu\|_*,\quad H=\|f_{\nu*P_0}\|_*,\quad
 C=\|f_\nu+h f_{\nu*P_0}\|_* .
$$
The contribution of zero and one retained arrival has norm $\theta C$. The omitted part of one arrival costs at most $\theta h(1-b)G$. For **every** $l\ge2$ the full conditional law costs at most
$$
 \|f_{\nu*P}\|_*\le H+(1-b)G
$$
by factoring out the first convolution and using contraction. Thus the norm for the head differs from $\theta C$ by at most
$$
 R=\theta h(1-b)G+\big(1-\theta(1+h)\big)\big(H+(1-b)G\big).
$$
This uses the spread from just one arrival for all subsequent counts. In particular it remains effective when two arrivals are too frequent to discard by their full mass.

The remaining displacement is an independent $u2^{-g}T'$, with $T'$ a copy of $T$. It can only lower the continuous norm. The normalized box and its translate by $y$ differ in half-integral by at most $|y|/u$, by the symmetric difference on the real line followed by periodization. Since $\mathbb E|T|<4/k$, the reverse loss is at most $4/(k2^g)$. Therefore
$$
 \theta C-R-\frac4{k2^g}-\frac1{2m}
 \ \le V_n\le\
 \theta C+R+\frac1{2m}.
$$
The probability argument extends to signed marks with their actual thinned intensity and an absolute first moment. For a different rational orbit the atoms and lifting mesh must be justified separately.

## Exact evaluation

Run [crossing.py](crossing.py) under Python with `-I -B` and again with `-I -B -O`. Only integers and rational numbers are used. The guard is five. Each discarded valuation, oversize product or floor loss reduces a retained mass. The denominator is $Q=10^{15}$. Process primes through 4000. For each take $a=v+1$ through 41 while $p^a\le pQ$, group by the odd part of $a$ after rounding $Q(p-1)/p^a$ down and multiply the resulting sublaws, keeping products at most 127. Floor each product in units of $1/Q$. Beyond the cutoff all valuations at most one suffice. The union bound costs at most $\sum_{d>4000}d^{-2}\le1/4000$. Discard grouped weights below $10^5$ in units of $1/Q$ before the final tail factor. The 41 retained masses sum to $999730618897088/Q$.

On the integer circle of length $D=3\cdot2^t$ use width $W=3m2^g$. The two initial right endpoints are $2^t,2^{t+1}$. Shift by $3m a2^{t-i}$ for each retained odd mark $a$ in column $i$. Track the two heights $H_0,H_1$ with unit weights on the grid and integer mark weights on the shifted copies. Include whole turns and split any wrap at zero. The centered numerators are $D H_0-2W$ and $D H_1-2WQbt$. Integrate their positive parts and the positive part of $kQ$ times the first plus the second over the sorted segments. The code stores $Qb$ in the integer variable `b`. The divisors are respectively $2WD$, $2WDtQ$ and $2WDkQ$. Each signed area must vanish. Endpoint values are immaterial to these integrals. The program independently checks the pure-grid norm, mass and contraction.

The alternating Taylor sums through degrees 15 and 14 bracket $\theta$. Use the lower value in the two-or-more probability and the upper in the one-arrival error when bounding $R$ from above. Round the final interval endpoints outwards only. The fixture also pins every exact rational endpoint and retained mark weight before decimal rounding. With $s$ mark values the sweep takes $O(st\log(st))$ integer comparisons and $O(st)$ stored events. No array indexed by all words is used.

For general precision one can retain the first $d$ convolution powers, grouping coincident shifts. For each retained count charge lost probability $1-b^l$ times $G$ within that count. Bound the remaining Poisson tail by the one-arrival bound above, or by the corresponding last retained bound. Precision beyond the fixed mesh allowance at fixed $j$ requires a direct discrete calculation. For fixed length the full digit law can also be bracketed by truncating the column series and putting a diminishing guard on both sides of every cell boundary, charging the displacement tail by Markov's inequality. Atomlessness ensures that bound tends to zero as the guard shrinks and precision increases. This is an approximation procedure. Exact equality to a requested level need not be detected in finite time.

The calculation supplies no rate in the number of observed digits. The arithmetic identification remains external. Internal AI review does not constitute human peer review.
