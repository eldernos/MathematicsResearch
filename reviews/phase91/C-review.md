# Phase 91 Package C review

**REVISE** · **0 Blocker, 2 Major, 7 Minor**

For pairs in the LS-82 field, the rigidity theorem, rational pair laws and sharp minimum for irrational differences survive the audit. The equality list is complete with the rational-intercept convention of Case 4. The simultaneous almost-everywhere theorem and the ternary strong-dimension example also survive. Two steps in the Collatz application need revision before acceptance. One confuses stream distance with canonical distance. The other omits ordinary block boundaries.

I reviewed all four files in [Distance](../../notes/phase91/Distance/) at commit `46d6b47291769a2dbadbe85839c84c62429f7cb6`, tree `b308a2527df99f4e6a5b9a30f87653d65808f48d`, from a clean checkout. Line references below are to the [package note](../../notes/phase91/Distance/README.md) at that revision unless stated otherwise. This is an independent mathematical and code review by an agent. Cross-model review is not independent human peer review.

| Sub-claim | Verdict | Decisive check |
|---|---|---|
| C1.1 Rigidity and elementary bounds | Accept with minor notes | The liminf argument works. One rational sharpness example terminates. |
| C1.2 Symbolic classification | Accept | All four cases, progression laws and exact rank tests pass. |
| C1.3 Formula, sharp minimum $(b-1)/(b+1)$ and equality classification | Accept with minor notes | Signed Fourier calculation and equality cases pass with rational intercepts. |
| C1.4 Finite tuples | Accept with minor notes | Volumes and entropy rate pass. The stated reason about rates overreaches. |
| C2 Collatz intersection | Revise | Exclusion passes. Propositions 6.2–6.3 need the two major corrections below. |
| C2 Converse geometry, Rauzy and Borel–Cantelli | Accept with minor notes | Both quantifiers survive. Correct two finite end effects and specify the entropy convention. |
| Reconciliation with the post-Phase-90 self-review note | Accept | The shared deductions agree within their stated scope. |
| Code and replay | Accept | Both modes match exactly. The tests cover finite instances only. |

## Findings

**Major 1 — Proposition 6.2 uses an invalid canonical-distance inference (lines 297–300).** Take $A=1^\infty$ and force infinitely many sparse zeros in $B$, as in Proposition 6.3. Then $x_A=1$ has canonical fractional tail all zeros, while $B$ is canonical with ones of density one. Thus $H_N(x_A,x_B;2)\to1$ even though the raw disagreement fraction tends to zero. Also the displayed equality at line 299 initially counts raw stream digits. Apply the product law to raw $A,Y$ and $B,Y$ separately. For either source row ending in ones, replacing its eventual ones by canonical zeros still gives limiting mismatch $1/2$ because $Y$ is balanced. Normality of $Y$ ensures canonicality. This recovers both limits. State the product-law hypothesis explicitly since an arbitrary sparse pair in the opening notation need not satisfy it (take both streams zero and $(c,m)=(0,1)$).

**Major 2 — Proposition 6.3 undercounts seams and overstates the available input (lines 305–317).** With square flips the claimed total is $O(\sqrt N\log N)$, yet the uncut ordinary blocks alone have order $N/\log N$ boundaries. Write $R(N)=|S\cap[0,N)|$. The forced sites, neighboring fragments and unfinished block cost $O((R(N)+1)\log(N+2))$. Separately charge $O(\ell N/\log N)$ for ordinary seams at fixed width $\ell$ (bound starts before $\sqrt N$ trivially, then use the minimum full length). Both costs are $o(N)$. For any fixed test level, all sufficiently late full blocks pass by state-uniform feasibility. Sum their errors and edit budgets, then let the level grow. The update for $C,M$ is correct and keeps $M$ odd.

At this pin [Package B](../../notes/phase91/Collatz/Edits/README.md) states the B1 input it needs. The B1 proof is absent from the tree. Mark the product-law transfer **Conditional** on that input pending integration. Qualitative uniform feasibility suffices, and the deterministic editor does not need an exponential tail. The forced mismatches themselves need no probability lemma. Squares work for the ordinary editor but coincide with B's square recovery schedule. For that variant use disjoint sites such as $P+k^2+1$. No preservation of the adaptive header codec or its decoding overhead has been shown here.

**Minor 1 — Proposition 2.3(2), lines 95 and 103.** Exclude $(b,L)=(2,1)$. Then $1/(b^L-1)=1$, $q=1$, the ceiling is zero and $H(0,1;2)=0$. The proposed repeating ones are noncanonical. The verifier starts at $L=2$.

**Minor 2 — Closure and scope (lines 17–22, 96, 290, 297, 373–374).** The irrational-pair shift examples inside $E$ need an irrational member and the indicated translations available. For example $\mathbb Q W_0$ contains no nonzero rational. Retain the dyadic-inclusion hypothesis for finite edits in Proposition 6.2(1). Use “infinitely many zeros” in line 290 since a zero in a preperiod alone need not have positive density. In §7.1 the shift asymptotic assumes normal $x$ (for $x=0$ it is $1/L$), and exclusion from $E$ requires **infinitely many** edits. Read the scope sentence on $\mathbb Q(\ln 2)\setminus\mathbb Q$ as absence of a conclusion.

**Minor 3 — Extremizer conventions (lines 206–209, 242).** Specify $c\in\mathbb Q$ in the odd family, or explicitly require eventual periodicity. Otherwise the test on every periodic phase can be vacuous. In base three, $x=W_0,y=W_1,c=W_1+2W_0$ would then pass with no periodic phases but has $H=2/3$. Also, negation attains the even-base maximum by part (3). It is an instance of the reduced family in part (4) only for $b=2$, since $q=b/2$ otherwise fails coprimality.

**Minor 4 — Corollary 5.2(4), line 269.** Keep the statement that this calculation gives no rate. [LS-82 §§2, 4–6](../../notes/phase90/Field/README.md) separate the Fourier estimates from the rational-approximation guard. The former apply even to histories without successful offers. Guard index 5 already certifies at slot 3. The large-label output-size example does not prove the claimed general dependence of discrepancy bounds on first guard certification.

**Minor 5 — Carry indexing (lines 336–338).** The forced run starts at $j+1$, so add $1/N$ to the displayed bound or count runs starting at $1,\ldots,N$. For $L=N=1$, take a normal $x$ beginning $.011$ in binary and add $2^{-3}$. The first digit changes while both printed terms vanish. The carry recurrence follows by flooring the sum of the two fractional tails, including equality at one. Borrow uses a strict negative tail difference. After the correction the two limsups are bounded by $2^{-L}$, and the intermediate sum is normal by word continuity.

**Minor 6 — Prefix transfer (lines 342–348).** Start at $M\ge L$. Equality of the first $M$ digits controls $M-L+1$ complete starts. Under line 14, the last $L-1$ starts may differ. Use tolerance $\eta/2$ throughout the mask estimate with a correspondingly smaller $\epsilon$, then absorb $(L-1)/M$, or use complete starts throughout.

**Minor 7 — Evidence labels and entropy references (lines 332, 358, 370–375).** [GF-412](../../docs/registry/GF.toml#L7526) is a Paper proof. Credit the [Lean continuity theorem](../../NormalityChecker/DigitRecurrenceConsolidation.lean#L680) specifically. Attribute the translation characterization to Rauzy and distinguish the selection literature. Cite the sliding-block bridge or give the short progression argument below. The [Bourke–Hitchcock–Vinodchandran paper, §5](https://www.cs.uwyo.edu/~jhitchco/papers/erfsd.pdf) uses binary blocks. [Doty–Lutz–Nandakumar, §2](https://arxiv.org/pdf/cs/0602032v1#page=4) gives the general alphabet convention with disjoint blocks.

## Mathematical checks and reconciliation

The [dispatch, §C](../../docs/phase91-dispatch.md#c--digit-geometry-of-a-computable-field) and LS-82 were unchanged between the claimed derivation base `9ef42be62143a77929881658b37caf911b374bc2` (an ancestor) and this review base. The post-Phase-90 self-review note was read separately, read-only. Its SHA-256 matches the dispatch pin `257f85b309f3a1329d9c880bf6ed2f99facf5b52f4ebe4f62c9093a1186e9ea7`. Its §2 gives the same rigidity, lower bound, four distance cases, symbolic test and canonical infinite-edit exclusion. It is outside the earlier verification receipt. The signed overlap, sharp classification, tuple entropy and converse arguments go beyond it. Ancestry verifies the snapshot but cannot establish what the author saw.

### C1.1 and C1.2

Canonical tails are in $[0,1)$, so agreement implies $\|b^m(x-y)\|<b^{-k}$ strictly. With $M_N$ mismatches, at least $N-(k-1)-kM_N$ complete starts agree. On a liminf subsequence the normal difference gives $1-k\liminf H_N\le2b^{-k}$, hence $1/4$ in binary at $k=2,3$. Stripping all base primes leaves late orbit distance at least $1/q$ when $q>1$, giving one mismatch per $\lceil\log_b q\rceil$ sites. An integral shifted difference gives identical canonical tails and conversely. Allowing a maximal-digit tail would break that equivalence.

For the shift $1/(b^L-1)$ with $L\ge2$, the first $L-1$ mismatch contributions sum to $(b^L-b)/((b-1)(b^L-1))$. The last is $(2^L-2)/(2^L-1)$ in binary and one otherwise. Division by $L$ confirms both printed formulas, including $127/510$.

Two rationals use the common eventual cycle. A mixed pair uses the irrational orbit on each residue class. Independence with 1 gives the product law by applying Weyl to every nonzero integer combination. In the remaining case $w=x/q$ and $b^{r+j}w$ belong to the same space. Base-$b^P$ normality gives the progression law directly on LS-82. For base-$b$ normality alone, any simultaneous subsequential limits on the $P$ residues are invariant under multiplication by $b^P$ and average to Lebesgue measure. Its ergodicity for that map forces each limit to be Lebesgue. Negative slopes reverse endpoints, but all cuts are rational and the orbit avoids them. The preperiod costs $O(r/N)$.

The [symbolic procedure](../../notes/phase85/Field/README.md#3-the-decision-procedure) checks divisions before simplification, identifies repeated labels and tests proportionality. Clearing denominators makes rank three versus two decisive, with the relation unique up to scale. This uses LS-82 algebraic independence and normality on $E=\mathbb Q(W_0,W_1,\ldots)$ alone. Neither the exponent guard nor any identification with LS-44 or LS-83 enters. No normality conclusion for the full sum or cross-selector subtraction follows. [GF-218](../../docs/registry/GF.toml#L4029) measures dimension of a difference, a distinct distance that vanishes for every rational shift.

### C1.3

Independently, the surviving Fourier pairs are $(-kp,kq)$. Summing the translated cell indicators forces $b\mid k(p-q)$, including for $p<0$ where $|p-q|=|p|+q$. The two denominators multiply to $4\pi^2k^2pq$ with its sign. Substitution $k=(b/g)h$ leaves $g^2/(bpq)$ times the nonconstant Fourier series of the autocorrelation of an interval of length $\delta=\|q/g\|$. At displacement $t=\|(b/g)q\alpha\|$ this is $(\delta-t)_+-\delta^2$. The same two branches follow from the stated second difference of periodic $B_2$, including $t=\delta$ and $t+\delta=1$. For instance $S(1,-2,0;3)=0$, while using $|p+q|$ gives $1/3$.

Mixed and independent pairs have overlap $1/b$, as does $g=1$. After swapping coordinates if needed, compare $bS-1$ to $(b-1)/(b+1)$.

- For $p>q$, put $a=q\bmod g$. The excess is at most $a(g-a)/(pq)\le(g-a)/(g+a)$. Equality at the target forces $g=b,a=q=1,p=b+1$ and all phases zero. In the swapped orientation the intercept becomes $-qc/p$. Taking $c=0$ proves attainment in every space in Theorem 4.3.
- For $p=-s$, $s\ge q$, put $r=g\delta$. If $s+q\ge2g$, then $sq\ge r(2g-r)$ by the two opposite residues and ordering. Thus the excess is at most $1/3$. The sole possible tie, binary $(q,s)=(1,3)$, has average overlap at most $5/9$. If $s+q=g\ge3$, the excess is at most $q/(g-q)$. Coprimality makes even $g$ strict. Odd $g$ forces $g=b=2m+1,q=m,s=m+1$ and $t\ge m/b$ at every cycle phase. The fixed shift $1/(b-1)$ works.
- For $s=q=1$ and even $b$, put $u=\|\beta\|$. Since $b/2$ is integral, $\|b\beta\|\le b/2-bu$. Cyclic equality forces $u_{j+1}=b/2-bu_j$. This expanding affine recurrence has only the constant periodic solution $b/(2(b+1))$. The two possible phases alternate. Multiplication by $b/2$ is invertible on periodic rational points with denominator prime to $b$, giving exactly the two claimed intercept classes modulo $\mathbb Z[1/b]$.

### C1.4

A basis modulo constants gives an integer matrix of rank $r$ after rescaling. Evaluate zero rows directly, including endpoint atoms. The other rows give finitely many half-open slabs whose walls are null. Taking closures for volume and triangulating gives rational masses. The binary example has masses $1/3,1/3,1/6,1/6$, hence entropy $\log_2 3+1/3$, irrational by unique factorization. A length-$L$ input cube meets boundedly many output cells per phase, giving $H_L\le rL+O(1)$. Conversely any $r$ independent output rows give a uniform marginal by Weyl, so $H_L\ge rL$. Rank zero costs at most $\log_b P$. This checks the rate without assuming that the determinant is a unit.

### C2 and the two cross-base quantifiers

Theorem 6.1 is sound. Both canonical streams use rigidity. If just one ends in ones, the other has infinitely many zeros of density zero, excluding eventual periodicity and binary normality. If both end in ones there are only finitely many edits. A finite change always gives a dyadic difference. For a normal source every flipped site costs at most $L$ starts of width $L$, preserving binary normality and canonicality. Squares have $R(N)=O(\sqrt N)$ and force actual edits regardless of the other block choices.

**Simultaneous preservation passes.** For each fixed test, the prefix masks number at most $\exp(Nh_2(\epsilon)\ln2)$. Each permutes dyadic cells and the five translates cover every possible continuation, including a wrap. Disjoint windows in each residue class give exponential concentration with rate exceeding the mask exponent. Independence between masks is unnecessary. Borel–Cantelli therefore excludes all bad masks eventually on one Borel set. Every zero-density edit, even one chosen from $x$, eventually fits the budget. The scale map hits every sufficiently large integer. Only the tests require a countable intersection.

**Strong dimension one passes.** Each odd numerator permutes the two residue classes of the order-$2^{n_k-2}$ subgroup into two distinct classes modulo eight. Each class costs at most one count of interval error. For fixed $L$ the total frequency error is
$O(3^{-k}+3^L/P_k+P_k/N_k)$, including the wrap strip at one. All terms vanish with the stated growth. Replacing $N_k$ by $\lfloor n_{k+1}\log_3 2\rfloor-k$ costs $O(L)$ starts, so a single subsequence generates the uniform ternary Bernoulli law. Splitting that subsequence modulo $L$ as in the progression argument gives uniform disjoint blocks too. Every fixed normalized upper entropy is one, hence their infimum is one. Binary sparse ones give zero upper entropy and concentration at zero in every fixed initial cylinder, hence membership in $\mathcal K_2$.

I checked the [Rauzy publication record](https://doi.org/10.4064/aa-29-3-211-225) and the actual implication in [Bergelson–Downarowicz v1, Theorems 3.12 and 4.29](https://arxiv.org/pdf/2506.12929v1#page=24) on 2026-12-26. The publisher's original PDF was inaccessible. The later proof for every integer base forces every empirical limit of a universal preserving translation to have entropy zero. The uniform ternary limit contradicts this, so some ternary-normal source fails. This existential source may lie in the exceptional null set and need not be binary normal. Neither argument decides the two questions for a prescribed LS-82 irrational.

## Finite certificate and independent checks

From the package directory on Windows AMD64 with Python 3.13.13, I captured raw subprocess bytes for `python -I -B verify.py` and `python -I -B -O verify.py`. Both exited 0 in about 8.6 seconds with empty stderr and matched [expected.txt](../../notes/phase91/Distance/expected.txt) byte for byte, 541 bytes with LF and no CR. SHA-256 before and after agreed.

- [Verifier](../../notes/phase91/Distance/verify.py) `cb9b73fa27379a2e192343117cb6e918c8541a278506e41831189f8362be25a5`
- Expected and both outputs `51fcceef14e8102b645c0a3645df3ea5eb08336d4c3f91b33ebd8339179681be`

AST inspection found zero assertions, float literals or float references. Division on the tested paths uses rational operands or integer floor division. I checked RREF, preperiod stripping, midpoint partitions, polygon clipping, affine inversion and the count loops. The printed 14 is hard-coded but agrees with $1+5+2+4+2$ fixtures. Counts 5,220, 11,640 and 2,460 include repeated fractions. The 585 ternary tests count $5\cdot3(3+9+27)$ cells. The three forced-flip sources include an all-ones row since $i(i+1)$ is even. These test prefix states and recovery of $B$, without running the asymptotic editor.

My in-memory Python Fraction oracle used no package imports. On each of the $bq$ first-coordinate cells with digit $a$, I differenced
$F_a(z)=\lfloor z\rfloor/b+\min(1/b,\max(0,\{z\}-a/b))$
at the two images $z=pu+\alpha$, dividing by signed $p$. The formula matched 4,000 random draws (seed 9103, bases 2–48, $q=1,\ldots,45$, $1\le |p|\le50$, phase numerators −300 to 300 and denominators 1–151) and 2,400 targeted calls in bases 2–31 covering sign, scaling, extrema and phase breakpoints. Of these 6,400 calls, 3,695 had negative slope.

I also integrated full eventual cycles for every base 2–12, coprime $1\le q\le13$, $1\le|p|\le13$, $p\ne q$, and every distinct rational shift in $[0,1)$ of denominator at most 18. Of 256,938 cases, none beat the bound and all 610 ties agreed in both directions with the three families after reorienting the intercept. This finite search checks the algebra. The inequalities above establish exhaustiveness.
