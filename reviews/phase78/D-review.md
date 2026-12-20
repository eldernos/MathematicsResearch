# Phase 78 · D · Reciprocal primes · Wave 2 referee report

Reviewed commit `091d3ed33db57b5e81fd369fcdd6ff688cca8ddb`, tree `efba81bd42f19ddc9eced3aa9ed804e353974092`. Both matched before edits. Independent Codex review on 20 December 2026. One reviewer performed the reconstruction, adversarial checks, source comparison, computation audit and final reconciliation. The assignment supplied pressure points. No children. Cross-model review is not independent human peer review.

All **R**, **C**, **O** line references are to [README.md](../../notes/phase78/Primes/README.md), [check_prime_blocks.py](../../notes/phase78/Primes/check_prime_blocks.py) and [expected_output.txt](../../notes/phase78/Primes/expected_output.txt) respectively at that commit. I read all three. The verdicts cover the associated remarks as well as the headline claims. D-1 through D-6 are paper arguments, D-7 is finite evidence. The Lean declarations are proposals.

## Verdicts and strongest supported statements

**Both placement laws survive.** I found no fatal error in either. The main revisions concern the open-problem list, computability, the secondary variable-length argument and the scope of the finite evidence.

| Claim | Verdict | Strongest supported statement |
| --- | --- | --- |
| D-1 | ACCEPT WITH MINOR REVISIONS | All of Lemma 1.1 and both displayed decimal prefixes. Correct the tail estimate. |
| D-2 | ACCEPT WITH MINOR REVISIONS | Theorem 2.4 for every within-class order under the aggregate atypical-count condition, hence normality of the reciprocal concatenation. Fix the length of a sharpness witness and narrow the prior-art comparison. |
| D-3 | REVISE | For every positive real rate the exponential cap admits a biased nonincreasing family with the stated bias. The displayed recipe need not be computable. A rational choice below repairs even the computable-existence claim. |
| D-4 | ACCEPT | Lemma 3.1, including countably many distinct starts, strict binary margins and all three sharpness witnesses. |
| D-5 | REVISE | Theorem 3.3, its rate, the simple-normality threshold, and both propositions survive. In fact full normality fails for every base at least 3. Repair the secondary concatenation proof. |
| D-6 | ACCEPT WITH MINOR REVISIONS | Exact remainder and circular-distance inequality. Qualify the descriptions of where tails start. |
| D-7 | ACCEPT WITH MINOR REVISIONS | Byte-identical replay and finite results within the ranges below. Correct the lemma number and coverage claims. |
| §6.1 | ACCEPT WITH MINOR REVISIONS | Six valid finite statements elaborate on Lean 4.36.0. State the finite-stream limitation and remove D-5 from the direct coverage claim. |

## Main findings

**D-5 · R36, 447–469 and 482 · major, false open-status claim (confidence 1).** The phrase “or even has infinitely many zeros in base $2$” contradicts R43–47. Finitely many zeros in binary would leave a forbidden all-ones tail, even for a dyadic rational. Delete that question. More substantially, distinguish the scalar bound alone from its proof. The former leaves simple normality unresolved in bases 2 and 3. The latter rules out **full ternary normality**.

Indeed, among the first $N$ sites the complement of the extended union has at most $\pi(N)+1$ runs, all zero by Lemma 3.1. For each fixed $L$ discard at most $L-1$ final sites of each run. Thus

$$
N f_N(0^L) \ge N-\lvert\widetilde U_N\rvert-(L-1)(\pi(N)+1).
$$

For $T_b$ the lower frequency is at least $\delta_b=\max(0,1-1/\log b)$ for **every fixed** $L$. Already $L=3$ gives $0.08976>1/27$. Testing $[0,b^{-L})$ and then sending $L$ to infinity gives $D^-\ge\delta_b$, stronger than R455. The same argument gives $D^-\ge\delta$ whenever extended coverage has limsup at most $1-\delta$ in Propositions 4.1–4.2. This is a paper deduction for integration and recheck. It leaves simple ternary normality and both binary normality questions unresolved for the original lengths.

**D-3 · R275, 301–310 · major, incomplete proof of “a computable family” (confidence 1).** The quantifier includes noncomputable $c$. Choose a noncomputable $c$ small enough that the square-root branch defines $\eta$. Then $\eta$ is noncomputable. For every sufficiently large $k$ the class is nonempty by PNT. Counting middle zeros in the first image recovers $r$ and hence $\eta$ to within $1/(2(k-2))$ by R303. A computable family would compute $\eta$ (one fixed finite threshold may be hardcoded). The problem already occurs before asking how to evaluate $\lceil e^{ck}\rceil$.

Smallest change is to drop “computable” as in R28. To keep the full existential conclusion and the displayed bias, fix a rational $t$ with $\eta<t<2\eta$, use $r=\lceil(1/b+t)m\rceil$, and use group size $\max(1,\lceil\#\mathcal P_k/\#\mathcal B_k\rceil)$ in large classes. For $1/m\le\eta$ the same upper bound $q-1/b\le3\eta$ holds. The zero surplus is at least $(t-\eta)m+1-2/b-2\eta$, eventually positive. Hardcode a sufficiently large integer threshold and $t$ for each fixed pair. All map evaluations then use finite integer operations and satisfy the original cap. This is nonuniform existence.

**D-5 · R488–490, 522–524 · major, false intermediate statements and missing argument (confidence 1).** “has derivative magnitude” is false for the floored function, locally constant off jumps. Also $\ell_\alpha(p)$ need not be $\lfloor\alpha k\rfloor$. For $b=2$, $k=3$, $p=5$, $\alpha=1$, the two lengths are 2 and 3. For $\alpha=2$ the primes 5 and 7 even have different lengths (4 and 5). The claim about the size of the atypical set also needs a lower bound, whereas Lemma 2.2 supplies only an upper bound.

* Split each class by the actual length $\ell=\alpha k+O_\alpha(1)$, at most $\lceil\alpha\rceil+1$ possibilities. Omit length zero and separate $p=b$. Differentiate $b^{k-1+\ell}/t$ **before** flooring on each stratum. The diameter is less than $b^{k+1-\ell}$. For $0<\alpha\le1$ the bad count per stratum is at most $2Lb^{L+1}b^{k-c\ell}$ with $c=\varepsilon^2/(2L\log b)$. Summing gives $o(b^k/k)$. Prior complete classes still supply $\gg_{b,\alpha}b^K$ digits and the final length is $O_\alpha(K)$, so the prefix proof transfers.
* For $\alpha>1$ each stratum is eventually injective. To show why the size comparison fails, $L=1$ suffices. In (2.1) use $m=\ell$ and $r=\lceil(1/b+2\varepsilon)m\rceil$ for small fixed $\varepsilon$. This gives at least $b^m e^{-9mb^2\varepsilon^2/(b-1)}/(m+1)$ atypical strings for large $m$, exceeding $b^k$ for sufficiently small $\varepsilon$. For fixed larger $L$, replace $2\varepsilon$ by $2b^{L-1}\varepsilon$ and sum counts over words beginning in zero, losing at most $L-1$ starts. This only defeats the bare multiplicity comparison. It gives no nonnormality inference for longer concatenations.

## Reconstruction and local corrections

### D-1 · R13–22, 43–106

Writing $b^{k-1}/n=h+u$ with integer $h$ and $0\le u<1$ makes the reduced quotient $\lfloor b^ku\rfloor$. Shifting canonical digits by $k-1$ gives precisely places $k$ through $2k-1$, including $n=1$. At the left endpoint $u=0$. In the interior the unrounded quotient lies strictly between $b^{k-1}$ and $b^k$. For $k\ge2$ the loss from $b^k$ at the first interior point is $b^k/(b^{k-1}+1)>1$, and only increases. Binary $n=1,2,3$ give `0`, `00`, `10`. The margin excludes a noncanonical maximal tail, and infinitely many interior primes ensure positivity. A prime terminates iff it divides $b$. Only $p=b$ loses a whole unit before reduction. A proper prime divisor gives the single digit $b/p$ with no remainder. The composite examples use $1000/16=62+1/2$, $1000/20=50$ and $1000/25=40$.

**R101 · moderate, false bound (confidence 1).** The tail beginning at 19 already contributes $52\cdot10^{-22}>10^{-20}/9$ from 19 alone. Retain this term and bound all starts from $a(23)=25$ onward by $10^{-23}/9$. Together these are less than $10^{-20}$, enough because the partial sum through 17 is a multiple of $10^{-20}$. The placements of 90, 76, 58 and both prefixes are correct.

### D-2 · R114–266

* **R119–142.** Zero has a singleton fiber. For other values equal floors imply $b^{2k-1}(n_2-n_1)<n_1n_2<b^{2k}$, equivalently the mean-value proof with slope magnitude greater than $1/b$. Diameter below $b$ gives at most $b$ integers. Oddness gives at most $\lceil b/2\rceil$ eligible primes above 2. Binary length 1 is empty and length 2 was checked above. In ternary length 2 the images of 3, 5, 7 are `00`, `12`, `10`.
* **R127 · moderate, false sharpness location (confidence 1).** “at $k = 3$ for $b \ge 3$” fails for 3. For $n=9,\ldots,26$ the integer outputs are $0,24,22,20,18,17,16,15,14,13,12,12,11,11,10,10,9,9$. Use $k=4$ for 3 as O13 does (73–75 give 29) and for 2 (13–14 give 9). For every $b\ge4$ take $b^3-2b+1\le n\le b^3-b$. All $b$ integers have quotient floor $b^2+1$ since $b^5/(b^2+j)=b^3-jb+j^2b/(b^2+j)$ for $j=1,2$, with both remainders in $(0,1)$. This supplies the missing general attainment proof.
* **R157–177.** The last legal start in residue $r$ gives $m_r=\lfloor(k-r)/L\rfloor\in[1,k/L]$. The total mean deficit is exactly $(L-1)b^{-L}\le\varepsilon k/2$. A bad word forces an **absolute count** deviation above $\Delta=\varepsilon k/(2L)$ in some progression. The disjoint windows there are independent. The centered log moment generating function has second derivative at most $1/4$. Markov at $\pm4\Delta/m_r$ gives exponent $-2\Delta^2/m_r\le-\varepsilon^2 k/(2L)$. Smaller classes help. The union over $Lb^L$ choices and both tails gives exactly R162, also for $L=1$ and $k=2L-1$.
* **R179–254.** Each prior block loses at most $\min(k_j,L-1)$ starts even across multiple boundaries. Charge the last slice in full, including $N=S_J$. The orbit and prefix-interior counts differ by at most $L-1$ even if $N<L$. Subexponential multiplicity absorbs half the exponential saving. Under the weaker aggregate hypothesis the entire bad digit mass through $K$ is $\sum_{k\le K}o(b^k)=o(b^K)$ by a geometric tail after a fixed cutoff. The preceding class alone gives $(K-1)\#\mathcal P_{K-1}\sim (b-1)b^K/(b^2\log b)$. Thus even a one-digit entry into the next class works. Splitting at $K/2$ gives $J/N=O_b(1/K)$ and $K/N=o(1)$. All word frequencies follow and infinitely many zeros settle canonicity before identifying orbit discrepancy. R218's weighted condition is actually equivalent to the aggregate one here by taking the first block of the next class and using $S_J=O_b(b^K)$.

### Sources and comparison · D-2, D-5

Checked the following primary texts on 20 December 2026. No project cache hits or retained copies. This was a bounded applicability check, with no novelty search.

* [Copeland–Erdős, 1946, pp. 857–859](https://users.renyi.hu/~p_erdos/1946-01.pdf) gives the increasing-sequence theorem under eventual counts above every power with exponent below one, and an exceptional-count lemma for large cutoffs with the longer-word argument outlined. **R262 · inapplicable directly, correct conclusion, minor wording (confidence 1).** Replace “decreasing within each length class” by nonincreasing on the interior. At the prime-base boundary $B_3(3)=0<B_3(5)=5$. Decimal 11 then 13 gives a descent, and 8231, 8233, 8237 collide at 1214. In every base, sufficiently large classes contain more than $b$ primes, so a descent is unavoidable.
* [Pollack–Vandehey v1, 27 September 2013](https://arxiv.org/pdf/1309.7386v1), Theorem 1 and Proposition 3, are [2015 journal Theorem 1.1 and Proposition 2.1](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/B00754EDC1AAE29F3FC186CED23BA381/S0008439500013369a.pdf/some-normal-numbers-generated-by-arithmetic-functions.pdf). The source uses $\max(1,\ln x)$ for log, including at 1. Positive outputs, lower summed log growth of order $x\log x$, pointwise upper log growth and zero-density inverse images of every eventually power-sparse set suffice. The proposition concerns atypical unpadded integers. R263's patch $0\mapsto b$ at $p=b$ works. The output is comparable to $p_j\sim j\log j$, each positive integer has at most $b+1$ preimages and $(b+1)(bp_m)^\delta=o(m)$ for $0<\delta<1$. Undoing `10` to `00` changes **one digit in a two-digit block**.
* **R266 · moderate scope overstatement (confidence 1).** “invariance under arbitrary intra-class permutations” already follows by the same comparison since $q_j\asymp_b p_j$. Even for arbitrary padded maps with $M(k)=e^{o(k)}$, prepend a digit 1, encoding by $b^k+\mathrm{val}_b(u)$. The length is recoverable and the largest multiplicity through $m$ is $m^{o(1)}$, so the meager preimage count is $m^{\delta+o(1)}$. Deleting the markers affects at most $O_L(J)$ starts and $J=o(N)$ digits. Credit the direct padded proof, explicit constants, aggregate criterion and converse. Avoid claiming these permutations require a new theorem.
* [Hoeffding 1963, §4, pp. 21–23](https://userpages.cs.umbc.edu/lomonaco/f08/643/hwk643/Hoeffding.pdf) gives the convex endpoint comparison in Lemma 1 (4.2). **R173 · minor citation precision.** Cite the proof of Theorem 2 following (4.12) for the quadratic estimate, which R173 also proves directly.
* [Montgomery–Vaughan, Theorem 6.9, p. 179](https://ndl.ethernet.edu.et/bitstream/123456789/23715/1/Hugh%20L.%20Montgomery.pdf#page=198), (6.13)–(6.14), supplies the stated theta error and prime count for $x\ge2$. **R245 · minor rounding (confidence 1).** The [Chebyshev constants](https://homepage.univie.ac.at/Dietrich.Burde/papers/burde_23_cheby_error.pdf) are approximately 0.921292022934 and 1.10555042752. Round the upper constant outward to 1.10556 throughout. Even $0.92-1.11/2>0$ suffices.
* [Design](../../docs/prime-representations.md#one-block-two-placements), [Phase 76 §5, lines 161–195](../../notes/phase76/Results.md#5-the-prime-decimal-first-order-profile) and [BC-48](../../docs/constants/bc-48.md) agree with R18–21, 37 and 264. Theorems 4–5 concern the ordinary consecutive prime decimal at every digit cutoff, with the signed zero deficit scaled by $\log_{10}N$ and endpoints exactly as quoted. The profile uses classical external inputs and finite optimization. No transfer of this rate or of transcendence to the new constructions follows.

### D-3 · R287–320

The adjacent binomial ratio crosses 1 strictly at $r$, so the modal mass is at least $1/(m+1)$. Multiplying it by $b^m e^{-mD(q\Vert p)}$ gives exactly the left side of (2.1). Applying $\log x\le x-1$ to both ratios gives

$$
D(q\Vert p)\le q(q-p)/p+(1-q)(p-q)/(1-p)=(q-p)^2/[p(1-p)].
$$

This works throughout $(0,1)$, including **binary** with constant 4. The increasing curvature to the right of $1/2$ would defeat a naive curvature bound but is unused. R303 rounds $p+2\eta$ upward by at most $1/m\le\eta$, keeping $q\le(b+1)/(2b)<1$. Hence the exponent cost is at most $9c/16$ per middle digit. The remaining $7c/16$ absorbs $b^2(k-1)$, so the last zero-based group index is below the pool size. Decreasing lexicographic order gives nonincrease. Small classes fit by excluding the composite upper endpoint for $b\ge3$ or counting even composites for binary $k\ge3$. Binary $k=2$ requires exactly two copies of `10`, allowed for every $c>0$. Length 1 allows an injection, vacuous for 2.

The surplus in R315 is exact and positive. The last incomplete block costs $o(N)$ and terminal zeros exclude an all-maximal tail. **R28, 318–320 · minor scope.** R318 actually invokes R243. List the prime-count input or cite a weaker sufficient bound. Qualify $\eta\asymp\sqrt c$ by fixed $b$ and $c\downarrow0$ since the minimum saturates. The result concerns a cap, not equality with the cap or failure for every individual map.

### D-4 · R328–382

The normalized summand is $(B_j/b^{k_j})b^{1-a_j}$. Its geometric majorant sums to at most $1/(b-1)$, strictly improved at the first start if nonempty. After scaling by $b^{i-1}$, prior ends contribute a finite integer. Remaining starts are at least $i+2$ and contribute strictly less than $\sum_{h\ge2} b^{-h}=1/[b(b-1)]$ by saving $b^{i-a_1-k_{j_1}}$ at the first remaining start, or zero for an empty tail. Allowing binary coefficients $2^{k_j}$ everywhere attains $1/2$.

In binary the only adjacent starts 4 and 5 cause no problem as the former has zero coefficient. For $i=1,2,3$ the majorants are respectively $1/12,1/6,1/3$, all strict, by starting at 5 and stepping by two. Later uncovered positions have the same strict $1/3$ bound. Independent pair contributions after scaling are as follows.

| Base and site | Pair and coefficients | Scaled sum | Upper bound on remaining contribution |
| --- | --- | --- | --- |
| 2, 21 | 17, 19 give 30, 26 | $73/128$ | $2^{-6}$ from start 28 |
| 3, 32 | 29, 31 give 75, 70 | $745/2187$ | $3^{-8}/2$ from start 41 |
| 10, 10011 | 10007, 10009 give 99930, 99910 | $1009291/10^7$ | $10^{-30}/9$ from start 10042 |

Previous ends are 20, 28 and 9980. In each row the site precedes the next raw start by one and the full fractional part lies in $[1/b,2/b)$, proving the three digits.

### D-5 · R386–524

The union counts distinct occupied sites, bounded above by clipped multiplicity, then by total mass. No extended start precedes its prime. Clipping can only affect $N-2k_b(N)+2\le p\le N$, giving both R412 bounds even for a partial final block. **R403, 416, 425 and 503 · moderate, false strict inequality at $N=1$ (confidence 1).** An empty prime sum gives $0<0$. Use a weak lower inequality or require $N\ge2$ for strictness. At all $N$ the extended upper bound $\vartheta(N)/\log b+2\pi(N)$ holds. Thus full extended mass is $N/\log b+o(N)$ and R437–439 follow with the stated one-sided rate.

The digit-zero test beats $1/b$ exactly from 4 upward by monotonicity and $\log4>4/3$. The rational brackets in R458–469 agree with Check 5. **R458 · minor arithmetic (confidence 1).** The factorial upper sum equals $1631/600<2719/1000$, so replace the equality before $2719/1000$ by $<$. Binary gives the trivial lower bound, ternary a positive one below $1/3$, and decimal exceeds 0.565705518. For R488–503 omit empty blocks as in R490, including 2 at $\alpha=\log b$. Flooring costs at most $\pi(N)$, so nominal mass tends after division by $N$ to $\alpha/\log b$. The extension costs at most another $\pi(N)$ and the threshold in R501 follows.

**R513–520 · applicable citation, moderate missing last step (confidence 1).** [Goldston–Pintz–Yıldırım v1](https://arxiv.org/pdf/1103.3986v1) and [published 2011, pp. 433–434](https://publi.math.unideb.hu/load_doc.php?p=1612&t=pap) Theorem 1 use left endpoint $p_n\le x$, gap at most $\eta\log p_n$, denominator $\pi(x)$, and every **fixed** $\eta>0$. Thus $\eta=1/2$ gives an absolute positive $c_1$ for all sufficiently large cutoffs. No explicit numerical proportion is needed. Removing the low segment costs $(c_1/4+o(1))\pi(N)$. Write $O(\log N)$ for the other exclusions, or justify $3\log N$ by odd spacing in the last window plus at most $\log N/\log2+1$ transitions. Both intervals fit since $1/2+1/\log2+1<3$. Adjacent intersections can be subtracted even in triples since a site covered $s$ times is charged at most $s-1$ times. The saving is at least $(c_1/6+o(1))N$, so $c_*=c_1/7$ works. For the unproved parenthesis in R518 add that increasing $\alpha$ enlarges the union by at most the sum of length differences plus $\pi(N)$ for newly active guards, namely $(\alpha/\log b-1)N+o(N)$. This leaves at least $c_*/2$ lower uncovered density in the claimed range.

### D-6 · R35, 528–556

Termwise division gives $b^{-e(p)}$ times the fractional remainder for $p\ne b$, zero for proper prime divisors and strictly positive for nondivisors. At $p=b$ the reduced block is zero and the missing term is exactly $b^{-(b+1)}$. Absolute convergence follows by comparison with $\sum b^{-p}$. For $i\ge b+2$ the exception scales to an integer. The difference of the two scaled orbits modulo integers is the later-block sum, strictly below $\sum_{h\ge m+1}b^{-h}=b^{-m}/(b-1)$. This is circular proximity only. A digit test still needs control near cylinder endpoints.

**R35, 548 · minor wording (confidence 1).** At a fixed gap only finitely many earlier primes have infinite tails. Place $e(p)+1$ is the first possible tail digit, which may be zero. For $b=10,p=37$ the remainder fraction is $1/37<1/10$. Say “supported strictly after $e(p)$” and “sum of the infinite tails of earlier primes”.

## D-7 · R6–7, 32, 187, 273, 401, 473–482, 643–658 · finite certificate

**Hail replay passed.** Linux x86_64, Python 3.14.4. To honor the one-file instruction I streamed the clean commit's LF blobs from `git show HEAD:notes/phase78/Primes/<file>` over SSH in memory, using the script as stdin to `python3 -I -B -S -` and `python3 -I -B -S -O -`. No path-dependent reads. Compared raw stdout directly with the committed expected bytes, avoiding Windows CRLF conversion. Both exited 0 with empty stderr, 4,699 bytes each, about 0.12 and 0.17 seconds. SHA-256 values follow.

| Input or output | SHA-256 |
| --- | --- |
| Checker | `d276683f4c8c7bcda027d1f692c4f6e5a8995b2f2e5e4887f3640078b5261fce` |
| Expected and each actual stdout | `e2ac1efcb993095dd0cda306ba8345e28fc2cd3c8b1d589b6a6ad0f06eac3d6b` |

Line-by-line audit and limits of the finite assertions follow. The coverage corrections are high confidence (1).

* **C1–172, 198–277.** Explicit exceptions survive optimization. Trial division covers both residues modulo 6 after 2 and 3, and the sieve starts at squares. Length uses integer powers. Reduction, rational fractional part and long division agree in 3,500 cases. Decimal placements and terminating controls agree. Prefix calls use complete sorted prime lists. In units $b^{-E}$ the tail is strictly below $b^{E-a_{next}+2}/(b-1)$. The ceiling and common-floor test are conservative.
* **C279–365, O12–15, R655 · minor wrong label, moderate overstatement.** The sieve covers all tested classes through lengths 14, 8 and 4 in bases 2, 3 and 10. The integer maxima are sharp. The prime maxima 1, 2, 3 are observed, with no proof that 3 is optimal for decimal. C303 checks the coarse cap, C305 binary injectivity. Replace “Lemma 2.2” in C315, 356, 363 and O15 by “Lemma 2.3”. Only one selected word per base and length is tested at every cutoff 1–180, on three fixed streams (1,620 tests). The tests cover the coarse crossing bound and the prefix-interior difference. They do not check the sharper sum of minima or the atypical count.
* **C368–400.** Exact partial sums through 80 in six bases include every prime-base exception. Omitting it leaves exactly $1/8,1/81,1/15625$ in the three prime bases.
* **C402–501.** The scaled tail certificates and the local decimal prime-gap check support the three witnesses. The skipped intermediate integer 10008 is even. The printed ternary blocks and decimal overlap sums agree by direct addition. Both toy sums and the hypothetical binary limit are correct. Minor comment fix at C492, the loop uses starts 3 through 14.
* **C503–551, R273, 657, O30 · moderate scope.** The 84 rational tests compare the stronger exact KL expression, which implies (2.1) with the paper's log inequality. The demonstration is a different finite map. C526–528 sends 3 to `11`, forbidden by R276, and C533–539 uses ascending order and a minimum zero count. No specified exponential cap is tested. Label $2239/3004$ an illustration only, or implement the stated decreasing construction and check its range and cap.
* **C173–195, 554–644, R401 · moderate coverage.** The telescoping log series uses 40 terms per ratio and bounds the positive remainder by a geometric series starting with $2u^{81}/81$. The transform $1-1/x$ increases for positive $x$. All four brackets check. Check 5 verifies raw clipping, raw union inequalities and guaranteed zeros. It computes but never tests extended clipped mass and does not test the theta comparison. Narrow R401 or add tests. At R475 escape the vertical bars in table cells or use cardinality notation.

Independent Hail arithmetic used trial division through 10044, coefficients $\lfloor b^k(b^{k-1}\bmod p)/p\rfloor$, and integer scaling through end $N+22$ for $N=\max(1000,i)$ at each witness (1000 for base 4). For the first omitted prime of length $k$, its end exceeds $N+22$, so bounding all subsequent distinct starts costs at most $b^{k+1}/(b-1)$ scaled units. The endpoint floors agreed. In base order 2, 3, 4, 10 the first 1,000 zero counts were 534, 473, 498, 585, raw unions 906, 758, 652, 446, extended unions 937, 825, 749, 580 and extended clipped masses 1602, 1114, 922, 641. These also meet the extended clipping inequalities with $\pi(1000)=168$. These finite results decide no asymptotic claim.

## §6.1 · R562–639 · elaboration and scope

On Hail I sent the unmodified Lean fence including `import Mathlib` to `lean --stdin` with the installed package library paths, Lean 4.36.0 (611c117bfaf7b7ae1cfcf246ce6fba31e8f509e9) and Mathlib `fc4f59e577feb1a4956671bc04ac18aaaf8cd842`. Exit 0, six warnings for `sorry`. This checks elaboration only. No kernel-verified result is claimed.

| Lines | Signature audit |
| --- | --- |
| 571–585 | 1. The interval implies positive input and pins `Nat.log` to $k-1$. The disjunction captures both directions. |
| 587–591 | 2. The lower bounds prevent natural subtraction from truncating the upper margin. |
| 593–596 | 3. Half-open interval and arbitrary natural target are correct. Only the upper cap is stated, with no attainment or prime refinement. |
| 598–612 | 4. Zero-based $J$ counts completed blocks. The internal start range truncates correctly for short lists and the coarse inequality holds. |
| 614–625 | 5. Injectivity on the finset, positive starts and lengths, and the gap disjunction suffice for a natural integer part and a rational remainder below $1/b$. This omits the stronger margin and infinite series. |
| 627–636 | 6. The guard includes membership of the exceptional prime even for arbitrary subsets, the residual filter excludes all divisors, and the casts and exponents match. |

**R564, 605–611 · minor scope (confidence 1).** The fourth theorem counts finite slices. With `blocks = [[0]]`, word `[0,0]`, $N=1,J=0$, it counts zero hits while an all-zero continuation counts one. For literal orbit counts require at least $N+L-1$ available digits or extend the list before application. The six targets include a generic alphabet and no direct D-5 clipping or union lemma. Revise the introductory coverage sentence. Replace every placeholder before claiming formal verification.

## Integration recommendation

Keep the two original placement laws. Prioritize R36, the computability clause and R522–524 for revision and fresh review. Propagate checker label changes to the reference output and refresh the byte count. The discarded-tail bound supplies no unconditional frequency transfer to the complete prime subseries or the logarithm. No benchmark change follows.
