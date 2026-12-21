# Phase 81 · Wave 2 · Package B and the A/B interface

**Reviewed revision** `1fb6acb67c96935d6bccd5647da19d03c04dfe27`, confirmed by `git rev-parse HEAD` before editing, clean worktree. Independent adversarial review by a Codex agent with access to the builder note and [prior reconstruction](B-independent.md). Cross-model review is not independent human peer review.

**Package B — REVISE** the universal early-shell assertions and the quantitative tail variant of Proposition 7.2. **Combined A/B — ACCEPT** the main theorem. A §3 unconditionally supplies B's $(\mathrm H_A)$ for the specified block. There is a small difference of retained sets and a direct inequality below. No change to the law, the standard schedule or the asymptotic conclusion is needed.

For each **fixed** nonempty compact real $C$ of upper box dimension zero and each schedule (S) for $C_0=C\cup\{0\}$, one event of probability one gives a partition of the positive odds into infinite classes of uniformly zero density. On this event, simultaneously for all bounded nonconstant integer patterns $c$ and $y\in C_0$, the numbers $y+\sum_i c_i U(D_i)$ are absolutely normal. For each fixed $(b,h,H,u,v)$ the character limit is uniform in $y$ and in patterns of bound $H$ with $c_u\ne c_v$. This is a **Paper proof** with the external criteria checked below. The proof does not decide normality of $\ln 2$, produce all-thin classes or change any benchmark.

Locators below use [B](../../notes/phase81/Partitions/README.md), [checker](../../notes/phase81/Partitions/checker.py), [output](../../notes/phase81/Partitions/expected_output.txt), [A](../../notes/phase81/Selector/README.md), [dispatch](../../docs/phase81-dispatch.md) and [packet](../../docs/phase81-blocks.md) at the reviewed SHA. ACCEPT means no failure or correction needed for the stated scope. Conditional conclusions in the first table import only the stated hypothesis. The second table checks that import.

## 1. Package B standalone

| Claim and locator | Verdict | Earliest issue, correction and surviving scope |
|---|---|---|
| B1, §1 and Thm 2.1(1–5) | REVISE | (2) assumes a block exists in every shell. Restrict (2), (5) as below. Partition, infinitude, both count inequalities and birth upper bound hold for all outcomes. |
| B1, §§2.1–2.4 and 9 | ACCEPT WITH MINOR REVISIONS | The two fixed-background costs and birth comparisons hold. Qualify the hypothetical entropy charge, the changed-image claim and prior scope. |
| B4(a), Lemmas 3.1–3.2, Prop. 3.3 | ACCEPT | Averaging eliminates the internal exposure. The modal tie convention differs from the packet but is deterministic. |
| B4(b), Lemma 4.1, §5 through Thm 5.1 | ACCEPT WITH MINOR REVISIONS | Explicitly start §5 after Lemma 4.1 applies and the pair enters. The unconditional reduction, including the constants, holds. |
| B2, §6.1 | ACCEPT | Under $(\mathrm H_A)$ every nonempty proper union and its complement pass separately. The identity holds unconditionally. |
| B3, §6.2 | ACCEPT | Same hypothesis, one partition for every allowed union and prescribed background. |
| B4(c), Cor. 5.2 and §5 uniformities | ACCEPT WITH MINOR REVISIONS | The positive conditional result holds. Supply the separate negative arguments below or claim only the stated positive uniformities. |
| B5(a), Prop. 7.1 | ACCEPT | Under $(\mathrm H_A)$, simultaneous joint tests, including the exhaustive-group equivalence. External input verified. |
| B5(b), Prop. 7.2(1–2) | ACCEPT | The unrestricted supremum is one at every horizon. Uniform decay on complements for every frequency would imply normality of $\ln2$. |
| B5(b), Prop. 7.2(3) | REVISE | The threshold on one birth does not suffice. Impose it on all labels from $L$ onward. The qualitative late-tail statement holds. |
| B6, §§8.1, 8.3, 10 and checker A–G | ACCEPT WITH MINOR REVISIONS | Byte replay passes. Fix the E.2 log precision and descriptions of widths, cases and nesting coverage. Finite certificate only. |
| B6, §8.2 | ACCEPT | Nine true finite targets elaborate. Scope of individual targets below. Proofs remain Open. |

### Shells, counts and comparisons

For the envelope in §1, $H_r=o(N)$ by the box hypothesis, with net cost increased by at most $\ln2$ on adjoining zero. Both entries in the tail infimum diverge. Its bound by the current square root gives (S) since $\ln N=r\ln3$. Take $H$ integral throughout the counting argument.

**First failure, B lines 45–54.** For $C=\{0\}$ take $K_t=\max(12,\lfloor t/4\rfloor)$. This satisfies (S) but $w_1=4>3$, $q_1=0$. Shell 1 has just remainder labels $0,1,2$. Label 1 is born in a remainder and label 3 is absent at its $t_3=1$. Replace “$q_t\ge1$” by “$q_t\ge1$ eventually”. There is one occurrence per existing full block. For $i>0$ the exact birth shell is the first $t$ with $\min(w_t,3^t)>i$, in its first block if one exists and otherwise at $3^t+2i$. Alternatively require $w_t\le3^t$ throughout for the original formula. The independent reconstruction §1 correctly says “once widths fit”.

Shell 0 contributes just 1 to class zero. Bijections and the ordered remainder give a disjoint cover with at most $q_t+1$ contributions to any class per shell. Each fixed class eventually occurs in every full block and $q_t\ge1$ then. With $j=\lfloor r/2\rfloor$ the geometric sums of $3^t$ over $1\ldots j$ and $j+1\ldots r$, the latter divided by $w_{j+1}$, yield for **all real** $3^r\le X<3^{r+1}$, $r\ge1$,

$$
\sup_i d_{D_i}(X)\le 1+r+(3^{j+1}-3)/2+(3^{r+1}-3^{j+1})/(2w_{j+1})
\le 1+r+\tfrac32\sqrt X+3X/(2w_{j+1}).
$$

Charging the whole last shell is safe even at its first slot. Below 3 the bound is 1. Dividing by $X$ proves uniform density zero. The lower sum from $t_i$ through $r-1$ remains valid even when some $q_t=0$. Eventually the previous shell alone gives $\gg X/\ln X$ per fixed label.

Monotonicity gives $\beta(X)\le w_r=O(\log X)$ including 1. In [Phase 78 §4.2](../../notes/phase78/Partitions/README.md) each birth serves at most one lattice cut and a serving birth is below $k(J+1)$ for $j\le J$. Thus the upper run density is zero for every fixed length, below the positive LS-21 threshold. A bounded-gap increasing chain or the proportional intervals in [Phase 76 §7](../../notes/phase76/Results.md) would require linearly many births along a subsequence, excluding both LS-18's hypothesis and Prop. 12's. This comparison alone proves no normality.

B line 62 should specify a hypothetical union bound charging **all** labels born before $3N$. There are then at least $(3N-1)/(2L(3N))$ such labels under thinness by Phase 78 Lemma 3.1. Using $\beta(3N)$ counts the next shell's first slot. For actual truncations use the actual last cut instead, which for fixed $b$ is $3N-O_b(r+K+1)$ by the floor formula. The binary charge in either case is at least $(3\ln2/2-o(1))N/L(3N)$, allowing a fixed pair at constant log cost. For $\varepsilon\le1$, comparison with (5.2) still requires eventually $K<L(3N)/1064$ since $1536\ln2>1064$. This is a limitation of that charge only, like Phase 78 §8.

[Phase 80 Costs §§3.2–3.5, 5.4, 5.6](../../notes/phase80/Costs/README.md) supplies the following inputs.

* For $C_\gamma$, $H_r=O(\sqrt N)$ permits $K=\max(3,\lfloor r/4\rfloor)$ and $w_r\sim r/12$. The split and previous-shell bounds give $\Theta(X/\ln X)$ for each fixed label. The constants $36\ln3,18\ln3,2\ln3$ are limits of the three **envelopes**. Indeed $\sum_{t\le r}q_t\sim18\cdot3^r/r$ by reversing the geometric sum and discarding $t\le r/2$. This improves the independent-bit count in Cor. 3.5(a). [LS-23 §3.6](../../notes/phase79/Selection/README.md) gives only a log-log necessary lower bound for a serving selector.
* For fixed $\Psi$, $H_r\asymp N/L(4N)$ and $F(t)=t/g(t)$ gives $K\sim F(L(4N))=o(L(4N))$, with $L(4N)=O(\log r)$. A bounded shift $j$ of the tower level changes $F$ by a factor tending to one, by monotonicity of both $g,F$. The levels at $4\cdot3^{\lfloor r/2\rfloor+1}$ and $4\cdot3^{r-1}$ differ from $L(X)$ by at most two eventually, using $\sqrt{T_j}\ge T_{j-1}$ for large $j$. Hence $\Theta(Xg(L(X))/L(X))$ per fixed label. Only the upper estimates are uniform in the label. The entropy floor forces $\omega(X/L(X))$ under (S). B §2.3 should confine Prop. 5.4(c)'s non-enclosure assertion to the earlier projected law with full finite-cylinder support. It does not establish that claim for block permutations. A rebuilt image is outside this theorem's quantifiers.

For B §9, [LS-15/16](../../notes/phase76/Results.md) use prescribed countable lists and bases divisible by three. The LS-15 construction can choose a slowly growing budget giving a density-one residual. The arbitrary budget inequality alone need not force this. LS-16 covers finite forms, [LS-19](../../notes/phase77/Results.md#4-repairing-a-thin-partition) and LS-22 include prescribed patterns and eventual constancy on the selected subsequence. Phase 78 B5 instead varies weights. LS-25 is the ternary and powers result, LS-26 the all-base selector. Specify **upper box** dimension and avoid suggesting a compact family contains every countable list.

### Exposure, filtration and reduction

B lines 86–117 fix the restriction before any permutation. Least modal **value** followed by least exceptional label is as safe as the packet's least realizing label. They need not pick the same $d$. Neither depends on slot order. With $f\ge w/(2H+1)$ and $s=f+1\le w$, each injection of the outside labels has $s!$ completions, $(s-1)!$ per exceptional position. Each remaining set occurs for $(w-s)!$ injections. Subtracting the common coefficient $a$ leaves the phase of $d=c_{\ell^*}-a$ at one uniform position times a known unit that may depend on the exposure.

For unit $z_j=\zeta_j^d$ the diagonal and ordered off-diagonal inclusion probabilities are $s/w$ and $s(s-1)/(w(w-1))$. Thus

$$
\mathbb E\left|s^{-1}\sum_{j\in S}z_j\right|^2
=\frac{s+s(s-1)(w^2|\mu|^2-w)/(w(w-1))}{s^2}
=|\mu|^2+\frac{w-s}{s(w-1)}(1-|\mu|^2).
$$

At $s=1$ the pair count is zero. At $s=2$ the result is $(w|\mu|^2+w-2)/(2(w-1))$. At $s=w$ the loss vanishes and one exception gives exact block modulus $|\mu|$, including $w=2$. Negative differences conjugate phases. Repeats do not merge positions. Average back over the injections, then use triangle and Cauchy–Schwarz. The squared bound is at most $|\mu|^2+1/s$, giving $|M_n^{(hd)}|+\sqrt{(2H+1)/w}$. Keeping the exposure fails on checker B.3, where $a=-1,d=1,s=3$, three plus slots can remain, and the mean square over exposures is only $1/5$.

**Initial shells, B lines 125, 148–157.** Apply §5 only after $K\ge3$, $K\le r/4$ and $w>\max(u,v)$, setting earlier failure events empty. The phrase “retained” by itself does not imply $u_n<3N$. For $C=\{0\}$ take $K_t=6$ through $t=3$ and $\max(9,\lfloor t/4\rfloor)$ thereafter. At $r=3,b=3,n=80$ the cuts are $64,82$ with $B_n=76$. This is B-retained, yet 81 may have label $2=w_3$ after the jump. This example even allows the pair $(0,1)$. The eventual formulation of Thm 5.1 already absorbs it.

On late shells $u_n<3N$ and blocks never straddle shells. Earlier labels are below $w_t\le w_r$, remainder labels below $s_t<w_t$, and $0<w_r$ covers index 1. Every block starting through $l_n$ is known in full, including a crossing block. A crossing block at $u_n$ is revealed in full but only its prefix contributes. The first slot of $J_n$ is strictly above $l_n$, so its whole permutation remains independent. B's product formula integrates each fresh block separately, with the internal exposure already gone. This defines a common conditional version for all histories. All other factors cost at most one. A pair in the block guarantees nonconstancy, and $1\le|d|\le2H$ permits (5.1).

In a single shell $B_{n+8K}-B_n>8K\alpha-2\ge3K$ whenever both observations occur, also for base two. Thus $\mathcal F_{u_n}\subseteq\mathcal F_{l_{n+8K}}$. Starting with the first lower field, the tower property centers each successive real or imaginary signed component. There are at most $(4N+1)/(8K)+1\le N/K$ steps eventually. A shell violation implies a signed component above $a=\varepsilon N/(8\sqrt2 K)$ in one progression prefix. A nonempty prefix of a progression is identified by its last observation, so **all** progressions together cost at most $4N+1$ endpoints.

[Zhao, MIT 18.226, Fall 2022, Lectures 18–23, Thm 9.2.8, PDF p. 4](https://ocw.mit.edu/courses/18-226-probabilistic-methods-in-combinatorics-fall-2022/mit18_226_f22_lec18-23.pdf#page=4) gives the one-sided real martingale tail with denominator twice the sum of squared step bounds. Here each bound is 2, so the exponent is at most $-a^2 K/(8N)$. Four signs/components, the net, and $(2H+1)^w-(2H+1)^{w-1}$ deterministic restrictions give exactly the advertised upper bound

$$
4(4N+1)\exp\left(H_r+w\ln(2H+1)-\varepsilon^2N/(1024K)\right).
$$

No independence between progressions or shells is required. By (S) and $Kw=O(r^2)$ the positive log costs are $o(N/K)$, giving a summable majorant $\exp(-\varepsilon^2 3^r/(512r))$ eventually. First Borel–Cantelli and intersection over integer $(b,h,H,u,v)$ and positive rational tolerances precede all adaptive choices. There is no conditioning on an outcome-dependent pattern.

Absolute convergence follows from $H\ln2$. Summing the all-integer geometric tail gives $H3^{x-u_n}/(u_n+1)\le18H3^{-K}$. The net costs at most $4\pi|h|3^{-N}$ per centered term, so B's 8 is safe. Exclusions, tails, net and sampling loss are $o(N)$ even for a short prefix. For $\delta>\Lambda$ take rational $\varepsilon<(\delta-\Lambda)/3$ first. Each late prefix then costs at most $\delta N$. The early **length** is fixed, its sum may vary. Summing to $3^R\le\alpha M<3^{R+1}$ gives $\tfrac32\delta\alpha M+O(1)$, proving Thm 5.1 unconditionally. The weighted base-three fallback of §4(f) also works with multiples of a fixed $t$, intersecting over $t$ and normalizing by their count.

### Binary, joint and diagonal tests

The finite maximum in $\Lambda$ is bounded by the sum for $1\le|d|\le2H$, so $(\mathrm H_A)$ suffices. Uniform word limits follow by continuous upper and lower ramps for each digit interval and finite trigonometric approximants, with arbitrarily small integral gap. [Correlations.lean, normal_of_fourier](../../NormalityChecker/Correlations.lean#L113) is the matching pointwise implication. Binary indicators and complements each have a disagreement. Integrating $2/(1-t^2)$ from zero to $1/3$ gives $U(\mathcal O)=\ln2$, so their sums add to $\ln2$ without any translation argument. Empty gives 0, full gives the undecided diagonal. A background chosen afterward could cancel a singleton as in Phase 76 Prop. 10. For B §6.2 read “points at resolution” as net size. Freezing the first $w_r$ bits leaves only odds from $3N$ on, of total weight at most $9a_{3N}/8<3^{-3N}$. Interpolating neighboring scales gives upper box dimension zero.

**External input verified** on 2026-12-20 US Central, as was Zhao above. [Kuipers and Niederreiter, Uniform Distribution of Sequences, Wiley 1974, Ch. 1 §6, Thm 6.2, Eq. (6.2), printed p. 48](https://math.rice.edu/~michael/teaching/426_Spr14/Kuipers_Nied_UD.pdf#page=64) gives exactly the equivalence with cancellation against every nonzero integer vector. The text gives the trigonometric density argument by reference to the scalar proof. Use this locator in place of the memory caveat. No reliance on an unchecked theorem number in Weyl's original article is needed.

Take $x_{n+1}=(b^n W_{i_j})_j$. Integer characters ignore fractional-part reduction. Pad the vector with zeros off the distinct labels, or assign its entries on disjoint nonempty groups and zero on a leftover label. This is bounded and nonconstant. Take scalar $h=1,y=0$. The already universal event works even for uncountably many choices of groups. With exhaustive groups only constant vectors remain, giving precisely the scalar tests for $\ln2$. Joint uniformity implies those tests for **any** partition. The converse uses B for all nonconstant vectors. Repeated labels would fail the difference test.

For B lines 215–225, the odd geometric ratio is at most $1/9$. Singleton and complement errors therefore have the claimed $2\pi\varepsilon$ and $2\pi|h|\varepsilon$ bounds. At every fixed horizon, arbitrarily late singleton births force supremum one even fixing $u=0$ in the **symmetric** disagreement test. This does not require the singleton to contain 0. The complement implication requires uniform decay for every fixed nonzero $h$.

**Failure of (3) under the same threshold.** Within a jump, larger labels can be born earlier. Take $K_1=3$, $K_t=\max(27,\lfloor t/4\rfloor)$ thereafter, $C=\{0\}$. In shell 2 put label 1 at 25 and label 2 at 9. Take $L=1,m_*=25,b=M=2,\varepsilon=(9/4)a_{25}$. Then $x=U(E_{[1,\infty)})$ lies in $[a_9,9a_9/8]$. Its mean has modulus $\cos(\pi x)$ and
$1-\cos(\pi x)\ge2x^2\ge2a_9^2>7\varepsilon$.
Thus (1)'s bound fails for that tail. Replace the premise in (3) by $L\ge1$ and $\min_{i\ge L}\min D_i\ge m_*$. This holds for all sufficiently large $L$ at each horizon because a finite prefix has finitely many labels.

B line 191's other negative claims do not all follow from the singleton. At $y=0$ simultaneous approximation of finitely many $b^n W_u$ by a common integer multiplier makes the mean arbitrarily close to one, varying $h$ or the coefficient at $u$ with $c_v=0$. For varying radix and fixed frequency take $z=h W_u$. If rational use multiples of the denominator. Otherwise $(bz,\ldots,b^{M-1}z)$ is uniformly distributed modulo one as $b$ varies, by the same book's Ch. 1 Thms 3.2 and 6.2 since every nonzero character gives a polynomial with irrational leading coefficient. The terms with $n\ge1$ can approach 1 together, costing at most $2/M$ for index 0. These arguments concern the unrestricted families. A fixed finite menu of witnesses still allows uniformity.

## 2. Combined A/B interface

| Field and locator | Verdict | Comparison and action |
|---|---|---|
| A §§2–3, B §§1, 4, schedule | ACCEPT | Same eventual $3\le K\le r/4$, $K\to\infty$. Replace initial $K<3$ by 3 if desired, leaving widths unchanged. B needs (S) for concentration. A §5's (S′) and $K=o(r)$ are unnecessary. No transfer of A §5's improved cost. |
| A lines 72–87, B lines 34, 121–127 | ACCEPT | Identical $N=3^r$, odd $N+2j$ in $[N,3N)$, blocks at multiples of $w=\max(1,\lfloor K/3\rfloor)$ in slot coordinates, and observation shell $N\le x=n\log_3 b<3N$. Same even $B_n$, $l_n=B_n-2K$, $u_n=B_n+K$. |
| A lines 90–101, B Lemma 4.1 | ACCEPT | First literal difference is retention. A drops a superset of B's exclusions. Its charge of 1 covers the difference on every prefix. |
| A lines 114–224, B $(\mathrm H_A)$ | ACCEPT | Earliest aligned full block inside $W_n$ allowed. Exact normalized mean and absolute value before summation. Finite-frequency maximum allowed. |
| B §4 remark (c) beyond $W_n$ | REVISE | The wider interval is valid for a reduction **assuming a new estimate**. Restrict to $W_n$ for automatic transfer from A. |
| A §6 lines 501–511, B line 193 | ACCEPT | Exact full-block coupling and deterministic correction with the stated sign. |
| A §3 + B Thm 5.1 | ACCEPT | $(\mathrm H_A)$ discharged unconditionally in every integer base. Update B §§0, 6–7, 9–10 at integration. |

Write $E=3N-2s_r$. A requires $l_n\ge N,u_n<E$, B only $l_n+1\ge N$. Eventually $u_n<3N-r+K\le E$ since $2s_r<2w\le2K/3$ and $r\ge4K$. Thus the extra starts of B can only have $l_n=N-1$ by parity. The corresponding interval in $x$ has length 2. Even without this refinement A bounds all its drops by $O_b(r+K+w+1)$. On a B-retained start the first slot coordinate is $(l_n+1-N)/2$. Rounding it up to a multiple of $w$ skips at most $w-1$ slots, leaving at least two full blocks for $K\ge3w$. B's last window slot is $B_n-1<3N-r-1$, below the remainder. The least-start rule is admissible for A and the exponent interval runs in reverse order. On common starts choose the same block. For $h=k,d=1$,

$$
\sum_{n\in\mathcal R_B}|M_n^{(k)}|
\le\sum_{n\in\mathcal R_A}|M_n(1)|+\#(\mathcal N_r\setminus\mathcal R_A)=o(N).
$$

**Check of the imported proof.** Since $m=B_n-(2i+1)$, $3^{x-m}=3N3^{\theta_n}9^i$. Linearizing at $x$ gives $6k9^it_n$ and average error $O(|k|(r+2K+2)9^K/(wN))$. The distinct integer frequencies give period energy at most $K$ for every fixed subinterval, with derivative bounded using $9^K$ independently of either endpoint. For A's mesh the bin argument gives $\Delta(1+|A|)\le(\alpha+4)/\sqrt N$. Between resets the logarithmic derivative $g$ has $g'\ge1/9$. For large slope $|A|\ge2$ substitution costs $O(K/|A|)$ on each of $O(|A|)$ pieces. Otherwise the region $|g|<K^{-1/2}$ costs at most $18K^{3/2}$ and substitution on the remaining boundedly many pieces costs $O(K^{3/2})$. The variation charge, including reset values and end gaps, is $O_b(|k|K9^K/\sqrt N)$ per normalized mesh. Since $q/\Delta=N/\alpha$ and $9^K\le\sqrt N$, the shell second moment is $O_{b,k}(NK^{3/2})$. Rounding both endpoints costs $O(1/J+1/K)$ after division by $w\ge K/5$. The maximum over at most $(J+1)^2$ rounded intervals, including empty intervals, costs $O_{b,k}((J+1)K^{-1/4})$ by Cauchy–Schwarz. Let $r$ grow before $J$, then sum over the fixed nonzero list $k=hd$. No growing-frequency bound is used.

**Why remark (c) needs qualification.** Take $b=3$, $C=\{0\}$, $K=3\max(1,\lfloor r/12\rfloor)=3w$. Whenever a block starts at $B_n+\delta$ with $w/2\le\delta\le w$ and fits in the shell, select it, using the ordinary rule otherwise. It ends by $u_n$. Away from the ends $B_n$ advances by 2 every two starts, so the next aligned odd block start cycles through offsets $1,3,\ldots,2w-1$ with equal multiplicity per cycle. A positive proportion meet the test. There $3^{x-m}/m\le 9\cdot3^{-w/2}$, so the modulus tends uniformly to one. This wider choice violates cancellation and is never required by the main theorem.

Each zero position has $(w-1)!$ preimages independently per full block. Thus $D^A$ omits 1 and all remainders, whereas $D_0$ adds 1 and exactly the first remainder slot $\rho_r=N+2q_rw_r=3N-2s_r$ whenever $s_r>0$. Consequently
$\rho=2/3+\sum_{r:s_r>0}a_{\rho_r}$ and $y-U(D_0)=(y-\rho)-U(D^A)$.
Freeze the schedule before translating $C_0$ by $-\rho$, which preserves net sizes. No rationality or invariance of normality under arbitrary addition is needed.

## 3. B6 evidence and Wave 3 targets

### Candidate signatures at B §8.2

Re-extracted the nine theorem headers and the definition from the committed Lean fence. Added only the four listed imports and placeholder bodies to the headers, streamed to Lean on Hail in a private temporary directory using the installed Mathlib package paths. Lean 4.36.0, commit 611c117bfaf7b7ae1cfcf246ce6fba31e8f509e9, exited 0 with exactly nine placeholder warnings. No proof was checked or added.

| Target | Verdict and exact type check |
|---|---|
| sum_powersetCard_normSq | ACCEPT. Ordered-pair count for arbitrary complex entries. $2\le s\le w$ protects both natural subtractions. |
| avg_normSq_powersetCard | ACCEPT. Unit hypothesis present, real division, complex inverses and nonzero denominators. Handle $s=1$ separately in a proof using the previous target. |
| exists_frequent_value | ACCEPT. Integer absolute values with coerced natural bound. For $w=0$ take zero. Gives sufficient multiplicity, without canonical maximization or an exceptional label. |
| sampling_loss_lt | ACCEPT. The hypotheses force $f>0$, $f+1\le w$ and the strict reciprocal bound. |
| shellLabel_lt | ACCEPT. Positive width, finite permutation or remainder modulo. The total function is bounded even off shell. |
| card_shellLabel_block | ACCEPT. The strict block and label bounds suffice. The permutation maps positions to labels, inverse to B's convention. |
| card_shellLabel_le | ACCEPT. Natural quotient plus one, valid also for $N<w$, $N=0$ and absent labels. |
| exists_block_in_window | ACCEPT. Round $a$ up to a multiple. Only one block is asserted. Apply shell containment separately and strengthen for Lemma 4.1's two-block count. |
| shell_sum_le | ACCEPT. The early sum is integral and the later sum of floors is bounded by the floor of the divided geometric sum. For $r=1$ the early numerator is zero. Extend widths positively and monotonically to index zero. |

These targets do not formalize the exposure. The suggested fibre count should quantify over **injections** of the outside labels, or over the image of the restriction map. An arbitrary function with collisions has empty fibre.

### Finite audit and Hail receipt

* A enumerates 45 subset-size pairs to width 9, checks the polynomial coefficients through 60 and tests 121 **vector-prefix and size cases**, not 121 different vectors. The four fourth roots at size 2 give $1/3$. The wrong denominator and fixed-subset controls discriminate.
* B groups all permutations by labelled outside assignments and compares squared moduli with exact Gaussian rational arithmetic. The 5,336 exhaustive pattern/phase cases use two phase lists through width 5 for $H=1$, two through width 4 and one at width 5 for $H=2$. Seven special patterns on two lists give 14 more cases. The loop checks moduli, not the complex prefactor itself. B.3 is the hostile exposure described above.
* C tests all 9,841 odd cutoffs below $3^9$ for three width lists and identity, reversal and a deterministic generator seeded at 12345. The complement enumeration uses only the generated examples below $3^6$ with 8, 32 and 2 subsets. The oversized initial width counterexample is outside these fixtures.
* D.1 uses five shell indices and six bases, with 33,295 retained sample visits including possible overlaps. Only 31,231 have an in-shell nesting check. Correct B line 137 and the output header to say floor division for $w$ (at $r=28$, $K=7,w=2$). D.2 tests every alignment through $K=300$. I independently recovered all printed exclusions by differencing the first observation at $N+r+2K-1$ and at $N$ in $x$, including 113 at $(48,2)$.
* E.1 uses monotonicity of $X/\ln X$ on the tested range, floors the split sum safely, and rounds outwards to 74.157, 25.818 and 2.221. E.2 tests $H=1,2,1000$ and monotonicity covers intermediate positive integers for the exponent check at 40 and 60. I independently checked the intended 80-digit log brackets on Hail by factoring powers of two and summing 96 terms of $2\operatorname{artanh} z$ for $0\le z\le1/3$, with remainder below $3/3^{193}$ per log. E.3 checks width arithmetic to 2,000, E.4 five entries and 200 shells per entry, E.5 restriction counts through width 8 and the loss chain through 120, E.6 seven schedules through 80.
* **Precision defect, checker.py lines 823–828 and B §8.1.** The last $\ln r$ is evaluated **outside** the 80-digit context. At $r=60$ the default 28-digit value plus $10^{-70}$ is still 4.094344562222100684830468813, below the true log by about $6.51\cdot10^{-29}$. Move that computation inside the context. The printed E.2 inequality survives independently. Use $\ln 2<1,\ln 2001<8,\ln(4(4N+1))<4+2r,2\ln r<10$. On Hail I checked that the resulting integer upper bounds $6{,}973{,}568{,}921$ and $411{,}782{,}264{,}189{,}473$ are below $N/(204800K)$ at 40 and 60 respectively.
* F.1 gives overlapping finite brackets by geometric tails. F.2's rational-zero check is tautological. F.3 finds the first odd thresholds 633, 211 and 505 for the three printed pairs, with $2\pi<7$ by the alternating Machin bounds. It tests the singleton threshold only. G counts $6\cdot4+15\cdot24+20\cdot124=2864$ padded examples. The constant-vector control tests constancy only. Neither test proves a distributional limit.

On 2026-12-21 at 03:52:04 UTC I streamed the two LF blobs from `git show <reviewed SHA>:notes/phase81/Partitions/<file>` via base64 and `ssh -o BatchMode=yes hail` to a private `mktemp -d /tmp/p81-b-audit.XXXXXXXX` with umask 077. Hail reported Linux 7.0.0-43-generic x86_64, Python 3.14.4. No WSL or shared timing directory was used. The exit trap removed the temporary files and directory and verified absence.

```sh
python3 -I -B checker.py >plain 2>err1
python3 -I -B -O checker.py >opt 2>err2
cmp plain expected_output.txt
cmp opt expected_output.txt
cmp plain opt
wc -lc plain opt err1 err2
sha256sum checker.py expected_output.txt plain opt
```

Both exits and all comparisons were 0. Wall times were 6.573 s and 6.818 s. Each output had 56 lines, 4,576 bytes, 109 checks and zero failures. Both stderr streams were empty. Input hashes agreed before and after.

| LF bytes | SHA-256 |
|---|---|
| checker.py, 37,410 bytes | `35633c911e4515152fd33b6fa32b1d2d5cd0dc7097fc6b873386c732bb3d1cf0` |
| expected_output.txt, plain, opt | `4d51ddc697fc8bf84472f08d20bc7f26f366352ea9afd19f096e9da888f08bdb` |

**Wave 3 priority.** Preserve the original window, restrict the early-shell clauses, fix the tail premise, and add the three boundary fixtures above to the finite tests. The main all-base conclusion needs no additional cancellation hypothesis.
