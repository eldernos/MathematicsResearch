# Phase 63 Wave II review of the coupled multi-base theorems

**Verdict — Revise.** The package claims a universal spacing transition, a precise description of changes along troughs and Diophantine lower bounds for the maximum normalized discrepancy gap. The unrestricted spacing assertion has counterexamples. The stated terminal construction misses one change, and the purported second Diophantine test branch has zero in-domain cases. The principal rate constants, the forced peaks and the stretched-exponential example survive independent derivation.

Cross-provider AI review is internal review, not independent human peer review.

- Review **R2-Ex-MultiBaseWildcard-FW-Astra**, OpenAI Codex, GPT-6.3 Astra (`gpt-6.3-astra`), xhigh, 2026-12-12.
- Submission **W2-Ex-MultiBaseWildcard-FW**, Neon xhigh (Antigravity / Gemini 4 Neon by project naming, provider route unverified).
- `eldernos/MathematicsResearch`, `research/phase-63-classical-digit-distribution`, checkout HEAD `03e83e6d96c58511c3ecadd76b2fac546b3adad3`. Both targets were untracked. The hashes below identify the actual revisions. Repository scope was limited to these two inputs. I reconstructed the needed arguments from the definitions, the note's quoted parameters and the published external theorem. Comparisons with Wave I use the baselines as quoted here. I did not establish historical equivalence or novelty by comparing other drafts.

| Input | Bytes | LF | CR | SHA-256 |
|---|---:|---:|---:|---|
| [Note](w2-ex-multibase-fw-neon.md) | 74,193 | 329 | 0 | `d70ddf9e285bb45556cd78a8fc599221a6adef0d9462b824beb34ff2af830ca1` |
| [Verifier](../../scripts/phase63_w2_ex_multibase_fw_neon.py) | 52,462 | 1,144 | 0 | `5bd529f782c5e2786fc4b05b0056dfd51019d09930ca1596424d80b40654230d` |

Both are UTF-8, BOM-free, with a final LF. The verifier agrees with the hash printed in the note. The assignment supplies no separate expected digest for the note. I compared independent byte reads before and after review.

## Findings by severity

### Critical

None found. I found no contradiction to the central two-base asymptotic lower bounds or to the existence of the two types of trough.

### Major

1. **FW-1(1–2) overstates the domain** (note 53–63, 82–87, 262–264). A single fixed-ratio window cannot support the claimed unbounded gain against the unrestricted maximum over all gap cutoffs. The spacing theorem omits both a growth condition on $J$ and a per-base occupancy condition. Its small-spacing upper bound and full-capacity assertion can both fail, even with one base. See the explicit families below.
2. **FW-2D(2) has a false exact count** (146, 198, verifier 895–918, 964–969). At $p=N-L$ the first base-12 spike contributes its incoming change at $p-1$. The stated construction gives $2R-1$ changes in $[p,N)$, whereas the verifier starts two digits later and doubles the number of spikes in its toy block. The order of growth and the common trough survive. Shift the paper block to $p+2+2t$ and test precisely $R$ spikes.
3. **The claimed FW-3C two-branch replay is inaccurate** (note 250–252, 280, verifier 1074–1111). Every trial called Subcase 2 has already crossed to the next truncation index and is in Subcase 1 there. The proof works independently. Correct the fixture and the receipt together.
4. **FW-2C(5) is false as quantified** (136, 182, 269). An arbitrary divergent function need not have an inverse. Even for $F(t)=4^t+1/2$, choosing $h_{j+1}=8\cdot4^{h_j}+4$ meets both hypotheses but gives $N_j=4^{h_j}<F(h_j)$. Hence $F^{-1}(N_j)<h_j$. The intended absence of a universal divergent lower bound is valid by the direct choice given below.

### Minor

1. **Strictness, indexing and rounding** (114–115, 128, 153, 167, 176–180). The displayed inequality only yields a closed alternative. A zero-index exclusion beginning at $L$ yields $k<L+1$, potentially $k=\lceil L\rceil$. Also $H=\lfloor tS\rfloor$ need not satisfy $H+1\le\sigma n$ at $S=\sigma n/t$. Leave slack in $C_3$ and truncate the ladder one index earlier. The empty interval following FW-2B starts strictly after $G_d$ in one-based coordinates.
2. **Sharpness and scope** (68–70, 139–146, 153–155, 262–267, 327). Distinguish the black-box counting obstruction from an impossibility theorem for all geometric methods. FW-2A gives a smaller guaranteed empty interval than the two positions hit by the deep example. The example supplies obstructions to extending a desert, without proving a matching universal endpoint or a sharp transition constant. The unbuffered cutoff $G_d<\log_d N$ is stronger than FW-2B.
3. **Dependencies** (73–78, 101, 134, 143, 215, 224, 243–246, 320–325). Specify the admissible reverse $D$ and the role of $A$ for general bases. The EF peak attached to the deep example uses external input. Applying the conditional result to named transcendental constants invokes separate irrationality-measure results. Neither follows from the elementary part alone.
4. **Finite coverage** (note 267, 277–280). The negative displacement $1.99\varepsilon_5$ is outside the challenged open interval. The finite experiments use surrogate horizons, spacings and digit placements. Their individual checks do not certify the full analytic statements.

### Nit

- At 55 and 82 an already 2-separated set can be **left unchanged**. Applying the specified alternating map to $k=K,2K$ for $K\ge2$ halves its volume at $K$. Require $K\ge2$ for the $K-1$ spacing example too.
- At 192 the component gap is $(1-\varepsilon_5)/5-\varepsilon_5=1554\varepsilon_5$. The smaller expression printed there is a valid lower bound. At 139–146 define the empty previous stage or start statements involving $j-1$ at $j=2$. Use $\lfloor(\log N)^{3/2}\rfloor$ consistently for the proved block count.
- At 239 and 249 the winning depth has a **lower** bound. Use “at least” for the number of hits, or explicitly stop the ladder at the guaranteed lower scale. “Matching” at 229 overstates agreement between different logarithmic orders.

## Obligation matrix and dependencies

Write $\ell=\log N$, $G_d=N(1-D_N)$ for the extreme interval discrepancy gap and $M=\max_d G_d/\ell^2$. The unconditioned pair statements concern multiplicatively independent integers $2\le b<c$ and irrational $x$, except FW-2A and FW-2B which allow real $x$. The capacity comparison is combinatorial. The EF branches additionally need the external interval theorem. Neither the Python output nor the countermodels serve as premises for a universal lower bound.

| Obligation | Result | Dependency |
|---|---|---|
| FW-1 bridge, clipping, packing | Passed with stated qualifications | Greedy digits and circular arcs |
| FW-1 unrestricted spacing and harmonic localization | Failed | Counterexamples below |
| FW-1 ceiling | Passed for the specified counting budget | $E(J)<L$ and at most $J$ credited marks per good window |
| FW-1 numerical and effective rates | Passed for the stated pairs | EF, admissible systems, arithmetic below |
| FW-2A, 2B | Passed with endpoint qualifications | Rounding, rational separation, valuation and clipping |
| FW-2C | Peaks passed, part 5 failed as written | Equal cuts, reverse ladder, EF for part 4 only |
| FW-2D | Deep model and simultaneous orders passed, exact base-12 count failed | Digit locations, circular selector and arc cover |
| FW-3A, 3B | Conditional on the displayed Diophantine hypothesis | Two branches, EF only for 3B |
| FW-3C | Conditional lower bound and explicit example passed | Denominator split, no EF |
| Replay and AST | Passed | Finite computations only |
| Claimed coverage of Subcase 2 | Failed | Actual denominator classification |

## FW-1 rederivation

### From hits to volume

For the orbit $u_i=\{d^ix\}$, $G_d$ is the infimum of $N|I|$ plus the number of points outside a circular arc $I$. This follows by taking complements in the interval discrepancy and approaching endpoints. If an arc contains no consecutive orbit points it misses at least $\lfloor N/2\rfloor$. Otherwise one consecutive pair inside implies $\|(d-1)u\|\le d|I|$ for every orbit point $u$ inside, by comparing to the first of the pair. For $|I|<\tau d^{-K}$ the preceding $K$ positions ending at a clearance hit, clipped at zero, must therefore all be outside. Their union has size $V$. This proves the lower bound by the minimum of the three costs. For the stated ordinary and rounded clearances the trivial half-horizon term does not obstruct any application. Unequal initial digits put a point outside the constant two-digit cylinders containing the fixed points $a/(d-1)$, giving clearance at least $d^{-2}$ after multiplication by $d-1$.

With $h_i=k_i-1$, the initial gap is $h_1+1=k_1$ and later gaps are identical. Thus $V_K^{(F)}=V_N^{(W)}=\sum_{r=1}^K E_r$. Disjoint greedy blocks give $KP_K\le V$. The omitted initial part has length at most $K-1$ and each greedy mark with its following skipped marks covers at most $2K-1$. Well-separated twins attain the coefficient. Consecutive pairs of gaps merged by backward thinning preserve at least half the clipped sum at every $K$.

The gaps $\lfloor M/i\rfloor$ give $E_r=\lfloor M/r\rfloor$, maximum $rE_r=M$ and volume at least $M(H_M-1)$ for $K=M$. But if **all** marks are in $(T,DT]$ in one base, $V\le k_{\rm last}\le Dk_1\le D\max_{r\ge1}rE_r$. Translation into that window changes the first gap. Retain the global example, or restrict the comparator to $r\le K$ when translating. The script's two lists finish at 602 and 2186 after starting at 120 and 360 respectively.

### Spacing and rate ceiling

At fixed $K\le T_0/\log d$, the first mark in each occupied window contributes $K$. Every other gap contributes at least $\min(K,g_s)$, attained by left-justifying feasible marks. Thus the exact worst volume is $L_dK+(M_d-L_d)\min(K,g_s)$. This identity passes. Its three claimed consequences require more.

- Take one binary window, $D=5$, $T_0=\ell^4$, $J=\lceil\ell^3\rceil$, $s=\ell/J$. Consecutive indices fit with $g_s=1$. Already $K=1$ gives $\Phi\ge\min(N/8,J)=J$, contradicting $O(\ell^2)$. The ceiling in $g_s$ costs an extra $O(LJ)$.
- Take one binary window with $T_0=N^{2/3}$ and $J=\lfloor\sqrt N\rfloor$. Even spacing $s=\ell$ fits. For $K\le\frac12\log_2 N$, $V\le J\log_2 N/2$. Above it the exponential cap is at most $\sqrt N/4$. Full *clipped volume* at the chosen $K_d$ does not give full *capacity*. The choices $s=3\ell/4$ and $s=\ell$ even have the same capacity for large $N$, since all potentially maximizing scales are below both spacings.
- Give a base just one mark in every window and a second base $J-1$. Then $L_d=M_d$ in the first base, with ratio 1 at every spacing. $J\to\infty$ alone does not imply $L_d=o(M_d)$.

For the actual application $L=O_B(\ell)$ and $J\asymp\log\ell$. At $K_d=\lfloor(\ell-3\log\ell)/\log d\rfloor-2$ the cap is at least $\ell^3$, larger than $M_d K_d=O_B(\ell^2\log\ell)$. The formula at this $K_d$ and the upper cutoff $\lceil\log_d N\rceil$ squeeze the leading ratio to $\alpha+(1-\alpha)L_d/M_d+o(1)$ for $s=\alpha\ell$, $0<\alpha<1$. The first-mark correction disappears in the aggregate or in well-populated bases. At $s=\ell$ the full leading volume survives, while $s=O(\ell/J)$ gives $O_B(\ell^2)$ here.

For $K\ge\lceil\log_d N\rceil$ the cap is at most 1, and below that $V\le |H|\log_d N$. A separated thinning can be realized by putting digit 1 at its positions and zeros elsewhere, with a remote irrational tail. The zero arc costs at most $Nd^{-K}+V(H,K)$ when the tail starts beyond the inspected digits. Taking the ceiling scale gives the claimed witness upper bound. This is a one-base witness. For a budget-only guarantee one needs $c_0 2^{H_0J}\le E(J)<L$, hence $J\le(\log_2\ell)/H_0+O(1)$. Crediting only $LJ$ marks gives exactly the normalized upper coefficient in line 69. The matching order comes from the good-window construction below. An expensive upper budget alone gives no lower bound on the actual number of exceptions.

### External input and the profile budget

I checked J.-H. Evertse and R. G. Ferretti, [*A further improvement of the Quantitative Subspace Theorem*](https://doi.org/10.4007/annals.2013.177.2.4), Annals of Mathematics 177 (2013), [published text](https://annals.math.princeton.edu/wp-content/uploads/annals-v177-n2-p04-p.pdf#page=10), conditions (2.4)–(2.10), Theorem 2.3, (2.21)–(2.25), Lemma 15.3 and the proof in §18. Checked 2026-12-12, no source copy retained. The theorem controls parameters admitting a sufficiently small point **outside** the exceptional subspace. Counting rounded tags alone would not justify this premise.

Here is my independent check of the systems needed for the two pairs. Write $\eta=1/(16J)$, $C=4(D+1)$, $s=\ell$ and use log positions in $(T,DT]$. A bad window has fewer than $J$ greedy marks summed over the bases. In each base group each greedy mark with the changes it skipped. Each initial span is at most $s$. Forward, merge adjacent same-base groups when their gap is at most $(A-1)$ times the larger of their widths, counting each width as at least $s$. Each merge enlarges the maximum by at most $A+1$. Under line 100's width budget every group fits in $[t_iT,(t_i+2\eta)T]$ where $t_i$ is its left endpoint divided by $T$ and rounded down to the grid. Reverse needs no merges. Use one coordinate per group and one initial coordinate, giving dimension $m\le J$.

**Forward.** Use $y_0=P_b(T)-P_c(T)$ and signed group increments $y_i$ of the repeating cuts. A change at $k$ has increment $(a_{k+1}-a_k)/((d-1)d^k)$ before the base sign. At infinity use the sum in place of coordinate zero, retaining all other coordinates. At finite primes use coordinates. Bounds for the logarithms of the forms divided by $T$, up to $O_B(1/T)$ at a fixed finite set of places including infinity, are

$$
\lambda_{\infty,0}=-D,\quad \lambda_{\infty,i}=-t_i,\quad
\lambda_{p,0}=w_b(p)+w_c(p),\quad
\lambda_{p,i}=w_{d_i}(p)(t_i+2\eta).
$$

Indeed the sum is $P_b(DT)-P_c(DT)$ and the finite estimates follow by clearing the terminal denominators. Their total $S=\sum_{v,i}\lambda_{v,i}\le 2-D+2J\eta$.

No nonempty subsum of the group coordinates vanishes. Take its latest ending group, of base $d$, log endpoint $u$ and width $W$. Clearing $(d-1)d^{k_{\rm last}}$ leaves a nonzero integer of size at most $d e^W$ by the last digit residue. At an advantaged prime the log norm is at least $w_d(p)u-W-O_B(1)$. Earlier same-base groups lose at least $w_d(p)(A-1)W$ from $w_d(p)u$, and other-base groups lose at least $(w_d(p)-w_{d'}(p))u$, up to bounded terms. These losses dominate $W+O_B(1)$ by separation and the width budget. For $(6,12)$ either advantage exceeds $1/8$ and for $(2,3)$ it is 1, so $A=32$ suffices.

By Lemma 15.3 any exceptional subspace containing the point would thus have just one relation, a subsum indexed by $I$ containing zero. The full sum is nonzero on the distinct-cut branch. For proper $I$, the weight of this hyperplane after centering and dividing by $C$ is

$$
\frac{S/m+\min_{i\notin I} t_i-\sum_p\max_{i\in I}\lambda_{p,i}}{C}.
$$

This follows by dropping the largest weight in each local relation, supported at infinity on the sum form and the omitted coordinates. The exceptional weight must be nonnegative by comparison with the zero space. Since $S<0$ and the finite sum is at least $t_i+2\eta$ for every included group, all included groups precede every omitted group. A vanishing subsum would give equality of the two cuts at that prefix, excluded on the entire window. Ties in rounded tags cause no extra ordering factor.

**Reverse.** For a winning digit length $n$ with $v_p(r)\ge e\sigma n$, use its reflected integer expansion described below. Take the initial sum through $T$, then one signed sum per reflected group, up to $DT\le\sigma n\log d/2$. Replace coordinate zero by the sum only at $p$. The real bounds are $1,t_i+2\eta$, the finite group bounds are $-w_d(q)t_i$ at each prime $q$, and the initial finite bounds are zero except $-Dw_d(p)$ at $p$ by divisibility. Thus $S\le1-Dw_d(p)+2J\eta$. A nonempty subsum has a least nonzero digit coefficient of magnitude between 1 and $d-1$, so cannot vanish modulo the next base power after division by its lowest power. This excludes the exceptional subspace. A sufficient general choice is integer $D\ge5$ with $Dw^*(d,d')\ge5/2$ in each possible non-prime-power winning orientation. $D=5$ works here. An arbitrary $D\ge5$ alone would not imply this for all pairs.

**Translation to the interval theorem.** The rational forms are locally independent, with at most $R=m+1$ distinct forms and determinant heights 1. Put $c_{iv}=(\lambda_{v,i}-\overline{\lambda}_v)/C$, using the local mean. The sums are zero at each place, supported at finitely many places, and the sum of the local ranges before division is at most $4(D+1)$ by the weight sums. For $Q=\exp(CT)$ the twisted log height is at most $ST/m+O_B(1)\le-T/J$ for large scales in both branches. Dimension one is impossible by the product formula with the same negative total. Otherwise apply Theorem 2.3 with $\delta_{\rm EF}=1/(CJ)$, above the initial threshold $m^{CJ}$. Each interval covers at most $1+\log(\omega_0)/\log(D+1)$ geometric scales for $\omega_0=CJ\log(3R)$. The number of intervals is at most $10^5\,4^J C^2 J^{12}\log(3CJ(J+1))$. Both the last logarithm and the scales per interval are at most $6CJ^2$. Their product fits the quoted allowance $576 C^2J^4$. This verifies that $P(C,J)=10^5\cdot576 C^4 4^J J^{16}$ suffices per profile. The interval count is uniform in the point once forms and weights are fixed.

**Counting.** There are $M_r=16(D-1)J+1$ possible grid labels for integer $D$, including the lower bin and the endpoint $D$. With $a=2$ or $1$ base tags respectively the number of formal multisets including unused slots is

$$
\sum_{k=0}^{J-1}\binom{aM_r+k-1}{k}=\binom{aM_r+J-1}{J-1}.
$$

This is exact for the formal alphabet and an upper bound on realizable profiles. It gives top indices $(32D-31)J+1$ and $(16D-15)J$. Increasing the lower index to $J$ and the forward top to $(32D-30)J$ is safe. For $z=32D-30$ or $16D-15$, the binomial theorem at $1/(z-1)$ gives the exponential base $z^z/(z-1)^{z-1}<ez$. A fixed ordered pair determines the two tags. A union over forward pairs costs at most $|B|^2$. Reverse fixes the winning base and prime for all windows at one horizon.

At $D=5$, $z=130,65$. I independently summed both alphabets for all 99 pairs $(D,J)$ tested and checked $130^{130}<354\cdot129^{129}$ and $65^{65}<177\cdot64^{64}$. At $J=400$ the integer quotient of $2^{HJ}$ by $19\,110\,297\,600\,000\cdot J^{16}a^J$ is **1,557,586,837** for both $(H,a)=(11,1416),(10,708)$. In both cases $a\,401^{16}<2^H400^{16}$ and $(1+1/J)^{16}$ decreases. This proves the two effective counting bounds for every $J\ge400$ subject to the scale hypotheses. It supplies no small universal starting horizon for an irrational.

For fixed slack in $H$, line 99 leaves $O_B(\ell/(\log\ell)^2)=o(\ell)$ exceptions. The width condition follows from $\log_2(A+1)<H$ at $T_0=\ell^2$. Taking the limit in $N$ before removing slack gives the sufficient exponents $H_f^*\log 2=1+\log520$, $H_r^*\log 2=1+\log260$. These are sufficient limiting constants, with no optimality established. Each surviving window adds $J$ separated marks. In forward orientation summing $(\log d)G_d$ costs $\log b+\log c$ when passing to the maximum. At one reverse horizon every mark is in the **same** winning base, so the cost is $\log d\le\log12$ even if the winner changes with the horizon. There are $(1-o(1))\ell/\log6$ available windows on a full ladder. For $(2,3)$ cofinal equal cuts are impossible by the prime-power argument below. For $(6,12)$ either distinct cuts persist or cofinal equal cuts give unbounded winning horizons. This supplies the respective liminf and limsup in lines 74–77.

Against the printed Wave I baselines the ratios are $320\log2/(1+\log520)\in(30.57793,30.57794)$ and $320\log2\log72/((1+\log260)\log12)\in(58.18643,58.18644)$. Both requested strict inequalities pass.

## FW-2 rederivation

### A. Quantitative desert

Let $r_k$ be a nearest integer to $(d-1)d^kx$ with a fixed tie rule. Its cut at $k=\lfloor S/\log d\rfloor$ has error at most $1/(2(d-1)d^k)<e^{-S}$. A jump has $0<|r_k-dr_{k-1}|\le(d+1)/2$, hence an integer magnitude at most $d-1$. One of the two consecutive rounding errors then has magnitude at least $1/(d+1)$. Two successive non-jumps after an ordinary zero-based change at $n$ would give error at most $1/(2d^2)$ at $n$, contradicting clearance. Thus $k_0=n+1$ or $n+2$ works.

For distinct cuts at $S$ the difference is at least $e^{-2S}/((b-1)(c-1))$. If unchanged to $2S+C$, it is smaller than $2e^{-2S-C}$, impossible for fixed sufficiently large $C$. Hence each forward step produces a jump. Ratio $2+\delta$ and start $S_0=k_0\log d_0$ as in line 160 give gaps exceeding $K_d=\lfloor(\ell-3\log\ell)/\log d\rfloor$, after the at-most-one-index displacement. Ending below $(N-1)\log b$ keeps the hits in range. For the nonvacuous branch $k_0\le n+2$ leaves ample margin at the top. The number is at least $\log(N\log b/(C_2 n\log d_0))/\log(2+\delta)-O(1)$.

For a common cut at true depths $u,v$ in bases $d,d'$ with $u\log d\ge v\log d'$, cross multiplication gives, for any advantaged $p$,

$$
v_p(r_u)\log p\ge u\log d\,\big(w_d(p)-w_{d'}(p)\big)-O_{b,c}(1).
$$

A true jump has $d\nmid r_u$, excluding a large prime-power winner. Otherwise take $e=v_p(d)$ and a fixed $\sigma>0$ small enough for $v_p(r_u)\ge e\sigma u$. The initial jump guarantees $u\ge k_0\log b/\log c$. For the reflected expansion use coefficients $r_{u-i}-dr_{u-i-1}$ at powers $d^i$ and the final multiple of $d^u$. A nonzero prefix through $J$ has magnitude $<d^{J+1}$ and is nonzero modulo $d$. If the coefficients from $J+1$ through $H$ vanish, it is divisible by $p^{e(H+1)}$ whenever $H+1\le\sigma u$. This is impossible if $(H+1)w_d(p)\ge J+1$.

Take $w=w^*(d,d')$, interval end factor $w^{-1}+\delta/2$, successive start ratio $w^{-1}+\delta$, and starts from $2\log_d N/\delta+O_{b,c,\delta}(1)$ to a sufficiently small fixed multiple of $u$. Rounding and displacing by one still leave gaps $>K_d$ for large $N$ because $\log_d N-K_d$ diverges. This gives at least $\log(n/(C_1\ell))/\log(A+\delta)-O(1)$ hits in the winning base. All constants are uniform in $x$.

The arc cap dominates the required $O_{b,c,\delta}(\ell^2)$ cost. Weighting by $\log d$ and using $K_d\log d\ge(1-\delta/2)\ell$ proves line 111 with $c_\delta$ as stated. To obtain the **strict** desert and the one-index localization together, first prove it with error constant $C'_3$, then choose $C_3>C'_3+c_\delta\log2$. The smaller initial threshold is then less than $L/2$, and the larger terminal threshold exceeds $2R$. This absorbs the index shift. Substituting $\eta=O(1/\ell)$, $\eta=o(1)$ and $n=\lfloor N/\ell^\alpha\rfloor$ gives the three stated consequences as necessary bounds, without proving existence at the last position.

### B. Telescoping

If $K\le\lfloor N/2\rfloor$ and $Nd^{-K-2}\ge K$, the arc bound gives $G_d\ge\min(K,V_K)$. Thus $G_d<K$ implies $V_K<K$. Every gap is then strictly below $K$, so $V_K=k_{\rm last}\le G_d$, with the empty set vacuous. This passes even at equality in the cap hypothesis. The buffered consequence holds for fixed $\varepsilon>0$ and sufficiently large $N$.

The shorthand in line 266 is unsafe as a uniform finite statement. Let $N=12^a$ and $x=12^{-N}$. In base 12 the arc from $12^{-N}$ to $12^{-a}$ misses $a-1$ points, so $G_{12}\le a-N12^{-N}<\log_{12}N$ despite changes at $N-1,N$. Also $G_6\le N6^{N-1}12^{-N}$. This varying-$x$ check leaves the buffered eventual assertion intact.

### C. Exact left edge and both peaks

For a trough, $L=N^{o(1)}$ and $R=N^{1-o(1)}$. With the preceding slack both last change indices tend to infinity by irrationality and are below $L$. At $U=\lfloor R\rfloor\log b$ both cuts still use those true indices. The greedy repeating cut through index $m$ repeats digit $m+1$, giving error at most $d^{-m-1}$. Distinct fractions would have distance at least $((b-1)(c-1)(bc)^L)^{-1}$ but less than $2b^{-\lfloor R\rfloor}$. This proves equality, the denominator and error bounds, and the same valuation inequality as above. If both bases are prime powers the trough premise is impossible. Exclude that vacuous case before dividing by the reverse cost.

Normalize $x$ to its fractional part for line 180, or retain the integer-part multiple of $d^n$. At the winning length $n=\tilde n_j$ the low coefficient is $a_{n+1}-a_n$, and coefficient $k$ is $a_{n-k+1}-a_{n-k}$ for $1\le k<n$. Thus a nonzero coefficient reflects to change $n-k$. Use $J=\lceil S\rceil$, $H=\lfloor tS\rfloor$, $t>1/w$, and $tS\le\min(\sigma n-1,n/2)$. The same prefix contradiction applies once $(tw-1)S\ge2$. Start at a sufficiently large multiple of $\log n$ and separate starts by ratio $t+\epsilon$. The number is $(\log n-O(\log\log n))/\log(t+\epsilon)$ up to rounding. Clipping at horizon **$n$** and sending $t\downarrow1/w$, $\epsilon\downarrow0$ gives $1/\max_d((\log d)\log(1/w^*(d,d')))$ as the elementary lower coefficient. The reverse EF count at this same horizon gives line 134, since shortening the upper endpoint by a fixed factor loses only boundedly many scales. The estimates apply to every sufficiently large winning length, hence a liminf along the edges. For $(6,12)$ the respective constants are in $(0.68956,0.68957)$ and $(0.03423,0.03424)$.

For the dyadic example the odd last numerator gives true depths $h_j,\lceil h_j/2\rceil$ in bases 6 and 12, respectively. Base 6 wins eventually. The next tail leaves both expansions zero through the relevant desert after these terminations. The arc estimate in FW-3C gives $G_d\le h_j+1$ and $\log N_j\gg h_j$. To express arbitrary slowness directly, for any divergent $f$ choose $h_{j+1}\ge2^{h_j}$ sufficiently large that $f(\lfloor h_{j+1}/8\rfloor)\ge j h_j$. Then $\tilde n_j/f(N_j)\to0$ without an inverse convention.

### D. The two constructions

**Deep model.** Put $m=\lfloor(N-4)\log6/\log12\rfloor$. The current term lies in $[6^{-(N-4)},12\cdot6^{-(N-4)})$ and the next tail is negligible even after scaling by $6^N$. Thus base 6 has zeros through $N-6$ after the old prefix and a nonzero digit by $N-4$, forcing the promised change. Base 12 has the isolated 1 at $m$. The previous partial sum is $a/12^{m'}$ with $a\equiv1\bmod12$, $m'=m_{j-1}$. Its exact base-6 termination is $2m'$ since $6^{2m'}S_{j-1}=3^{m'}a$ is odd. The cut numerator has $v_3=m'$, and $2m'\log6>m'\log12$. A zero arc of length $d^{-\lceil\log_d N\rceil}$ costs at most 1 plus the old prefix and the digit blocks enlarged backwards by $\lceil\log_d N\rceil$. This is $O(\ell)$ in both bases. The unbounded zero runs and infinitely many ones prove irrationality. The peak follows from C, with EF needed for its $\log\log$ version.

**Terminal model.** Measure circle lengths in units $\varepsilon_5=6^{-5}$. The six forbidden cylinders begin at $1555a$ and have length 1. Merging the two touching the origin gives one component of length 2 and four of length 1. All gaps have length 1554. For $p=N-L+6t$ the bracket $3\cdot12^m<6^{p+4}\le36\cdot12^m$ singles out exactly one $m$. Consecutive $m$ values differ by 4 or 5 since $12^4<6^6<12^5$. The driver interval lies above $(\log6/\log12)N-L$ and below $3N/4$. All later drivers cost at most $36/(6^6-1)$ units after scaling by $6^{p-1}$. The later base-12 bursts cost at most $2\cdot6^{-16}/\varepsilon_5$ units by geometric summation and $p\le N-6$. Future stages are smaller still, since even their first possible exponent exceeds $N_{j+1}/2$. The total is below $0.01$. In particular the first driver and its entire tail satisfy the base-6 zero-prefix bound.

The two candidate arcs have forward separation greater than $2.99$ and combined span at most $36.01$. They cannot hit the same connected component or two different components, even across the origin. Thus a choice works uniformly over all future digits. Each disjoint five-digit test forces a change in $[p,p+4)$, giving at least $R$ changes. A valid negative test for the weaker **abstract arc** bracket, in the same units, is start $-1.007$ modulo the circle, displacement $2.004$ and uncertainty $0.01$. The first arc reaches $-0.997$ and the second begins at $0.997$. This tests the interval argument only.

The base-12 count defect comes from the placement. For spikes $p_0+2t$ with $p_0=N-L$, the changes run from $p_0-1$ through $p_0+2R-2$, so only $2R-1$ are inside. Moving the train two steps later stays inside and preserves every tail estimate. With $K_d=\lceil\log_d N\rceil$ the excluded orbit starts in base 6 number at most $2N_{j-1}+K_6+L+2$. In base 12 they number at most $N_{j-1}+2(K_{12}+L)+B_j(K_{12}+2W_j)$. Both are $O(\ell^{3/2})$ including $B_jK_{12}=O(\ell^{3/2})$. Adding at most 1 for arc length yields $M=O(\ell^{-1/2})\to0$. Nonperiodicity again follows from the empty runs and compulsory ones. These estimates hold for both the original and shifted placements.

## FW-3 rederivation

**A.** Suppose $|x-u/q|\ge\exp(-M_0(\log q)^\nu)$ for all large denominators and all numerators, with $\nu\ge1$. On scales from $N^\alpha$ to a fixed multiple of $N$, distinct rounded cuts give at least $((1-\alpha)\ell-O(1))/\log(2+\delta)$ separated hits. Otherwise a common cut has reduced denominator tending to infinity by irrationality. The error gives $\log q>M_0^{-1/\nu}N^{\alpha/\nu}$. Since $q\mid(b-1)b^{n_*}$, the winning log depth is at least $\log q-\log(b-1)$. The reverse ladder starts at order $\ell$ and reaches a constant times $N^{\alpha/\nu}$ or farther. After clipping and taking $\delta\downarrow0$, the two coefficients are $(1-\alpha)/C_f$ and $\alpha/(\nu C_r)$ with $C_f=(\log bc)\log2$ and $C_r=\max_d(\log d)\log(1/w^*(d,d'))$. Balancing gives $\alpha=\nu C_r/(C_f+\nu C_r)$ and lower coefficient $1/(C_f+\nu C_r)$. If $C_r=0$ equality is eventually impossible and $\alpha\downarrow0$ works without the hypothesis.

For $(6,12)$ the two reverse costs are in $(0.87643,0.87645)$ and $(1.45019,1.45020)$, the latter from $w_{12}(2)=2\log2/\log12$. The elementary coefficient at $\nu=1$ is in **$(0.2265235185,0.2265235186)$**, stronger than the verifier's explicit test. The corresponding $(2,3),(4,6),(6,10)$ values exceed $0.80518,0.32474,0.26922$ respectively. In the last pair base 6 wins over base 10's cost $0.82466\ldots$.

**B.** Use repeating cuts and the original horizon for the spacing and the cap in both branches. Forward there are at least $(1-\alpha-o(1))\ell/\log(D+1)$ usable windows. In reverse there are at least $(\alpha/\nu-o(1))\ell/\log(D+1)$, since the winning index is $\gg N^{\alpha/\nu}$ and at most $N$. Reflected marks remain in the horizon and far beyond the initial clipping range. The same balance with $K_f,K_r$ in line 224 gives $\alpha^*=\nu K_r/(K_f+\nu K_r)$ and $1/(K_f+\nu K_r)$. For general fixed $A$ one must explain why the extra $\log_2(A+1)$ in line 78 drops out here. The forward lower scale is $N^\alpha$, which dominates $64JA(A+1)^J\ell$ for every fixed $A$ and $J=O(\log\ell)$. The exceptional count itself has no $A$ factor. This justifies the displayed balance with an admissible $D$. It optimizes this two-branch split.

For $(6,12)$ the $\nu=1$ coefficient lies in $(0.0117931744,0.0117931745)$. Against $1/(640\nu\log2\log6\log72)$ the ratios at 1 and 10 lie in $(40.0886,40.0887)$ and $(97.7685,97.7686)$. For logarithmic constants I used independent rational arithmetic, reducing log arguments by powers of two, summing $2\sum_{i=0}^{29}t^{2i+1}/(2i+1)$ for $t=(z-1)/(z+1)$ and bounding the remaining positive tail by $2t^{61}/(61(1-t^2))$. Nested logarithms use monotonicity at both endpoints.

**C.** With the stretched-exponential lower hypothesis and split $\sqrt N$, the distinct case gives a positive floor for $M$. Equality gives $\log q>(\ell/2-\log M_0)^{1/\beta}$. The available reverse logarithmic span is at least $(1/\beta-1)\log\ell-O(1)$. Clipping therefore gives the stated liminf coefficient $(1/\beta-1)/C_r$ for $\max G_d/(\ell\log\ell)$ when $C_r>0$.

For the proposed $x_\beta$, set $h=h_j$, $H=h_{j+1}$ and $H'=h_{j+2}$. Binary gaps diverge, proving irrationality. Each truncation $S_j$ has odd numerator and denominator $2^h$. The positive tail is strictly between $2^{-H}$ and $2^{1-H}$. For any sufficiently large $q$, choose $2^h\le4q<2^H$. Eventually $H=\lfloor\exp((h/2)^\beta)\rfloor$.

- If $16q^2\le 2^H$ and $u/q=S_j$, then $q\ge2^h$ even without reduction. Thus $\log q\ge h\log2>h/2$. The tail exceeds $2^{-H}\ge2^{-\exp((h/2)^\beta)}>2^{-\exp((\log q)^\beta)}$. For a miss the rational separation is at least $1/(4q^2)$ and the tail below $1/(8q^2)$.
- Otherwise $2^H<16q^2$. Equality to $S_{j+1}$ is **impossible** because $4q<2^H$. The distance to it is greater than $1/(16q^3)$. Since $H'\ge4H$ and $4q<2^H$, the remaining tail is below $1/(32q^3)$.

Both polynomial lower bounds exceed the required $2^{-\exp((\log q)^\beta)}$ eventually for every fixed $\beta>0$. This establishes the exact coefficient $\log2$ for every numerator and all sufficiently large denominators. For $N_j=\lfloor H/8\rfloor$, $d=6,12$, all orbit points from index $h$ onward are within $2^{1-H/2}$ of zero since $2^h\mid d^h$ and $d^{N_j}\le2^{H/2}$. Hence $G_d\le h+1$ eventually. As $\log N_j=(h/2)^\beta-\log8+o(1)$, the resulting bound is $(2+o(1))(\log N_j)^{1/\beta-2}$ for $M$. It tends to zero exactly in the claimed example range $1/2<\beta<1$. This argument settles neither the boundary nor sharpness of the lower order.

## Independent replay and finite coverage

Windows AMD64, CPython 3.13.13 (Anaconda, MSC 1942). I captured child streams as raw bytes in memory. No run directories, bytecode, cache or separate receipts were written.

```powershell
python -I -B scripts/phase63_w2_ex_multibase_fw_neon.py
python -I -B -O scripts/phase63_w2_ex_multibase_fw_neon.py
python -I -B scripts/phase63_w2_ex_multibase_fw_neon.py --fail
python -I -B -O scripts/phase63_w2_ex_multibase_fw_neon.py --fail
```

| Mode | Exit | Stdout bytes | Stderr bytes | Observed seconds |
|---|---:|---:|---:|---:|
| Ordinary | 0 | 392 | 0 | 0.222 |
| Optimized | 0 | 392 | 0 | 0.221 |
| Ordinary negative | 1 | 0 | 604 | 0.187 |
| Optimized negative | 1 | 0 | 604 | 0.182 |

Both success streams are byte-identical to each other and to note lines 307–312, ASCII with six LF and zero CR. SHA-256 is `4ef1a60325e960287d2aa4a095e8d706810ca5f0b154ed278d6867ab123b5f49`. Empty streams hash to `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855`. Both negative stderr streams hash to `cf2eb224ce971354e02601c24381f2aae5dd237b548b79350bb48950807df59d` and end in `RuntimeError: CHECK FAILED: requested CLI negative control`.

**AST and active checks.** An independent parse and walk found 10,500 nodes. Literal types comprised 1,012 integers, 201 strings, six booleans and two byte strings. Zero float or complex literals, true division, power operators, asserts, `pow` calls, float/complex conversions or dynamic execution. I inspected all call targets and the four imports. `ast.parse` inspects syntax without executing the fixtures. All 16 distinct fixtures triggered their intended detections, including augmented operators. Extra `compile` and `__import__` samples were rejected, while integer floor division and a fraction were accepted. Both CLI failures and the in-process exception remain live under optimization. This tests the submitted source and fixtures, with no general guarantee for arbitrary future code.

**What the 6,557 checks mean.** These include primitive-domain checks, loop iterations and repeated bounds. The number of independent theorem instances is much smaller. The reported grouped counts reproduce as $24+9+7+184$, $1030+48+8+12$ and $15+194$. The fast sorted-gap identity agrees with the arc scan on 24 orbits. I also recomputed the models by minimizing $N-1-k+N(v_{i+k}-v_i)$ over cyclically sorted orbit points extended by one turn, $0\le k<N$. This directly counts the outside points of a closed supporting arc.

- The six spacing capacities in verifier order are **232, 344, 488, 624, 768, 768**. The quadratic starts $1000(w+1)^2$ test separated clusters. They do not instantiate the geometric ladder. Line 652 constructs a rational perturbed witness. The script checks the inequalities there. Irrationality and universal sharpness are outside that test.
- All 1,024 masks and six cutoffs are visited, with 63 active $V<K$ implications. The six threshold orbits are binary. The 48 reflected windows come from six proposed starts on each of nine rational inputs, filtered by valuation and digit length. The code checks the winning cut only for these nine. The deep toy example compares both cuts explicitly.
- At $N=160$ the deep toy gaps are $13.0722546\ldots,3.1111111\ldots$ and the middle-spike gaps are $30.8447027\ldots,3.1111111\ldots$. Agreement to those decimals is not an exact equality of the two base-12 values.
- At $N=320$ I recovered exponents $198,202,207,211,215,220,224,228$, choices $(1,0,0,0,0,0,0,0)$, terminal counts $39,32$, and 12 base-12 macroscopic changes. The gaps are $52.5084545\ldots,27.2377622\ldots$. Replacing only the terminal train by the paper's eight spikes from 272 gives **39, 15**. Eight from 274 give **39, 16**. The toy macroscopic positions also lie beyond $N-2L=224$ and cannot instantiate the text's macroscopic interval at this small horizon.
- Of the 194 rational comparisons, 179 use nearby admissible numerators for $4\le q\le64$ and 15 use the five denominators $32768,32769,65535,65536,65537$. None test $q=1,2,3$. For the latter five, $(h,H)=(16,256)$, so all are in Subcase 1. For $(h,H)=(4,16)$ the genuine Subcase 2 range is **$65\le q\le16383$**. I independently checked all 16,319 denominators there by exact nearest-integer distance to $qS_3$, verifying $32q^2\|qS_3\|>1$ throughout. This implies the required toy separation for every numerator. It does not retroactively change the submitted verifier's coverage.

## Evidence and disposition

The primary labels in §6 mostly separate `Paper proof`, `External input`, `Conditional`, `Finite certificate` and `Open` correctly. Strict separation needs the qualifications above. In particular the elementary constructions and the unconditional assertion that the particular $x_\beta$ satisfies the hypothesis belong under `Paper proof`. The positive transfer statements assume a Diophantine inequality. The EF strengthening requires the published theorem in addition. The finite replay supports only the finite assertions actually executed. No new Lean verification, benchmark edit or registry status follows.

**Priority remains strictly withheld** for Yaroshevskaya `Y1` and `Y2`, including rates, orientation, discrepancy and the conditional overlap. This checks the stated withholding, without asserting a priority date or independently resolving the overlap. The $\beta\le1/2$ question and a change specifically at $\lfloor N/\log N\rfloor$ remain `Open` in this argument.

Before acceptance, restrict FW-1 to its proved counting and occupancy regime, correct the terminal placement and inverse-function claim, and replay the exact paper placement and genuine second denominator branch with updated receipts. The reported EF multipliers, elementary transfer and stretched-exponential countermodel require no numerical downgrade.
