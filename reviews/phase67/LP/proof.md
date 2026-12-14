# Candidate E · Separated pairs for log 2 and π

**Verdict.** The proposed matching inequalities hold. The maximum matching has an exact formula, and for small discrepancy deficits its full threshold profile recovers the deficit exactly. In the unmodified Taylor and BBP series, every two-cut head difference retains exponentially large odd denominator factors, uniformly over all lags. For BBP, padding both heads by any common number of terms leaves the inverse reduced-denominator bound smaller than the actual shared-tail correction. A positive proportion of separated pairs for either constant remains **Open**. No occurrence or discrepancy benchmark changes.

## 1. Exact matching and discrepancy

**Paper proof**, using the Tutte–Berge formula as **External input** for the exact optimum. Repetitions below are distinct labelled vertices. For any \(N\ge1\) points \(y_i\) on \(\mathbb R/\mathbb Z\), put
\[
D_N=\sup_{0\le a\le c\le1}\left|\frac{\#\{i:y_i\in[a,c)\}}{N}-(c-a)\right|,
\qquad
\delta_N=1-D_N .
\]
The complement of a wrapped half-open arc is a nonwrapped half-open interval, and their signed errors are opposites. Thus the same discrepancy is obtained on all half-open arcs, and
\[
\delta_N=\inf_I\left(|I|+\frac{\#\{i:y_i\notin I\}}N\right).
\]
The infimum can equivalently use closed arcs, including singletons. Each half-open arc is contained in a closed one of the same length. Conversely, enlarging a closed arc of length less than one by an arbitrarily small amount gives half-open arcs containing it. In particular \(\delta_N\le1-1/N\).

For \(0<\rho<1/2\), let \(G_\rho\) join indices at circular distance at least \(\rho\), let \(M_\rho\) be its matching number and let \(A_\rho\) be its independence number. An arc shorter than \(\rho\) misses at least one endpoint of each matching edge. An arc of length at least \(\rho\) pays at least \(\rho\) in length. Thus any matching of size \(m\) witnesses \(\delta_N\ge\min(\rho,m/N)\). For a maximal matching of size \(m\), unmatched vertices are independent. If one remains, all unmatched vertices lie in its open radius-\(\rho\) ball, a length-\(2\rho\) arc. This arc costs at most \(2\rho+2m/N\). If none remains, \(2m/N=1\). These prove the two dispatched inequalities, including \(N=1\) and equality in the separation threshold. The lower bound can use any matching and the upper bound can use any maximal matching. Maximum is needed to assert the exact formula below. In a graph of certified edges of maximum degree \(d\ge1\), a maximal matching of size \(m\) accounts for at most \((2d-1)m\) edges, giving the expected bounded-degree extraction.

**Exact optimum.** For every \(0<\rho<1/2\),
\[
M_\rho=\min\bigl(\lfloor N/2\rfloor,N-A_\rho\bigr).
\tag{1}
\]
To see the geometric input, any disconnected induced graph of \(G_\rho\) is bipartite. If it has an isolated vertex, split the other vertices between the two open half-balls of radius \(\rho\) about that vertex, assigning its coincident copies to either side. No within-side distance reaches \(\rho\). If it has no isolated vertex, consider any component and choose an edge in another component. Rotate and orient the edge's points to \(0,t\) with \(\rho\le t\le1/2\). All points in the first component are at distance strictly below \(\rho\) from both endpoints. In the lift \((-\rho,\rho)\), the intersection is the union of \((t-\rho,\rho)\) and \((-\rho,t+\rho-1)\), omitting empty intervals. Their lengths are at most \(\rho\), so each is independent. This applies to every component.

Every matching uses at least one vertex outside any independent set per edge, proving the upper bound in (1). If \(M_\rho<\lfloor N/2\rfloor\), the Tutte–Berge formula provides a vertex set \(U\) such that \(N-2M_\rho=o(G_\rho-U)-|U|\), where \(o\) counts odd components. The left side is at least two, so the induced remainder is disconnected. Choose the larger color class in each of its bipartite components. Their union is independent and has size at least \((N-|U|+o(G_\rho-U))/2=N-M_\rho\). This proves equality. [Goemans, *Lecture notes on non-bipartite matching*, Theorem 2.1](https://math.mit.edu/~goemans/18433S15/matching-nonbip-notes.pdf).

When \(0<\rho\le1/3\), \(A_\rho=K_\rho\), the largest population of an arc of length strictly below \(\rho\). Indeed lift any nonempty independent set about one of its points to \((-\rho,\rho)\). For the lift extremes the complementary gap is greater than \(1-2\rho\ge\rho\). Their cyclic distance is below \(\rho\), hence their span is below \(\rho\). This fails above \(1/3\): the three equally spaced points are independent for \(\rho>1/3\), but no short arc contains all three. Formula (1) remains valid there.

If \(M_\rho<\lfloor N/2\rfloor\), an independent set of \(N-M_\rho\) vertices lies in an arc of length at most \(2\rho\) and, for \(\rho\le1/3\), strictly less than \(\rho\). Thus
\[
\delta_N < \rho+M_\rho/N \quad (0<\rho\le1/3,\ M_\rho<\lfloor N/2\rfloor).
\tag{2}
\]
The general bound in this branch is \(\delta_N\le 2\rho+M_\rho/N\). For \(N\ge2\) the exact profile identity is
\[
\min(\delta_N,1/3)=
\min\left(1/3,\inf_{0<\rho\le1/3}(\rho+M_\rho/N)\right).
\tag{3}
\]
For any term below \(1/3\), the matching is unsaturated because \(\lfloor N/2\rfloor/N\ge1/3\). Then (2) applies. Conversely, if \(\delta_N<1/3\), take an arc with cost arbitrarily close to \(\delta_N\) and length \(\ell<1/3\). As \(\rho\) decreases to \(\ell\) from above, the matching number is bounded by the number of misses. This also handles a minimizing singleton. Identity (3) follows, including equality at the cap.

For each feasible \(N,m,\rho\), masses \(N-m,m\) at points of distance exactly \(\rho\) give \(M_\rho=m\) and \(\delta_N=\min(\rho,m/N)\). This proves sharpness of the dispatched lower bound. The two coefficients in (2) cannot be reduced uniformly. Two nearly \(\rho\)-separated points with \(N=2\) and \(M_\rho=0\) approach the length contribution. Two piles with a minority at distance \(1/2\), and \(\rho\) tending to zero, approach the miss contribution. Full matching alone behaves differently. For example an even uniform grid has a full matching at every \(\rho<1/2\) while its deficit tends to one.

**Actual-orbit quantifiers.** For \(y_i=\{b^i x\}\), \(D_b^-(x)<1\) if and only if there exist \(\rho,\eta>0\) with \(M_\rho(N)\ge\eta N\) at unbounded cuts. For \(D_b^+(x)<1\), require that inequality at every sufficiently late cut. Both directions follow from the dispatched bounds, taking \(\rho<\epsilon/4\) if the deficit is at least \(\epsilon\). An individual large star can have matching number one.

The original signed-mode method gives a logarithmic consequence for actual orbit pairs. For even \(b\), let \(m(N)\) be the smallest signed-mode mismatch fraction of Phase 65. If \(0<\rho\le1/(2b^2)\) and \(M_\rho\) is unsaturated, the short arc from (1) contains more than \(\lceil N/2\rceil\) points, so it contains adjacent orbit hits. The Phase 65 per-hit argument then puts every hit into the same signed-increment mode, including the final hit. Thus \(M_\rho(N)\ge\min(\lfloor N/2\rfloor,Nm(N))\). The previously checked mismatch rates therefore give \(M_\rho(N)\gg\log N\) for both actual targets at any such fixed \(\rho\). This transfers known mismatch estimates to geometrically separated pairs. [Pinned Phase 65 finite bounds and rate inputs](https://github.com/eldernos/MathematicsResearch/blob/5a7a92ca5f713123fd7196a62b4ff2a7c9c1a0cd/notes/phase65/w1-lp-ln2-pi-neon.md).

## 2. Denominator obstruction with the initialized heads

**Paper proof** with **External input** from the prime number theorem, including fixed arithmetic progressions modulo eight. Use the literal heads \(H_n\) and tails \(\tau_n=b^n x-H_n\) of the two primary series. For log 2, \(b=4\) and \(H_n=\sum_{k=1}^{2n}2^{2n-k}/k\). For \(\pi\), \(b=16\) and \(H_n=\sum_{k=0}^n16^{n-k}c_k\), with
\[
c_k=\frac4{8k+1}-\frac2{8k+4}-\frac1{8k+5}-\frac1{8k+6}.
\]
Take \(0\le i<j\), \(r=j-i\), and write \(Q_{i,j}\) for the reduced denominator of \(H_j-H_i\). The product of the following surviving primes divides \(Q_{i,j}\).

- **Taylor.** Take odd primes \(j<p\le2j\). The later head has only the term \(k=p\) with denominator divisible by \(p\). If \(p>2i\), the earlier head has none. Otherwise subtracting gives the residue of \(2^{2i-p}(4^r-1)/p\) after omitting the terms with denominators prime to \(p\). Thus a fresh \(p\) always survives and a shared \(p\) survives precisely when \(p\nmid 4^r-1\).
- **BBP.** Take \(4j+3<p\le8j+5\) with \(p\equiv1,5\bmod8\). Since \(2p>8j+6\), there is a unique denominator divisible by \(p\) at the later cut, with coefficient \(4\) or \(-1\). It occurs at row \((p-s)/8\), where \(s=1,5\), respectively. The earlier head contains this term precisely when \(p\le8i+5\). The same calculation gives survival for every fresh \(p\) and for shared \(p\) exactly when \(p\nmid16^r-1\). The other denominator offsets cannot contribute at these primes.

Write \(P_j\) for the selected prime window. Its total log mass is \(aj+o(j)\), with \((a,s)=(1,2)\) for Taylor and \((a,s)=(2,4)\) for BBP. The fresh log mass is \(\min(aj,sr)+o(j)\) by the same prime number theorem. The errors are uniform in \(i\), as every argument of the relevant prime-sum functions is at most a fixed multiple of \(j\). Indeed if \(e(t)=o(t)\), then \(\sup_{0\le t\le Cj}|e(t)|=o(j)\). The log mass that the common multiplier can remove is at most \(\log(b^r-1)<r\log b\). Consequently, with \(Q^{\rm odd}\) denoting the odd part,
\[
\log Q_{i,j}^{\rm odd}\ge
\max\bigl(\min(aj,sr),aj-r\log b\bigr)-o(j)
\ge \left(\frac{as}{s+\log b}-o(1)\right)j .
\tag{4}
\]
The last minimum over \(r\) occurs at \(r=aj/(s+\log b)\) in the continuous relaxation. The constants are \(2/(2+\log 4)\) and \(8/(4+\log 16)\), respectively. In particular there is no lag within a prefix that cancels all the selected large primes for any sufficiently late right endpoint, even when the lag depends on the pair. Denominator factors sharing the base are irrelevant to this lower bound. [Elkies, *Introduction to Analytic Number Theory*](https://abel.math.harvard.edu/~elkies/M229.26/index.html), [Bennett, Martin, O’Bryant and Rechnitzer, *Explicit bounds for primes in arithmetic progressions*](https://arxiv.org/abs/1802.00085).

In fact for any fixed \(\epsilon>0\), all but \(O_\epsilon(j/\log j)\) choices of \(r\in[1,j]\) retain log mass at least \((a-\epsilon)j\) once \(j\) is large. An odd prime \(p\) can divide \(b^r-1\) for at most \(j/\operatorname{ord}_p(b)\) lags, and \(\log p<\log b\cdot\operatorname{ord}_p(b)\). Thus summing the lost mass over all lags gives at most \(j\log b\,|P_j|=O(j^2/\log j)\). Charge the lags losing at least \(\epsilon j/2\) and use the formula for total mass.

The Phase 65 report upper-bounds the clearing denominator of one head, even identifying which top BBP primes are omitted. Formula (4) is a uniform lower bound for what survives subtraction of two initialized heads. This is an obstruction to simplifying the actual pair calculation via an adaptive denominator-cancelling lag. It is compatible with either large or small modular separation of the actual rational numerator. [Phase 65 comparison, Sections 2.3 and 3.3](https://github.com/eldernos/MathematicsResearch/blob/5a7a92ca5f713123fd7196a62b4ff2a7c9c1a0cd/notes/phase65/w1-lp-ln2-pi-neon.md).

## 3. Shared error and padding

The exact real identity is
\[
(b^j-b^i)x=H_j-H_i+\tau_j-\tau_i .
\tag{5}
\]
The same \(x\) occurs in both residuals. The Taylor tail has the form \(\tau_n=\sum_{u\ge1}2^{-u}/(2n+u)\). For BBP the coefficient has the exact positive decomposition, with \(t=8k\),
\[
c_k=\frac6{(t+1)(t+4)}+\frac4{(t+1)(t+5)}+\frac5{(t+1)(t+6)},\qquad
\tau_n=\sum_{u\ge1}16^{-u}c_{n+u}.
\]
Both tails decrease strictly in \(n\), so (5) always has a negative correction. From the first summand at two successive cuts, for \(j\ge1\),
\[
\tau_i-\tau_j\ge\tau_{j-1}-\tau_j
\ge
\begin{cases}
\displaystyle \frac{1}{(2j-1)(2j+1)}, & x=\log 2,\\[4pt]
\displaystyle\frac{6}{16}\left(
\frac1{(8j+1)(8j+4)}-\frac1{(8j+9)(8j+12)}\right), & x=\pi.
\end{cases}
\tag{6}
\]
These are polynomial lower bounds of orders \(j^{-2}\) and \(j^{-3}\). For the script's one-cut BBP enclosures, use the upper bound \(\tau_n<1/((8n+9)(8n+12))\). For the lower, use normalized weights \(15\cdot16^{-u}\) of mean \(16/15\) and Jensen's inequality for each strictly convex reciprocal product. Replacing \(t\) by \(8n+128/15\) in the displayed decomposition and dividing by \(15\) gives a strict lower bound. Phase 65 already proves BBP positivity. The new use here is the directed two-cut estimate and the comparison with the surviving denominator.

At each right cut one can instead introduce a single \(\tau_j\), and obtain both phases as \(H_j+\tau_j\) and \(b^{-r}(H_j+\tau_j)\) before reduction modulo one. An atanh or Machin enclosure for \(x\) gives a second constraint on that same variable. For any rigorous shared enclosure \([L,U]\) for \(x\), the true difference lies in \([(b^j-b^i)L,(b^j-b^i)U]\). Separation is certified when this real interval stays at distance at least \(\rho\) from every integer. Both endpoints and all wraps inside the interval matter. For log 2 the companion head uses \(2\operatorname{atanh}(1/3)\), with a positive omitted tail below \(9/[4(2m+1)3^{2m+1}]\) after \(m\) terms. For \(\pi\), successive partial sums of each alternating arctangent series bracket the arctangent. The Machin identity follows from the double-angle formulas giving \(\tan(4\arctan(1/5))=120/119\) and \(\tan(4\arctan(1/5)-\arctan(1/239))=1\) on \((0,\pi/2)\). The independent BBP identity is the standard published formula. [Bailey, *BBP-type formulas for constants*](https://www.davidhbailey.com/dhbpapers/bbp-formulas.pdf).

**Padding obstruction.** For any integer \(L\ge0\), padding both cuts by \(L\) radix steps keeps the exact common-tail identity
\[
(b^j-b^i)x=b^{-L}(H_{j+L}-H_{i+L})+
b^{-L}(\tau_{j+L}-\tau_{i+L}).
\tag{7}
\]
Let \(Q(L)\) be the reduced denominator of the rational term in (7). Put \(J=j+L\), \(I=i+L\). Its odd part is unchanged by scaling \(b^{-L}\), so (4) applies with \(J\). For both constants and every choice \(L=o(j)\), the inverse-denominator clearance \(1/Q(L)\) is exponentially smaller than the actual absolute shared-tail correction, uniformly in the lag. This follows from (6), since the correction is at least \(b^{-L}\) times an inverse polynomial in \(J\).

For the actual BBP head the same conclusion holds **uniformly for all \(L\ge0\)**. Indeed the reduced form before common-factor cancellation may be written
\[
c_k=\frac{120k^2+151k+47}{(2k+1)(4k+3)(8k+1)(8k+5)}.
\]
The numerator difference at distinct integers \(m,n\) equals \((m-n)(120(m+n)+151)\). The denominators are odd and their difference is divisible by \(2(m-n)\), since each factor has even slope. Thus \(v_2(c_m-c_n)=v_2(m-n)\). Now split the literal heads at the earlier initial index:
\[
H_J-H_I=\sum_{u=0}^I16^u(c_{J-u}-c_{I-u})
        +\sum_{u=I+1}^J16^u c_{J-u}.
\]
The first sum has valuation \(v_2(r)\) by its \(u=0\) term. The second sum has valuation at least \(4(I+1)\), so for \(v_2(r)<4(I+1)\) the valuation of the difference is exactly \(v_2(r)\). Scaling by \(16^{-L}\) therefore gives the bound \(Q(L)\ge 16^L Q(L)^{\rm odd}/r\). In the excluded case \(v_2(r)\ge4(I+1)\), we still have \(16^L\le16^I< 2^{v_2(r)}\le r\) and the same bound follows from the odd part alone. Thus \(1/Q(L)\le 16^{-L}r\exp(-c J)\) for a fixed \(c>0\) and all sufficiently large \(j\). Divide by the lower bound of order \(16^{-L}J^{-3}\) in (6). The ratio tends to zero uniformly in \(i,L\), because \(r\le J\).

This excludes a proof step that uses only \(\|P/Q\|\ge1/Q\) for a nonintegral rational head and then subtracts a bound for the shared correction. Even arbitrary equal-length padding of the actual BBP heads cannot make that test yield positive clearance. A comparison that uses the actual numerator residue, or uses the independent Machin enclosure to resolve it, has a different premise. The proof uses the unchanged initial BBP row, every original coefficient and the shared correction. Perturbed heads in the earlier surrogate results address different implications.

## 4. Review status and exact checks

- **Accepted.** The dispatched inequalities, endpoint conventions, optimum (1), small-deficit profile (3) and the two orbit quantifier equivalences have paper proofs. The short-arc claim above \(1/3\) is refuted by the equally spaced triple. The matching-only equivalences recover the same asymptotic goal as the Phase 65 signed criterion, with new geometric finite information and no stronger asymptotic conclusion for either named constant.
- **Obstructed.** The large-prime cancellation plan cannot remove all selected primes, and the paper padding bound for BBP blocks the elementary inverse-denominator clearance test with the original residual. The prior per-position and perturbed-head barriers remain separate. [Phase 65 barrier BA-305](https://github.com/eldernos/MathematicsResearch/blob/5a7a92ca5f713123fd7196a62b4ff2a7c9c1a0cd/docs/atlas/barriers.toml#L4903).
- **Open.** For some fixed \(0<\rho\le 1/3\) and \(\eta>0\), prove that every arc of length strictly below \(\rho\) misses at least \(\eta N\) actual points at common unbounded cuts, or uniformly on late cuts. This is the exact new arithmetic input needed by the matching route. Positive proportions require a collective estimate on actual residues. None follows from denominator size, tail signs, logarithmic mode counts or finite measurements.
- **Source scope.** Phase 65 receipt pin 5a7a92ca5f713123fd7196a62b4ff2a7c9c1a0cd and mathematical pin 3d6cdd17fec4052534dc342a7fe4e061d44367da. The Phase 66 signed-sum and correction notes and manifest match their corresponding members of the release archive byte for byte by SHA-256. The release archive hash is 970cdccb57b0037640f78ed8df5292dc5a457160e556ac0908d4660017ce8244 and the manifest hash is 6f5f7e44eb91b855d81acd4de3f65a96874ca6237b2b43f155bb8b2aa7628a5d. The loose signed-sum and correction hashes are cd7f390c096e6fd341026c1625eb45f24af352156c731785d1ca6c44a67db54c and 010948b2839efbb2c7ec124f99e3b2fd8864380f8670f1b1226e9e13d90d0bfc. The Phase 66 Lean replay was outside this team's task. The external source search located the standard matching and prime-sum inputs. Priority of the resulting special-case matching formula and the denominator obstruction remains unverified. [Phase 65 checkpoint](https://github.com/eldernos/MathematicsResearch/blob/5a7a92ca5f713123fd7196a62b4ff2a7c9c1a0cd/notes/phase65/CHECKPOINT.md).
- **Finite certificate.** [check.py](check.py) compares independent-set and matching enumeration to (1), computes exact closed-arc costs on a grid, checks literal valuations by reduced rational arithmetic, and compares both independent series enclosures for each actual pair. In the finite orbit checks, short-arc populations give the exact optima, and the script also exhibits explicit disjoint sets. Run the commands below. These are finite measurements. No Lean formalization is claimed. Internal AI review is separate from independent human peer review.

    ```sh
    python3 -I -B check.py
    python3 -I -B -O check.py
    ```

Both Hail runs used Python 3.14.4, exited zero, produced empty stderr and yielded byte-identical [output](check.out). The check covered 111,378 threshold instances on 18,563 multisets, 4,560 literal head pairs per constant, 4,555 BBP binary valuations, and both independent real enclosures for every pair of the first 96 points at three thresholds. At separation threshold one third, the respective exact matching optima at cuts 16, 32, 64 and 96 were `8, 16, 30, 48` for log 2 and `8, 15, 32, 48` for π. The other two checked thresholds give full matchings at those cuts.

| Exact check artifact | SHA-256 |
|---|---|
| `check.py` | `c957b410efb03bbda6c75297694fd764d9666642cddb35f8f9e611468cb72971` |
| `check.out` (identical in both runs) | `03157de344948254119acd201c05bedec8b26efa7e0fcc34d3ecff8036223e11` |
