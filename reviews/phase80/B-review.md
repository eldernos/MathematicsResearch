# Phase 80 · Wave 2 · Package B adversarial review

**REVISE.** For a fixed nondecreasing nonnegative budget on $[1,\infty)$, unboundedness is necessary and sufficient at zero in base three. The same construction works throughout $\mathbb Q+\mathcal Z$. Both entropy orders and both advertised sufficient schedules survive. The finite interval for $\Psi$ is **refuted at $r=20$**. Two further corrections affect how the costs may be used. The floors require B's specific sampling probabilities, and a general schedule requires the cumulative mean across shells.

Reviewed clean HEAD `7d9a65e01a5e7a116311bc4a2e92d380b8ee46de` on 20 December 2026 in an isolated worktree. Independent AI review of the submitted arguments and code. Cross-model review is not independent human peer review. Line numbers below refer to [B](../../notes/phase80/Costs/README.md), [checker](../../notes/phase80/Costs/checker.py), [output](../../notes/phase80/Costs/expected_output.txt) and [A](../../notes/phase80/Selector/README.md) at that revision. The mathematical deductions are paper proofs. The classical theorems are external inputs. The replay is a finite certificate only.

| Claim | Verdict | Location and scope |
|---|---|---|
| B1.1 | ACCEPT WITH MINOR REVISIONS | 32–69. Valid for integer exponent searches. Specify the domain. |
| B1.2 | ACCEPT | 71–77. Periodic tails suffice. |
| B1.3 | ACCEPT | 79–90. Same selector for every translate in the stated group. |
| B1.4 | ACCEPT | 92–98. Classical corollary supersedes the old open item. |
| B2.1 | ACCEPT | 102–130. Internal covers and strict separation, including perfect squares. |
| B2.2 | REVISE | 16, 134–153. Exact starts and asymptotics pass. REJECT the upper decimal at 20. |
| B2.3 | ACCEPT | 157–169. The two sums hold simultaneously at all sufficiently large real cutoffs. |
| B2.4 | ACCEPT WITH MINOR REVISIONS | 173–183. Both named rates pass under A. Qualify the arbitrary auxiliary function. |
| B2.5 | REVISE | 7, 19, 185–204. Both floors pass for B's law. Neither holds for all of A's laws. |
| B3.1 | REVISE | 20, 212–236. Identities pass. Restore Q79's budget and weaken the logical non-implications. |
| B3.2 | ACCEPT | 238–248. Almost sure and large-shell statements only. |
| B3.3 | ACCEPT WITH MINOR REVISIONS | 250–262. Specify projection onto the residual and justify the infinite carry-over comparison. |
| B3.4 | ACCEPT WITH MINOR REVISIONS | 264–275. Thinness and exclusion of infinite witnesses pass. Correct the inherited example and finite count. |
| B3.5 | ACCEPT WITH MINOR REVISIONS | 277–287. Universal entropy floor passes. Restrict the cost consequence to the specified law almost surely. |
| §6 | REVISE | 303–319. Hypothesis follows from A. REJECT the last general local cost formula. |
| Checker | REVISE | Arithmetic and replay pass. Several printed or cited claims exceed the implemented tests. |

## B1 · Classical input and quantifiers

**First ambiguity, line 56.** Write $e\in\mathbb Z_{\ge1}$ in the minimum. A real search need not attain it. For instance let $\beta$ vanish through 5, equal $1.5$ on $(5,25]$ and equal $1.5+X-25$ above 25. The first integer choice is 2. In general unboundedness and monotonicity give each integer minimum. The maximum in the recursion preserves $\delta_i\ge\delta_{i-1}\ge1$ and $\beta(5^{f(i)})\ge i$. Thus the indices are distinct odd integers at least 5. For $1\le X<5$ or before the first choice the count is zero, even if $\beta(1)=0$. Otherwise the last selected index gives $j=d_D(X)\le f(j)\le\log_5 X$ and $j\le\beta(5^{f(j)})\le\beta(X)$. This includes equality at a jump and needs no continuity.

**Sources verified.** The three downloaded PDF hashes agree with B line 371. I checked the statements and substitutions, without re-proving their analytic inputs.

* [A. N. Korobov, 1990, Theorem 1](https://www.mathnet.ru/eng/mzm3165), Russian scan pp. 30–31, rendered on Hail. With $p=5,q=3$, the increasing natural sequences $\lambda_\nu=f(\nu+1)$ and $\mu_\nu=5^{\lambda_\nu}$ satisfy the non-strict inequality at equality, starting at $\nu=0$. The conclusion is normality to base $q$ of $\sum p^{-\lambda_\nu}q^{-\mu_\nu}$. No convexity assumption occurs here.
* [Bailey–Crandall, Experimental Mathematics 11 (2002)](https://www.davidhbailey.com/dhbpapers/bcnormal-em.pdf#page=7), Definition 4.1 p. 533, Theorem 4.8 p. 535 and Corollary 4.9(v) p. 536, also [author manuscript, 20 March 2003](https://www.davidhbailey.com/dhbpapers/bcnormal.pdf#page=16). The coprime bases are $b=3,c=5$. Start both sequences at zero, then use $m_k=5^{f(k)}, n_k=f(k)$ for $k\ge1$. The $n$ increments are nondecreasing from the first. For $\gamma=2/3$, the normalized $m$ increment is $5^{f(k)/3}(1-5^{-\delta_k})$ except that the parenthesis is 1 at $k=1$. Each successive ratio is at least $5^{\delta_k/3}(1-5^{-\delta_k})$, increasing in the positive increment and already of cube $64/25>1$ at 1. This verifies the theorem directly and the series matches (v).

Each series equals $U(D)/2$. Weyl at frequency $-2h\ne0$ handles the sign and doubling. A bounded budget forces finiteness, including the empty case. In an eventual period of length $P$ there are at most $P$ words of any one length, so some word has limiting frequency zero. A smaller unbounded budget such as $\sqrt\beta$ gives the no-slowest-growth conclusion. [Phase 79](../../notes/phase79/Selection/README.md) lines 234 and 276 are superseded exactly for zero in base three. [Iterated.tex](../../papers/public-2612/normal-subsums/source/Iterated.tex#L141) already gives the tower example. The budget adaptation is a formal corollary.

For $y=z+a$, $z\in\mathcal Z$, $a\in\mathbb Q$, start from the normal number $-U(D)+a$ by [Phase 75 Lemma 2](../../notes/phase75/Results.md#L42). The change in its Weyl mean is bounded by $2\pi|h|M^{-1}\sum_{n<M}\Vert3^nz\Vert\to0$ by Phase 79 Lemma 4.2. This is deterministic for every $y$ with **one** $D$, without a uniform rate. [Maxfield, Definition 4 and Theorems 2–3](https://msp.org/pjm/1953/3-1/pjm-v3-n1-p13-p.pdf#page=2) also give the power-base consequence for $k=1$. B1 supplies no base-six conclusion.

**Scope correction, lines 26, 301.** Even before A, take a ternary normal $t$ and the square-position Cantor set $P\subset\mathcal Z$. Then $t\notin\mathbb Q+\mathcal Z$ by applying Lemma 4.2 to $t$ and $-t$. The whole uncountable compact $t+P$ is outside this additive group. LS-12 at $t$ followed by Lemma 4.2 serves it at log-star cost. Remove the blanket absence-of-mechanisms claim. LS-14 does support the contrast between zero and one computable hard point.

## B2 · Covers and finite obstruction

**Rapid decay.** Phase 79 lines 86–96, 168–172 give the bounds for both variants. Zeroing after $k=\lceil\sqrt n\rceil$ leaves internal centers with error below $3^{1-(k+1)^2}$. Put $j=\lfloor\sqrt{n-1}\rfloor$. At the first different bit $i\le j$ the real gap is at least $(1-3^{-2i})3^{-i^2}\ge(8/9)3^{-j^2}>2\cdot3^{-n}$. This works at $n=2$ and deliberately backs off one bit at $n=j'^2$. Hence even a closed ball catches at most one witness. Carries cannot change that distance. Substituting $n=4N$ gives B2.1. The envelope check reduces to $16\cdot3^s\ge s^2(H_s+s+1)$. For $s\ge10$, $16\cdot3^{s/2}/s^2$ exceeds 3 and increases. The finite check includes the smaller cases. The cap $K_r\le r/4$ applies from 12 onward.

**Actual groups.** [Phase 76](../../NormalityChecker/Phase76Partition.lean#L28) defines marks by indexAt. [Phase 75 Bridge](../../NormalityChecker/Phase75Bridge.lean#L116) lines 116–125 and 302–317 give $R_s\ge32$ and $m\ge2^{8R_s}\ge2^{256}$. The small mock marks in [Phase 78 §6](../../notes/phase78/Partitions/README.md#L210) are fixtures. For the actual layout the first four starts are $1,3,5,11$, followed by $(32768-8)/4=8190$ groups of four. From 65537 the extra count is $\lceil(\lceil X/2\rceil-32768)/5\rceil$ for integer $X<2^{256}$. For real $X$ use its floor. B counts starts exactly, with no assertion that entropy itself equals the upper bound.

Fixing every started bit including its entire group leaves error at most $3^{-X}/(X+1)$ by summing over all larger integers. This avoids using $a_{X+1}$ outside its odd domain at odd $X$ (145). At a differing birth $m$, later odds weigh at most $a_m/8$. The resulting $7a_m/8>2\cdot3^{-X}$ is equivalent to $7\cdot3^{X-m}>8m$. Thus the integer cutoff in Proposition 3.3 suffices. For $X=4\cdot3^r$ it is exactly $c_X=r+2$ for $r\ge1$ by testing $r+1,r+2$. The lower count loses $O(\log X)$ sites and $O(L^2)$ marks and divides by at most $L=L(X)$. For the upper count there are fewer than $\log_2 X$ early starts, at most $L$ capped groups, two partial groups and at most $(X+1)/(2(L-1))$ other starts. This proves the two asymptotic bounds.

**First false numerical step, lines 16 and 147.** At $r=20$, $N=3486784401$ and the lower and upper start counts are 1394715399 and 1394715401. In particular

$$
0.277259197965 < H_{20}/N < 0.277259198364 .
$$

Output line 41 already warns of this. Use $21\le r\le160$ for $[0.277258,0.277259]$ or raise the upper endpoint to $0.277260$ from 20. At 21 the upper bound is below $0.277258980951$. I checked all $1\le r\le160$ independently on Hail with the counts above and the first 20 terms of $2\sum_{j\ge0}3^{-2j-1}/(2j+1)$, remainder at most $9/(4\cdot41\cdot3^{41})$. Only 20 fails in the claimed range. The ratio $3H_r/N>4/5$ passes even at 1–8, omitted by checker E.2. The floor 3 is active throughout. The approximation 1.90 describes the five-element regime. Replace “any computable scale” by the actual finite range, and “beyond any computable range” (69) by “beyond the search cap”.

## B2 and §6 · One outcome, schedules and floors

**B2.3 passes.** Each shell $[3^s,3^{s+1})$ for $s\ge1$ contains $3^s$ eligible odds. The exponential moment bound $\mathbb E e^{uS_s}\le\exp(\mu_s(e^u-1))$ with $u=\pm\ln2$ gives the two stated Chernoff estimates. The means eventually dominate $3^s/s$, so the exceptions are summable. On one event every late shell count lies between half and twice its mean. At $3^s\le X<3^{s+1}$ all previous shells are complete. Dropping the current one below and including it in full above gives precisely line 161 with the finite initial cost. At equality with the next endpoint the previous shell enters the lower sum and the new first odd belongs only to the new shell. Geometric summation with probabilities tending to zero proves density zero and the lower sum diverges.

**Exact interface.** A lines 50–106, 207–278 and 423–449 imply both forms in B lines 305–309. A uses the same nonempty real compact set, internal closed radius $3^{-4N}$, natural logs, shell boundaries, independent odd bits starting at 3 and eventual width cap. No containment in the unit interval or zero membership is required. Set $q_s=\ln K_s/K_s$, weakly decreasing to zero, below $1/2$, with $K_sq_s=\ln K_s\to\infty$. The entropy ratio is identical. The $8N\exp(H_r-\epsilon^2N/(144K_r))$ estimate is summable, and the net comparison follows restoration of the original phases. The uniform ternary conclusion suffices. A also gives powers by deterministic weights and separately claims all integer bases via a moving window. The warning in [A-independent](A-independent.md) §1.3 concerns the unchanged ternary mesh. No other-base extension is needed for B. A's probability-one count and normality events intersect. Apply A to each fixed reflected translate as a new input. Equal entropies do not give a single event for all real translations.

**Rates.** A lines 438–449 and A-independent §2.4 give the stronger almost sure equivalence
$$
d_D(X)\sim\sum_{t<s}3^t q_t+
\left(1+\left\lfloor(X-3^s)/2\right\rfloor\right)q_s
$$
with shell indices starting at 1. The upper bound is $O(\sqrt X+Xq_{\lfloor s/2\rfloor})$ and the previous shell gives $\gg Xq_{s-1}$. For the rapid set $K_s=\max(3,\lfloor s/4\rfloor)$ gives $\Theta(X\ln\ln X/\ln X)$, consistent with A-independent §6.1. B's split at $\lceil s/2\rceil$ and $y=s/8-1$ works. Its previous-shell lower estimate normalized at the far endpoint tends to $2\ln3/9$. The finite constants 16.813 and 0.1533 refer to deterministic bounds, with the initial cost still to add and $s-1\ge s_0$ required below. LS-23 Theorem 3.4 gives only $\log_3(\log_2 X/4)-O_D(1)$ as a necessary count. Update lines 200–204 and 301 on accepting A.

For $\Psi$, $L(4\cdot3^s)$ and $L(3^{\lfloor s/2\rfloor})$ differ from $L(X)$ by at most one eventually, since the smaller scale exceeds $\log_2 X$ and $4X<2^X$. Write $L=L(X)$.

* B's square-root choice and the default tail infimum both have $K_s\asymp\sqrt L$. The latter follows by bounding every future raw width below by a constant times the current $\sqrt L$ and using the current upper bound. This yields $\Theta(X\ln L/\sqrt L)$. Line 181 uses $K_r\le\sqrt L$ only eventually.
* A lines 481–495 choose $K_s\sim L/\ln L$ and **still** $q_s=\ln K_s/K_s$. This admissible increasing width has $K_sH_s/N=O(1/\ln L)$ and gives the stronger $O(X(\ln L)^2/L)$, already under B's general-width hypothesis. Both rates are valid. The same estimates apply to the full and carry-over images by the birth counts below. For line 183 require a divergent nondecreasing width comparable to $L/\psi$, with $\psi\to\infty$, $\psi=o(L)$ and half-shell comparability, or use the explicit schedule above.

**Failure at line 319.** Lemma 3.4 does not replace the cumulative mean by $Xq_s$. Take a singleton, $s_j=4\cdot2^{2^j}$ and $K_s=s_j/4$ on $[s_j,s_{j+1})$, with 3 initially. This satisfies B's general hypothesis. At $X=3^{s_j}$ the previous shell contributes at least $Xq_{s_j-1}/6$ eventually almost surely and $q_{s_j-1}/q_{s_j}\to\infty$. Use the cumulative formula or assume regularity. This realizes the warning of A-independent lines 125 and 285 without any fictitious entropy spikes.

**B2.5 scope.** Under B's law $K_s\le s/4$ gives the first floor by monotonicity of $\ln u/u$. If $H_s\gg N/L(4N)$, then $K_s=o(L(4N))$. Take $K_{s-1}\le\epsilon L(4\cdot3^{s-1})$ eventually. That tower index is $L(X)+O(1)$ in both directions. The previous shell thus gives a normalized liminf at least $1/(18\epsilon)$, proving the second floor. These are almost sure method bounds.

A lines 425–436 allow **free** $q_s$. Counterexamples to the broad readings at lines 7, 19, 189, 191 and 287 follow by taking $q_s=\sqrt{\ln K_s}/K_s$. This is decreasing for $K_s\ge3$ and $K_sq_s\to\infty$. For a singleton take the linear capped width, yielding $O(X\sqrt{\ln\ln X}/\ln X)$. For $\Psi$ take $K_s\sim L(3^s)/(\ln L(3^s))^{1/4}$ with floor 3 and a monotone initial extension. Then $K_s/L\to0$ and the count is $O(X(\ln L)^{3/4}/L)$. Both beat the respective claimed floors. The general requirements still force $\omega(X/\ln X)$ and, in the high-entropy case, $\omega(X/L)$ by $q_s K_s\to\infty$ and the previous shell. Disjointness and thinness still fail almost surely.

## B3 · Coupled partitions

**Dictionary, lines 216–236.** Phase 79 lines 22–26 require $d_D\le L$ in Q79, excluding 1. B's (i) alone describes unrestricted service and (iii) uses the distinct thin convention. Restore those distinctions. Absolute convergence and disjointness give
$$
U(E_S)=U(\mathrm{col}_S)+\Psi(s)
=U(\mathrm{col}_{S\setminus J})+\Psi^{\rm full}(s).
$$
Oscillation ensures a nonempty proper union for every off-$J$ choice. Every finite bit prefix extends to an oscillating string and the sums are continuous. A fixed off-$J$ column must therefore serve the dense reflected family $-x-\Psi^{\rm full}(s)$ if **this layout** realizes the target. The empty off-$J$ choice also matters. For a specific column use, for example, $R$ even or the actual [pick](../../NormalityChecker/Phase77Repair.lean#L81) starting above 0. An arbitrary infinite $J$ alone need not omit a label. Correct the sign at 301. Splitting according to membership of $i_0$ gives exactly Proposition 5.2, since in the containing case the omitted pattern is nonzero and $U(\mathcal O)=\ln2$. The existential target over partitions does not require the LS-22 layout. Differences of quantifiers at 232 show no direct substitution, not logical independence. Withdraw the two-way non-implication claim at 20.

**Marks and circularity.** Phase 76 lines 19, 28–30, 158–173, 616 give at most one mark per column for $l\le s\le L-2$, hence at most $L(L-1)/2$ overall, including zero at $L=0,1$. A disjoint selector is confined to those marks. For late shells each mark hits at most $3K+1$ windows, so all but $o(N)$ cuts have no fresh random bit and conditional modulus one. The count floor forces infinitely many selected residual indices almost surely.

Under LS-22 finite deletion affects finitely many ranges up to a reindexing since the cap eventually disappears even after deletion. The example at 5 leaves $\{7,9,11\},\{13,15\}$. Corresponding sums differ rationally in both directions. For infinite deletions say only that this argument gives no general correspondence. For line 258 the finite check alone cannot prove persistence. A short justification uses residual ranks in the original stream. After deleting 5 the second group ends one rank later. At subsequent common group indices the later-starting version needs at least as many elements, since at each equal offset its threshold is weakly larger. Induction preserves strict displacement. This compares equal indices.

At 260 take $D^*=D\cap\mathrm{Res}$, or sample the projected bits. Unprojected A does not enforce containment in the residual. Every finite residual cylinder has positive probability. The all-ones point after regrouping is $U(\mathrm{Res})-U(D^*)$. By continuity and closedness even an almost sure compact enclosure for this fixed law contains the full projection image. Freezing all bits beyond $n-c_n$ leaves $n/2-o(n)$ free bits by the mark bound. The strict separation above proves dimension at least $\ln2/(2\ln3)>0.3154$. This uses unrestricted projected support. It gives no such result for a fixed thin budget. The cancellation at 262 is exact for the residual and the removed set together.

**Carry-over, lines 266–275.** Handle $c=0,1$ directly. For $c\ge2$ the preceding element left the group open, so $c\le\min(\max(1,L(X)),k+1)$. Adding $\max(0,L(X)-1-j(k))$ proves thinness since $j(k)\ge k$. At $X=1$ the allowance is 1. Every group closes by $k+1$ and every class has an infinite column. For a late group ending in range $\rho$, the completed groups and this group cover the residual through $T_{\rho-1}$ with at most $\rho$ elements each. Thus $k+1\ge(T_{\rho-1}/2-O(\rho^2))/\rho>\rho$ eventually. The nondecreasing threshold and first hitting give size exactly $\rho$ then. Exclude $g_0$ from line 272. At a cutoff, starts through range $L-2$ cost at most $\log_2 X$, completed uncapped later starts consume at least $L-1$ sites each, at most $L$ are capped and one can be unfinished. Add the marks for class births. This proves the inherited upper estimate and zero birth density. Finite extras preserve the rational correction and hence the LS-19 normality conclusions. Replace “verbatim” at 271 since Phase 78 item 2(b)'s initial groups change.

At the later endpoint two late groups consume at least $1+L(X)$. An infinite union survives finite modification with infinitely many intact groups, contradicting thinness. By injectivity from the $7/8$ gap, Phase 79 line 250's **infinite** exact witnesses and the finite-modification mechanism for those unions disappear. Finite witnesses remain, and other rational differences are undecided. This leaves log-star Q79 open.

**Universal bound.** At $X'=X-c_X$ divide the odd count by $\beta(X')$ and discard at most one label. The first differing birth gives the same strict packing inequality irrespective of interlacing. For density-one residual groups replace the odd count by $X'/2-o(X')$, giving the same asymptotic floor. For full classes indexed by $J$, only $O(L^2)$ off-$J$ births can be lost. The upper bounds above give the matching order for these specific layouts. No arbitrary thin layout is promised a matching upper bound. At 287 retain “almost surely” and the law restriction. Phase 78's run, bounded-gap and separate-charging obstructions have their stated hypotheses. Its random-weight comparison concerns the three specified size inequalities only. Nothing here settles the all-thin target.

## Checker audit and Hail receipt

**Finite assertion tested.** Deterministic standard-library checks on the committed data, no seed. A–C test four identities, increments 1–200 and generated increments, eight budget prefixes with $i\le40$, integer search cap 200000, brute force 1–200000, and four rational controls with both signs. D checks exponents through 60, envelope through 400 and shell constants on 40–300. E simulates through 400001 and brackets entropy on 9–160. F uses 16 complement patterns, 32640 pairs, two grouping simulations and cutoff arithmetic. These tests do not certify normality or an almost sure event.

* Lines 38–43, 649–653 use explicit failures and nonzero exit. AST count of assert statements is zero. Lines 69–103 use [correctly rounded Decimal.ln](https://docs.python.org/3.14/library/decimal.html#decimal.Decimal.ln) at 60 significant digits, then exact fractions widened by $10^{-50}$. The largest argument used is 331. I independently enclosed all 330 cached logs on Hail by reducing $n=2^k u$ to $1\le u<2$ and using 60 rational terms of $2\operatorname{atanh} z$, $z=(u-1)/(u+1)$, plus $k$ times the same series at $1/3$. The remainder is at most $2z^{121}/(121(1-z^2))$. All intervals lay inside the checker's brackets. Division and quantization both round outward. Change the equality with 0.3154 at 646 to a lower bound.
* Lines 15, 183–184, 230–270. Correct the docstring's million to 200000. Only generated jumps are checked. The bounded stops show search exhaustion, with the global obstruction proved separately. Define $L(0)=0$ for the compositions and clip the double logarithm as implemented. Lines 310–324 test absence from the periodic tail. For $D=\{5\}$ the positive expansion starts with 00, the very word absent from the cycle. Qualify “missing” accordingly.
* Lines 409–412 compare an upper bound to another upper bound. Use a lower bracket for the envelope on the right when testing the exact inequality. The analytic split is valid independently. Lines 545–552 test a weaker lower expression using $X-1$ and a weaker upper expression using bit length. I reran all 261 D comparisons against the lower envelope and all six E comparisons with $X/2$ and floor log base two. Both tightened tests passed. E.4 samples four leading terms only.
* Lines 513–539 check the ratio floor but omit the decimal interval assertion. Add an explicit test of both endpoints for every corrected index and a separate regression for 20. Keep output and prose synchronized.
* Lines 605–618 omit the final group unconditionally. A separate first-hit iteration on Hail found 41640 groups, the last **complete**, consisting of 399993, 399995, 399997, 399999 and 400001. There are **41638** full late groups under line 611's definition and three crossings. Include all observed elements for thinness and test closure before excluding a group from fullness. The pair loop tests neighbours only, though fullness proves the general result. F.4 compares 2500 same-index groups, excluding the final partial one. F.5 rechecks its loop exit inequality for 20–2000. The dimension proof is on paper.

**Reproduction.** From the clean reviewed revision I streamed the two LF Git blobs via base64 over `ssh -o BatchMode=yes hail` into a private Linux x86_64 directory, using `set -eu`, `umask 077`, `T=$(mktemp -d /tmp/p80b-review.XXXXXXXX)`, `trap 'rm -rf -- "$T"' EXIT` and `cd "$T"`. No persistent run directory or separate manifest. Python 3.14.4, both runs completed.

```sh
sha256sum checker.py expected_output.txt
time python3 -I -B checker.py >plain 2>err1
time python3 -I -B -O checker.py >opt 2>err2
cmp plain expected_output.txt
cmp opt expected_output.txt
wc -lc plain opt err1 err2
sha256sum checker.py expected_output.txt plain opt
tail -2 plain
```

Both exits and both comparisons returned 0. Wall times were 2.439 s and 2.520 s respectively. Both stderr streams were empty. Both outputs had 60 lines, 4207 bytes, 865 checks and zero failures. Input hashes were unchanged.

| Artifact | SHA-256 |
|---|---|
| checker.py | `a9770694cb6b8605da48f08a49894b37b57699e174b5e941833a26d039893093` |
| expected_output.txt, plain, opt | `d182a72bddf4942a7235e3c5f0f1760c71a8a73297bdaa09cd8fa655f2b53d0c` |

**Next check.** After repairing the claims and checker, replay both modes with the corrected boundaries, the final closed group and the jump example. Keep the schedule conditions adjacent to every floor. The gap to LS-23's lower bound, disjoint selection at log-star cost and the coupled all-thin problem remain open.
