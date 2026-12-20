# Phase 78 B · Independent referee report

## Summary

**REVISE.** The binary steering theorem, the failure of the two specific single-repair constructions and simultaneous almost-sure normality in the continuous model survive. The grouped construction preserves the LS-19 normality family with the original exclusions. The statement about every LS-19 conclusion, the stage-plus-lookahead count and the claimed reduction to Q79 do not survive. The target remains open.

Reviewed commit **d5ed351dc60a589ff5b37ebc1115af0352f6470f**, tree **995e188ca1a10dea99413bf21da7472d475917f2**, clean worktree before review. Below, R means `notes/phase78/Partitions/README.md`, C means `notes/phase78/Partitions/checker.py`, and bare Lean filenames are under `NormalityChecker/`. Line numbers refer to that commit. I read R 1–329, C 1–526 and all 75 expected lines, traced the cited repository hypotheses, independently derived the estimates and tested the finite claims on Hail. One OpenAI reviewer performed the proof, boundary, computation and scope passes sequentially. No children, Lean rebuild, novelty assessment or separate audit files. Cross-model review is not independent human peer review.

| Claim | Verdict | Strongest surviving version |
|---|---|---|
| B1 | ACCEPT | Exact real-cutoff bound and injective finite restrictions, including partial sums. |
| B2 | ACCEPT | For each fixed translation and compatible prescriptions, all but at most two served digits can avoid zero. The strict run hypothesis implies failure of normality. |
| B3 | ACCEPT WITH MINOR REVISIONS | For partitions, an even gap bound $G$ gives base $3^{G+2}$. Both named constructions fail even simple normality at $x=0$ in base 729 for some proper union. |
| B4 | REVISE | All classes infinite and thin, same eventual-constant normality family for nonconstant bounded integer patterns, stated birth bounds for $L\ge3$, no fixed steering hypothesis. Finite group repairs replace singleton repairs. |
| B5 | ACCEPT WITH MINOR REVISIONS | For every fixed zero-density sequence of positive odd births, almost surely all nonempty subsums work simultaneously for the fixed countable list in every integer base. The limitation concerns the three specified inequalities. |
| B6 | REJECT | The finite uniform-event lemma and restriction lower bound stand. The stated lookahead bound is false. A corrected large disparity survives for direct per-restriction charging. |
| B7 | ACCEPT WITH MINOR REVISIONS | The two residue identities and mark-free prefix approximation stand. The actual alternating sum needs the omitted-mark correction. Separate claims in §5.1 require revision. |
| Q79 | REVISE | A meaningful open fixed-background problem. Box dimension zero survives for the grouped construction. The ratio hypothesis fails there, and the implication to the target is unsupported. |
| checker | REVISE | Exact replay succeeds. A–F support the narrower finite assertions below. G uses the wrong lookahead radius. |

## Main mathematical concerns

### B4 · False statement and inapplicable citation · major, confidence 1.00

R 14, 198, 219, 284, “every $S$ with $J\cap S$ finite or cofinite”. Take the list containing zero, $R$ the even labels and $S=\varnothing$. The asserted value is zero. For $S=\mathbb N$ and a list containing $-\ell$ the value is also zero. Even with the list just $\{0\}$, the latter claim would settle the diagonal. `notes/phase77/Results.md` 339–346 explicitly requires a nonempty proper set. Insert that condition, with cofiniteness **relative to $J$**, and specify bounded **integer** $c$ and integer $a$ throughout. The odd-label clause already has the needed exclusions.

“The conclusions of LS-19 hold” also includes its structural item (3), `notes/phase77/Results.md` 292 and `Phase77Repair.lean` 393–395. With the designated cores $D_{j(k)}\setminus\mathrm{col}_{j(k)}=g_k$ has many elements for large full groups. For the actual staircase there are no marks through 16, so the first groups are $\{1\},\{3\},\{5,7,9\}$. Replace “every conclusion” by the normality, diagonal selection and rational identity conclusions with **finite** extras. No claim about an alternative choice of cores is needed.

### B6 · False lookahead count · critical for Proposition 8.1, confidence 1.00

R 16, 259–263 and C 490–506, “one stage together with its lookahead”. `Phase75Bridge.lean` 19–33, 116–140, `Phase76Partition.lean` 616, `Phase76Pool.lean` 105–109, 219, 391–408 and `papers/public-2612/normal-partitions/source/partition.txt` 38–45, 66–74 give different radii for the two draws. Lean starts at $s=0$. With the stated staircase the two widths are **1 and 2**, the radii **32 and $2^{32}$**, and the primes $31$ and $p'$, where $5\le p'\le2^{32}$. Even **one** lookahead pool has at least
$$
(p')^{2\cdot2^{32}-2}/24>2^{1590}
$$
choices by the entries and pool lower bounds. Using five copies of $31^{64}$ does not dominate this space. Conditioning on the lookahead would change the probability space.

For the actual two draws use
$$
\log_2|\Omega| < 318+2\cdot32\cdot2^{33}=549755814206<2^{40}.
$$
Indeed $31^{64}<2^{318}$ and each later pool is at most $(p')^{2\cdot2^{32}}$. At $M=2^{16384}$ we have $T_4<M<2M<T_5$, so $\beta(M)\ge\lceil2^{16383}/5\rceil>2^{16380}$. Thus even the corrected outcome count is dwarfed by $2^{\beta(M)}$. Replace the exponent throughout R, C and the expected output. A symbolic bound avoids materializing the second menu.

### B6 · Unsupported necessity and diagonal inference · major, confidence 0.99

R 19, 67, 191, 263–265, “Any successful charging” and “their shell digits agree”. In a uniform space summing probabilities below one implies fewer than $|\Omega|$ **nonempty** indexed events. It gives no lower bound in terms of all restrictions alone. For example, on two points let one event be a singleton and arbitrarily many others be empty. Grouping or a common estimate can also control many restrictions together. A restriction count for each realized partition does not itself specify one common family of nonempty bad events across menu outcomes. Drop the claimed universal randomness budget, the asserted necessity of residual randomization, and the claim that alternatives are exhausted. Count bits with $\log_2$, if used.

The Phase 76 estimate $2K/B+p^{-4R}$ bounds a **second moment** for a test with an active nonzero coefficient and fixed remaining phases (`notes/phase76/Results.md` 92–111). Markov at $1/R$ introduces $R^2$. Even multiplying just $31^{-128}>2^{-640}$ by $2^{\beta(2M)}$ gives a product above $2^{2^{16380}-640}$. This defeats that proposed numerical bound. It neither lower-bounds actual failure probabilities nor establishes the moment hypothesis for redistributed labels. At R 191 the zero phase coefficient is real, but constancy on a single finite pool need not persist for one fixed pattern, or disable another active label. The number of distinct residual assignments on a pool is $2^{|\mathrm{im}\,\lambda|}$, possibly smaller when labels repeat. Restrict the claim to failure of that direct application of Lemma 2.

For Remark 8.2 the bound $3^{-2M}$ concerns the **values**. It gives no automatic digit agreement. A number just below $1/3$ can differ from $1/3$ in its very first trit. With $x=0$ and uniform ternary Fourier control, the correct transfer on every prefix of $[M,2M)$ normalized by $M$ has error at most
$$
(2\pi |h|/M)3^{-2M}\sum_{n=M}^{2M-1}3^n\le\pi|h|/M.
$$
For general fixed $b$ take all classes born through $\lceil2M\log_3 b\rceil$ or farther, still a proper finite choice. Uniform control of these proper extensions would imply diagonal normality in the corresponding base. Nonconstancy by $M/2$ is one possible restriction among many. Section 13 does not impose it.

### B4 / Q79 · False asymptotic identification · major, confidence 0.99

R 149, 225, 269, 317–321, “exactly a set of this kind”. Group starts need not have gaps tending to infinity. This occurs even with the actual `stair` columns, independently of their selected ranks.

Write $R_s$ for `radius s`. The definitions in `Phase75Bridge.lean` 116–133, 302–339, `Phase75Cancel.lean` 270 and `Phase76Partition.lean` 21–30, 616 give
$$
T_{s+3}<R_s,\qquad R_s^3<T_{s+4},\qquad
2^{8R_s}\le m\le R_s^{10R_s}
$$
for each selected mark. The first two hold at 32 and propagate by exponentiation using $3R_s<R_s^3$. Since $10R_s\log_2 R_s<R_s^3$, stage $s$ lies strictly inside range $\rho=s+5$, far from both ends. Hence exactly $\rho-4$ marks lie in each such range. For arbitrarily large $\rho=2^d$, the residual count
$$
(T_\rho-T_{\rho-1})/2-(\rho-4)\equiv4\pmod{\rho}
$$
because both half-towers are multiples of $\rho$. The cap $k+1$ is inactive there, since preceding ranges already supplied more than $\rho$ groups. The last group therefore has four elements, starting at $m=T_\rho-7$, and the next starts at $m+8$. Their weight ratio is at least $(8/9)3^{-8}m/(m+8)$. It cannot tend to zero. There are also interruptions at marks, and the tower-block example spends the first part of a range on old labels. Delete the periodicity and all-cuts statements outside uninterrupted full groups.

For a valid replacement, the number of group starts through $X$ is $o(X)$ by the same group count as B4 below. Fix these bits. The unchosen groups start past $X$ and their total is at most $3^{-\lfloor X\rfloor}$. This gives $2^{o(X)}$ intervals at that scale, hence upper box dimension zero. Compactness follows by uniform convergence on the compact binary product. Q79's own ratio condition also suffices, since $-\log_3\gamma_n$ grows superlinearly and the tail after $n$ is eventually at most $2\gamma_{n+1}$.

R 320–321, “the missing input” and “a union bound cannot decide Q79”, go beyond this. Q79 asks for one signed subtraction in base 3. The target needs coupled disjoint columns, every relevant pattern, listed translations and all admissible bases. Independence of the layout alone supplies no such implication. An upper bound $2^{o(M)}$ supplies no lower bound on the number of required bad events. For instance $\gamma_k=3^{-T_k}$ uses only $O(L(2M)+1)$ bits at the proposed resolution. Keep Q79 as an open test, or ask it for compact sets of upper box dimension zero. LS-12 (`Phase75Normal.lean` 27–31) handles the countable analogue with $1\notin D$. LS-14 (`notes/phase75/Results.md` 321–359) concerns one worst-case background with a potentially $D$-dependent constant. If backgrounds may follow $D$, use $\gamma_1=U(D)>0$ with rapidly decreasing successors, or use the zero subsum for empty $D$. This is the BA-309 order reversal, unavailable for a fixed list.

### B7 · False converse in the repair analysis · major, confidence 1.00

R 155–167, “That happens exactly when the tail” and “It lies in no countable family”. `Phase77Repair.lean` 276–290 assumes termwise eventual constancy, which suffices for a rational correction. Rationality does not imply vanishing of some tail.

For an actual staircase repair all odd multiples of 3 remain residual by `Phase76Partition.lean` 55. Put $V=U(\mathrm{Res})$. Choose $q=2^{-d}$ with $d\ge1$ larger than the power-of-two exponent of the reduced denominator of $V$ if rational. For irrational $V$ take $d=1$. The weights $v_i=a_{6i+3}$ have $v_i/v_{i+1}\le3\cdot3^6=2187$, and $2187v_0>1$. By `Phase76Adversary.lean` 226–230 or greedy division, digits in $[0,2187]\cap\mathbb Z$ realize $q$ on these terms. Assign them to the corresponding $j(n)$, zero elsewhere. The residual sum is rational with $a=0$. If a tail vanished for **any** integer $a$, then $q-aV$ would be a finite integer sum of odd-denominator terms. This is impossible by the choice of $d$ or irrationality. Replace the equivalence by sufficiency.

Even for binary patterns, choose after selection precisely those residual ranks giving odd multiples of 3. This pattern oscillates, since the pool has density zero and every such multiple is residual. Its sum belongs to the singleton list $\{U(\{6i+3:i\ge0\})\}$ fixed beforehand. What fails is a guarantee for **all** patterns from one countable list, by the first-difference argument of B1. For a tail starting at $N'$ also restrict the selected ranks to $n\ge N'$.

## Other mathematical concerns and proof checks

### B1 · Passed, with local qualifications to Example 3.3

R 23–35, 55–75. `Phase75Bridge.lean` 524–535 uses exactly $T_0=1$, $T_{s+1}=2^{T_s}$, least $s$ with $X\le T_s$. There are $\lceil\lfloor X\rfloor/2\rceil$ odd sites, each occupied once, and exactly $\beta(X)$ occupied labels. Multiplying by their capacity $\max(1,L(X))$ gives the claimed bound, including $X=1$, every tower endpoint and all intermediate real cuts. The first differing term dominates every possible later difference by at least $7a_m/8$ since $a_{m+2i}/a_m=9^{-i}m/(m+2i)$. Each restriction can be extended to a nonempty proper union using two unseen labels.

R 69, “gains one in each later range”, is inaccurate for the initial class since range 1 contains no odds. Start replenishment at range 2. For $\rho\ge2$ there are at least $T_{\rho-1}/2$ odd sites in the range, enough for all earlier classes. Thus each class is infinite and thin, with the stated Fermat sequence for the class of 1. Births from ranges at most $L-2$ contribute at most $T_{L-2}$, and later blocks contribute at most $(X+1)/(2(L-1))+2$, giving density zero. Cite the exact Lemma 3.1 bound rather than $X/(2L(X))$ at $X=1$, where it is undefined. The initial old-class stretch uses twice the earlier class count in site length, not generally asymptotic to $T_{\rho-1}$. Minor, confidence 1.00.

### B2 · Passed, including the adversarial tails

R 81–131. Multiplication by positive denominators gives exactly the two tests in (4.1). Different births can serve one cut, for example 7 and 9 at $k=n=6$. One birth cannot serve two lattice cuts since the next scaling already exceeds $6/5$. Monotonicity orders every choice of representatives. The upper window edge constrains $3^na_m$. The whole scaled class can exceed it. Even placing $m+2$ and many later odd sites in its class gives $\Delta\le9\alpha/8$. All future classes together use disjoint sites above $m$, so their total after scaling is at most $\alpha/8$. Earlier decisions include entire classes. The two upper bounds may safely overcount the same available budget.

Two bad continuations would give a difference modulo one represented both by $q-p\in(-1/B,1/B)$ and by
$$
v\in[447\alpha/512,641\alpha/512]\subset (1/B,1-1/B).
$$
Indeed $447\cdot6/(512\cdot5)>1$ and $641\cdot2/(512\cdot9)+1/27<1$. This covers equality at the upper edge, tail endpoints and passage through zero. Including one reserved label and excluding the other costs at most two cuts, hence at most $2r$ starts. Other prescriptions must respect these reservations. The surviving decisions work for every continuation by positivity and convergence. Normality would give limiting frequency $(B-1)^r/B^r$ by summing the disjoint overlapping-word events. The strict upper-density excess contradicts this. For general $r$ the conclusion is failure of normality, with no general claim about simple normality.

### B3 · Passed after specifying the comparison

R 135–147, 280–285. The exact window in $e(m)=m+\log_3(m/2)$ is left closed and right open, of length $G+\log_3(5/3)$ when $k=G+2$. For a late bracketing chain pair with first member $m\ge2G$ its $e$-gap is at most
$$
G+\log_3(1+G/m)\le G+\log_3(3/2)<G+\log_3(5/3).
$$
Thus the first chain member at or above the left endpoint lies inside. The same argument for the $G/2$ odd residue progressions modulo $G$ verifies the consecutive-odds assertion. There is no accumulated logarithmic drift. `Phase76Adversary.lean` 345–358 requires injective nonzero labels, increasing genuine minima in odd sets and a natural gap bound. A chain in a partition can discard an initial segment containing label zero and round an odd bound down to even. The previous signed conclusion covers every base. The binary result uses the partition hypothesis and one power of three.

For LS-19, `Phase77Repair.lean` 104–115, 127–154, 389–412 and `notes/phase77/Results.md` 277–309 give increasing $j$, increasing residual enumeration and one extra per selected label. For $u=\mathrm{rep}(n)$,
$$
(u+1)/2=n+1+\#(\mathrm{pool}\cap[1,u])\le n+1+L(u)^2.
$$
As $u\to\infty$, $L(u)^2=o(u)$, hence $u\sim2n$ and eventually $u<4n<T_{n+1}\le T_{j(n)+1}<\min\mathrm{col}_{j(n)}$. An earlier column member cannot spoil a late birth. Consecutive residual gaps are $2+2t$ for $t$ intervening marks, at most 6 for actual `mark_unit` columns. Under abstract (T) no constant gap is needed. Disjoint late windows each have at least two odds, and an unserved one consumes marks among at most $L(7J)^2+O(1)$ through cut $6J$. Thus density one suffices even with clusters.

For LS-16, `partition.txt` 89–94, `Phase76Thin.lean` 20–33 and `Phase76Partition.lean` 38, 616–638 attach $2i+1$ **only if residual**. Every mark of column $i$ has $s\ge i$ and exceeds $2s+1$. The same density argument applies. Thus for each $x$ separately one gets a proper binary union with zero digit of frequency zero in base 729. This refutes the target for these constructions, leaving their original existence theorems intact. `papers/public-2612/README.md` 37–45 correctly separates the alternatives. No post-selected translation is needed (`docs/barriers.md` 4249–4257).

R 145, “uncountably many” needs a small addition since $J$ might have finite complement. Density-one many windows contain at least two residual births, leaving infinitely many free even then. For `notes/phase76/Results.md` 340–350 trim $O_G(\log B)$ sites at both ends of each proportional interval to accommodate $e(m)-m$. This yields **upper** start density at least $\delta$ for each fixed $r$. The limiting density need not exist. To recover Proposition 12's stronger simple-normality conclusion use the proportional zero-free intervals directly. If the zero count were $N/3^k+o(N)$, subtracting at the two ends would give a positive count there. Minor, confidence 1.00.

R 41, 147. In the LS-15 construction the arbitrary overhead $\omega$ alone need not give $L\omega(L)=o(X)$. Use `width` $\le s+1$ and `stage_cut` in `Phase76Partition.lean` 19, 158–173 to give $O(L^2)$ marks. The residual has relative density one **among odds**, absolute density $1/2$. `Phase76Union.lean` 64–75 requires a prescribed list containing zero and monotone divergent overhead. Minor, confidence 1.00.

### B4 · Surviving construction and bounds

R 195–225. Use the actual single mark per active column per stage (`Phase76Partition.lean` 28–30, 47–53, 158–173, 616). The aggregate (T)(3) alone does not give the sharper label-dependent bound. A visible mark satisfies $l\le s\le L-2$, even at $X=T_L$. The group is disjoint from all marks by definition and supplies at most $l+1$ sites in total, at most $\max(1,L)$ through $X$. For $L\le l+1$ there is no column contribution, otherwise add $L-1-l$. The intermediate “at most $\min(\rho,l+1)$ afterwards” at R 209 fails for $\rho=0$, where the group still contributes 1. Use $\max(1,\rho)$ throughout. The residual is infinite, finite groups exhaust it, and disjoint infinite columns guarantee infinitude. Local proof correction, confidence 1.00.

For $L\ge3$ charge starts in ranges through $L-2$ to at most $T_{L-2}<\log_2 X$ sites. In the last two ranges groups complete through $X$ of size at least $L-1$ contribute at most $(X+1)/(2(L-1))$. There are at most $L$ early capped groups globally and at most two short end or cutoff groups in those ranges. Add at most $L^2$ column births. This fits the displayed bound including its rounding slack and yields $\beta(X)=o(X)$. Every served cut uses its own birth below $kj+k$, so all fixed $k,r$ start densities vanish.

The diagonal selection in `Phase77Repair.lean` 104–111 takes place independently of the columns. Absolute convergence permits regrouping. For $c_{j(k)}=a$ eventually the exact error is $\sum_{k<N'}(c_{j(k)}-a)U(g_k)\in\mathbb Q$. For nonconstant $c$, $c-a$ is bounded and nonzero somewhere. Apply `Phase76Union.exists_grid` 50–60 and `Phase76Partition.normal` 520–528 to the enlarged countable list $x+z\ell+q$, absorbing the rational error and the requested rational shift. This is the normality mechanism of `Phase77Repair.lean` 360–378. No normality conclusion follows for arbitrary oscillations.

### B5 · Passed for the stated continuous model

R 229–255. Use $t=1,2,\ldots$ consistently for both weights and subsets, as the label convention elsewhere includes zero. For fixed integer $h\ne0$, $b\ge2$ and $x$, $\lambda=\log_3 b>0$. For large $P$ the specified $Q\le3\lambda P$. Directly
$$
\sum_{m_t>Q}w_t\le\frac{65}{64(Q+1)}3^{-Q}\le3^{-Q}
$$
by summing over all integers above $Q$. The factor $1/P$ at R 239 is justified by $\sum_{n=P}^{2P-1} b^n\le b^{2P}/(b-1)$, uniformly over prefixes. This works for $b=2$ as well. At most $2^{\tau(Q)}$ choices matter, with $\tau(Q)\le P\varepsilon_P^4=o(P)$.

Condition on the other truncated coordinates. The first active weight gives a uniform interval of length $\Lambda=b^P/(32m3^m)\ge b^{P/2}/(32\lambda P)$ after scaling. Folding modulo one gives either $\lfloor\Lambda\rfloor$ or $\lceil\Lambda\rceil$ preimages almost everywhere and density error at most $1/\Lambda$. No high-frequency decay assumption on a late weight is needed.

Take $K=\lceil\log_b(8\pi |h|/\varepsilon_P)\rceil$ eventually. Truncation costs at most $\varepsilon_P/4$ and the truncated character has zero mean by summing the roots of unity since $0<|h|<b^K$. Within each residue class the digit blocks are disjoint. A large truncated sum forces a signed real or imaginary component in some class above $\varepsilon_P P/(2\sqrt2 K)$. There are at most $2P/K$ terms there, each in $[-1,1]$. The one-sided exponent is at least $\varepsilon_P^2P/(32K)$. Union over four component signs and $K$ classes. Independence is **within** each component sequence, never needed between real and imaginary parts.

Since $K\varepsilon_P^2\to0$ and $K=O_h(\log P)$, the first exponent after charging patterns is at least $\sqrt P/(64K)$ eventually. The folded-density term is exponentially small after the same charge. The polynomial grid factor is harmless. The sum over dyadic blocks converges, so the probability of any bad block after a given stage tends to zero. Intersect only over countably many $(b,x,h)$. On this one event each nonempty subset, even chosen after the weights, has a fixed first selected index and is active eventually. This includes singletons and infinite sets with arbitrarily long gaps. The starting block can depend on the subset. Grid error at most $1/R'+1/P$ and summing complete and partial blocks give the Weyl limit.

R 15, 19, 231–255. Restrict the barrier to the three displayed bounds, fixed translations and the model. The future total allowed here is $65a_m/512$, whereas actual disjointness gives $a_m/8$, and the model has no prescribed full sum. No conclusion about every possible size constraint follows. Minor scope correction, confidence 1.00.

### B7 · Series and actual residual

R 171–183. Adding the odd Taylor series of $\mathrm{artanh}(1/3)$ and $\arctan(1/3)$ doubles precisely the terms $m\equiv1\bmod4$. Subtracting selects $3\bmod4$. The first function equals $\ell/2$. If marks are absent below $X$, the residual approximation differs by at most the odd tail from $X$ onward. For actual marks put $H(m)=\#\{u<m:u\in\mathrm{pool}\}$. The rank is $(m-1)/2-H(m)$ on the residual. Its even-rank sum equals
$$
\frac{\ell-U(\mathrm{pool})}{2}+
\sum_{m\in\mathrm{Res}}\frac{(-1)^{(m-1)/2+H(m)}}{m3^m}.
$$
Add the selected column form separately. R 183 omits the half-pool subtraction and asserts nonmembership of a specific background without proof. Say membership is unproved. The adaptive witness need not alternate. Moderate local correction, confidence 1.00.

## Exposition and organization

R 11–19, 41–51, 280–294. Separate the results for a particular construction from existence statements. Explicitly retain a prescribed translation list, the integer domain, nonconstant patterns and the nonempty proper union exclusions. R 14 needs $L\ge3$ for the upper bound. R 49 should attach $2i+1$ only when residual. R 19's “clumps” should refer to the precise strict run-density hypothesis. R 149 and 269 should distinguish observed full-group stretches from entire tower ranges.

## Claim and scope assessment

### Checker · Finite certificate only

R 223, 271–273, 292, 296–313. On Hail, x86_64, Python 3.14.4, I streamed unmodified Git blobs via SSH standard input to `python3 -I -B -` and `python3 -I -B -O -`. Compared stdout as bytes with `git show HEAD:notes/phase78/Partitions/expected_output.txt`. Both exited 0 with empty stderr, 75 lines ending `ALL CHECKS PASSED`, about 1 second each including SSH. I used Hail's default interpreter. I did not reproduce the historical Python 3.12/3.13 environment. No source or result files were written on Hail.

| Committed input or observed output | SHA-256 |
|---|---|
| C | `96bcf7101c1f14cb722f0a02edc87853a82078c6d487fb621db3b2f1eba6186a` |
| Expected and both observed outputs | `e59ac796e1875b6a63701a466c77245994ca641d502055c4eab72c5b93514e67` |

- **A–B, C 25–178.** Exact rational constants and integer comparisons. A's weakened-edge control tests the endpoint only. A strict interior failure also follows with $\alpha=1.01/B,\Delta=\alpha,T=65\alpha/512,y_0=-T$. Both choices can hit using tails $T,0$. The window scan starts at $n-30$, so its “All odd” description is unsafe for unbounded $n$. In the tested range $n\le200001$ earlier indices fail the upper inequality since $m<9\cdot3^{30}$. I independently bisected the increasing products $m3^m$ against both integer thresholds on Hail for $k=4,6,8,10,12$ through $j=419$, extending $k=6$ through 519. Exact agreement. C 173–178 tests every odd residue progression started in $[1,G]$. It excludes arbitrary delayed chains. Qualify those labels. Minor, confidence 1.00.
- **C, C 182–266.** The singleton toy, floor for negative inputs, reserved 1 and 3, wrap test including equality at one, and final $9a_{463}/8$ bound are sound for all 77 selected cuts and all three translations. The fixed-union INFO line counts a truncated value only. No general class-weight or infinite-frequency result is certified.
- **D, C 270–419.** The fixed disjoint marks test counts only. They violate the actual arithmetic mark conditions. Checking counts at every odd insertion suffices by monotonicity between insertions. C 361 uses bit length and omits $2L$ but tests a stricter upper bound since bit length is at most $\log_2 X+1$. I independently checked all six points with $\lfloor\log_2 X\rfloor$ in the full formula. The measured run fractions use only complete starts in the printed interior window. C 381–392 uses distinct tags for columns and residual labels without specifying $J$. This can model a $J$ avoiding the four visible columns. I also merged residual rank $n$ into label $2n+1$ on Hail and recovered density one on the same late window. State the choice of $J$ and actual endpoints. C 279, 301 have assertions disabled by `-O`, harmless for these fixed inputs. C 347 tests coverage only, with uniqueness following from the fixture and construction. C 419 compares four entries though it prints five. Minor, confidence 1.00.
- **E–F, C 423–484.** Exact rational regrouping through 301 checks the first five correction groups. C 451 selects **odd** ranks, complementary to R 171. It checks a finite alternating decomposition only. F uses the correct $81/80$ geometric tail, independent logarithm tail and two successive alternating sums. Overlap and hull width below $10^{-150}$ certify agreement at that precision. The minus-sign control compares truncations. The exact infinite identities follow by the series proof.
- **G, C 488–506.** Major, confidence 1.00. C 496 computes five times the bit length of the **first** menu cap. It never inspects the next radius. C 502–506 do not check the claimed ratio with the actual sample space. Use the symbolic two-radius calculation above and test the desired exponent difference directly. Keep the finite numerical comparison separate from the false universal inference. Passing both modes certifies neither that inference nor the printed lookahead bound.

### Classical inputs checked

On 2026-12-20 I checked [Hoeffding (1963), Theorem 2, equation (2.6)](https://www.cs.rpi.edu/academics/courses/spring06/random/hoefding.pdf) for independent bounded real variables and [Maxfield (1953), Theorems 2 and 3](https://msp.org/pjm/1953/3-1/pjm-v3-n1-p13-s.pdf) in dimension one. The former gives the signed-component bound above. The latter bridges overlapping words and simple normality in all powers, so normality in base 3 implies normality in the indicated power. The reverse direction follows by grouping into aligned blocks and averaging offsets. The required Weyl-to-words implication for integer $b\ge2$ is also explicit in `Correlations.lean` 113–125. I used the summable union bound directly. No independent historical attribution check for Weyl or the speculative Kamae–Weiss remark, which supplies no premise here.

## Questions for the authors

Can one control a fixed **compact upper-box-dimension-zero** family at LS-12 cost without a consecutive-ratio condition? This would address the boundary example. A separate argument would still be needed for simultaneous columns and the coupled residual choices.

## Suggested revisions

Correct the B4 exclusions and scope, replace B6 and checker G together, remove the converse in §5.1, and separate Q79 from the construction. Retain the binary obstruction, the corrected grouped theorem and the probabilistic model as paper proofs. Recheck material changes against their new commit.

## Overall assessment

The obstruction applies to both named single-repair algorithms and the grouped layout escapes that obstruction. The probabilistic model rules out a proof based solely on its stated inequalities. Neither the target nor its negation, the true alternating union, or normality of the logarithm is established.
