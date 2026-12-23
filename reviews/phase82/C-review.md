# Phase 82 Wave 2 · Package C adversarial review

**REVISE for publication as written.** The linear transfer survives. For a fixed compact background of upper box dimension zero, nondecreasing integer widths satisfying (S′) give the LS-29 partition with simultaneous absolute normality for every bounded nonconstant integer pattern and every background point, almost surely. Uniformity holds within each fixed disagreement stratum. The sub-*X*/L partition gain holds for each fixed 0 < θ < 1 on either fixed grouped image and their union. The broader ψ family needs a restriction for that gain. Several geometric and method-limit assertions are false as written.

I checked HEAD **54b9d18b718b386b1d55baab3d26e7b5963bfc17**, tree **be5c59a74e160f54a41e2e66807acc88b98bed36**, before editing. The checkout was clean. This is a separate AI review of [Costs](../../notes/phase82/Costs/README.md) against [dispatch §C](../../docs/phase82-dispatch.md) and the [nonlinear packet](../../docs/phase82-nonlinear.md). Cross-model review is not independent human peer review. Finite checks prove finite facts only.

| Claim | Verdict | First issue or scope |
| --- | --- | --- |
| C1, Theorem 2.1 | ACCEPT WITH MINOR REVISIONS | Equations (2.1)–(2.8) pass. §0 confuses the uniform envelope with the actual loss. |
| C1(a), Prop. 2.2(1) | REVISE | The base-2 alignment inference fails. Two stated thresholds also fail. The existential refutation survives. |
| C1(a), Prop. 2.2(2) and §2.3 | ACCEPT | Full chunks work in every base, including with different upper cuts. |
| C2, Lemma 3.1 and Theorem 3.2 | ACCEPT | The lag, history, entropy and prefix estimates pass. The linear result uses no B premise. |
| C3a, Lemma 4.0 and Theorem 4.1 | ACCEPT WITH MINOR REVISIONS | Use packing for the union lower bound and fix a strict inequality. The two displayed count orders pass. |
| C3a, §0 and §4.4 general ψ gain | REVISE | ψ(t) = ln t is allowed and gives Θᵢ(X/L). |
| C3b, Prop. 4.2 and Prop. 4.3(1) | ACCEPT | Endpoint failure and both method floors pass. |
| C3b, Prop. 4.3(2) and comparison table | REVISE | The exact cap is sufficient. The asserted necessity, crossing threshold and universal comparison need correction. |
| C4 | ACCEPT | Nine open signature proposals elaborate. No proofs tested. |
| §6 | ACCEPT WITH MINOR REVISIONS | Conditional regular-stratum interface only. Qualify the intercept obstruction. |
| §7 replay | ACCEPT | Both executions and all three byte comparisons passed. |
| §7 coverage and arithmetic | ACCEPT WITH MINOR REVISIONS | Restrict prefix and drift descriptions and make interval directions explicit. Independent checks recover the reported numbers. |

## C1 · What is fresh

The dependency is [LS-29 §§1–3](../../notes/phase81/Partitions/README.md) for the law and sampling identity, then fresh-block factorization, then the conditional moment. In §2.1 replace `E_r < 3N` by `E_r ≤ 3N`. Equality occurs whenever w divides N, for example w = 3. Only the strict inequality at the actual upper cut matters. Old remainders, even a whole early shell with no full block, use labels below the current width by monotonicity. Index 1 is deterministic. A block beginning at or before the initial cut is known in full.

For any two starts in the same complete safe chunk,

$$
N\le l_p\le l_n<\min J_n\le\max J_n\le B_n-1<u_n\le u_{n+j}<E_r.
$$

The final inequality holds by membership of **both** starts in the safe interval. There is no extrapolation from the first start by a base-dependent number of slots. Both phases use prefixes. Thus the common block is independent of the history and carries multiplier $hb^n(1-b^j)$ on every slot. A different fresh block contributes one expectation over its whole permutation, with multipliers $h(b^n-b^{n+j}),-hb^{n+j},0$ on successive pieces, times the slot weights. Its modulus is at most one, even with empty pieces. Splitting that expectation into independent slot expectations would be invalid.

Fix the restriction before conditioning. For a mode of multiplicity f, retain its labels and one exception, s = f+1. Each outside injection has s! extensions. Conditional on it, the exception visits each remaining slot with multiplicity (s−1)!. Remove the unit factor in modulus and **average back over injections** before Cauchy–Schwarz on the uniform s-subset. The inclusion probabilities s/w and s(s−1)/(w(w−1)) give (2.1). The six-slot sign example has worst squared fiber modulus 1 and averaged value 1/5. It tests the abstract sampling step at d = 1, with no claim that these signs realize the arithmetic slots or that the maximum over d vanishes (d = 2 gives 1).

The variance coefficient $(w-s)/(s(w-1))$ decreases with s. Taking $f=\lceil w/(2H+1)\rceil$ gives (2.2), and relaxing the ceiling gives (2.3), with equality exactly at divisibility. Conjugation handles either sign of h and d. For one exceptional label, s = w and the **actual** loss is zero. In §0 and §2.3 distinguish this from $\gamma_{w,H}$, which is 1/5 even for a singleton pattern at w = 6, H = 1. Sharpness here concerns the sampling coefficient. For complementary indicators the truncated product gives the truncated all-ones sum, with the background counted twice if present. Only the full unshifted sums add to ln 2.

## C1(a) · Counterexamples and minimal repair

The first invalid inference in Prop. 2.2(1) turns bounds on the possible offset of the block into a particular alignment. Write $D=l_{n+j}-l_n$ and $a=\min J_n-l_n$. The block offsets are $[a,a+2w-2]$ on odd slots. Inclusion fails exactly when D > a. In base 2, for **every** alignment and all sufficiently large K,

$$
D<(\log_3 2)(K-1)+2<2\lfloor K/3\rfloor-1\le a+2w-2.
$$

So a wholly below-cut block is eventually impossible, even when a = 1. Nor is straddling automatic. The following exact floors use r = 480 and j = K−1, numbering complete chunks from the first safe start, with n the first start of the indicated chunk.

| b | K | chunk | a | last offset | D |
| --- | --- | --- | --- | --- | --- |
| 2 | 120 | 0 | 79 | 157 | 74 |
| 2 | 120 | 1 | 3 | 81 | 74 |
| 3 | 120 | 1 | 39 | 117 | 118 |
| 10 | 24 | 0 | 15 | 29 | 48 |
| 27 | 4 | 0 | 1 | 1 | 8 |

For a uniform existential proof in base 2, the first safe p has $l_p=N+1$ since the even cut skips no even value. In chunk 1 take $n=p+K$. Put $A=B_{p+K}-B_p=\alpha K+O(1)$. Eventually $0<A<2w-1$, so $a=2w-1-A$. Then $D=\alpha K+O(1)>a$ and the block straddles. For all b ≥ 3 already $D\ge K-2>2w-1$ for large K, including bases 4 through 9. These chunks exist eventually for each fixed base. In base 3 an aligned start suffices for a wholly below-cut example, and the table gives one without requiring exact alignment.

Complete separation requires D > 2K. For b ≤ 9 and j < K it is impossible. Restrict the §0 example to b > 9. The stated sufficient inequality $\alpha(K-1)>2K+2$ starts at **43** for b = 10 and **6** for b = 27, by comparing $b^{K-1}$ with $3^{2K+2}$. At the claimed 24 and 4 the table gives equality D = 2K, which fails the strict test. All these corrections leave (2.7) unchanged.

## C2 · From a single frequency to every prefix

I reconstructed [LS-28 §3, (1)](../../notes/phase81/Selector/README.md) for the required uniformity. The selected block is an interval in the reversed odd-slot index. With $D_0=|hd(1-b^j)|$, the denominator error is $O(D_0(r+2K+2)9^K/(wN))$. Integral orthogonality gives at most K per period for the squared fixed-interval sum. On the residue mesh the region $|A\ln3-1/v|<K^{-1/2}$ has length at most $18K^{-1/2}$, costing $O(K^{3/2})$. Substitution elsewhere costs the same or less, with the $O(|A|)$ pieces canceled by the inverse derivative for large slopes. Resets cost $O(K^2)$ each in variation. The mesh step times $1+|A|$ is $O_b(N^{-1/2})$, giving normalized quadrature error $O_b(D_0 K9^K/\sqrt N)$. Rounding both endpoints costs $O(1/J+1/K)$ after division by w. Cauchy–Schwarz over at most $(J+1)^2$ intervals costs a factor J+1. Thus $J=\lceil K^{1/8}\rceil$ gives $O_b(NK^{-1/8})$ per frequency whenever $D_0 9^K\le\sqrt N$. This is a paper estimate.

* The sufficient onset is exactly $r\ge(4+2\log_3 b)K+2\log_3(2H|h|)$, eventual for fixed parameters. Each earlier start occurs at most once for each lag. Sum the fixed 2H choices and K−1 lags separately, then multiply by $2/K^2$. With K diagonal terms per chunk and sampling cost $O_H(K^{-1/2})$ per normalized second moment this gives $\sum V_P\ll_{b,H}(N/K)K^{-1/8}$ and $\sum\sqrt{V_P}\ll_{b,H}(N/K)K^{-1/16}$.
* Put $x=(p+K-1)\alpha$. Since $4K\alpha>2K$, the floor defining B increases by at least 2K at $x+8K\alpha$. Thus B advances at least 4K, exceeding the required 3K. [windowBase_cut_nesting](../../NormalityChecker/Phase80SelectorWindow.lean#L442) gives precisely the cut inequality there. The next first start adds one more step to reach p+9K. This works for K ≥ 1, b = 2, b = 1000 and every intermediate or larger base. The previous modulus is measurable at its last upper cut.
* The chord on [0,1] and backward iteration use deterministic bounds, with no independence assumption between chunks. At $\lambda=\ln K/32$ the positive error becomes $O_{b,H}((N/K)K^{-1/32})$. Splitting the threshold nine ways gives 288. The finite integer restrictions cost at most $w\ln(2H+1)=o_H(\ln N)$, so (S′) makes the bound summable. In the hypothetical thin comparison in Step 3, replace “entropy $\asymp N/L$” by “at least of order $N/L$”, since the birth argument gives only a lower bound.
* Nonnegativity lets one charge all complete moduli once. Euclidean division leaves one fragment of at most K−1 terms even inside the final incomplete chunk. The net and tail errors per start are $O_h(3^{-N})$ and $O_{h,H}(3^{-K})$. Dropped starts cost $O(r+K+w)$ per shell. The geometric shell sum is at most $3\alpha M/2$ in units of shell weight. Intersect countably before post-selection. Fixed trigonometric approximations give uniform word frequencies within strata. For disjoint nonempty unions with a spare label every nonzero integer character pads to a nonconstant pattern. This is exactly the multidimensional Weyl input recorded in LS-29 §7.1 (also follows by approximating box indicators by products of one-dimensional bounds). Neither repeated coordinates nor the exhaustive diagonal are gained.

## C3 · Fixed images and scope of the floors

Internal net counts need care. At radius ε, $\{-\varepsilon,\varepsilon\}$ needs two internal centers, but adjoining 0 reduces the count to one. In §1.1 the reverse comparison follows by replacing center 0 by at most two points of C, one on each side within ε. In Lemma 4.0 use the separated family of [Phase 80 §§3.3 and 5.6](../../notes/phase80/Costs/README.md) directly inside the union. Vary bits started through $4N-O(\ln N)$ with the cited separation cutoff. The first differing odd m gives a gap at least $7a_m/8>2\cdot3^{-4N}$ even for external centers. Missing marks cost $O(L^2)$ slots and groups cover at most L(4N) slots through that cutoff. The upper covers count starts through 4N, with at most $(4N+1)/(2(L(4N)-1))+O(\ln N+L(4N))$ starts for either rule. Combining covers costs at most ln 3 above the larger log count. This proves (4.1) with the same leading constant for all three cases without assuming monotonicity of internal covering numbers.

For $t=L(N)$ and $f=t\ln t/\psi(t)$ as in Theorem 4.1, $\ln K\sim\ln t$ and the (S′) ratio is $(2\ln2+o(1))/\psi(t)$. Monotonicity of both f and ψ bounds the adjacent f-ratio by $t\ln t/((t-1)\ln(t-1))$. At the cutoff split in §4.1 use $3^{\lfloor r/2\rfloor+1}\ge\sqrt{3^{r+1}}$ (equality for odd r) and take r sufficiently large. All late widths through X are then asymptotic to $f(L(X))/3$. Counting actual slots through X costs at most $X/2+O(1)$ slots divided by the minimum late width, plus $O(\sqrt X+r)$ for early shells and partial blocks. The previous shell alone gives $X/(9w_{r-1})-1$ for fixed i eventually. This verifies the 3/2 upper and 1/3 lower coefficients, with no simultaneous positive lower bound. Labels $i\ge w_r$ have zero count for r ≥ 1, and only label 0 occurs below 3. Thus $\inf_i d_{D_i}(X)=0$ at every finite cutoff.

**Restriction required.** Theorem 4.1(2) gives order $X\psi(L)/(L\ln L)$, which is $o(X/L)$ **iff** $\psi(t)=o(\ln t)$ within this family. With ψ(t) = ln t all printed hypotheses hold, K = t eventually and every fixed class has order X/L. Keep (4.3), correct the §0 summary and qualify the §4.4 table. The power family has $\psi=(\ln t)^{1-\theta}$ and passes for every fixed 0 < θ < 1.

At $K\sim c\,t\ln t$ the ratio tends to $2c\ln2$ and the bound's exponent divided by N/t tends to $2\ln2-\varepsilon/(288c)$. Positive drift for $0<\varepsilon<576c\ln2$ concerns this bound alone. Conversely $K/\ln K=o(t)$ forces $K=o(t\ln t)$ by monotonicity of $x/\ln x$ above e and comparison with every fixed positive multiple of $t\ln t$. Apply the previous-shell lower count to get $\omega(X/(L\ln L))$.

On $C_\gamma$, (S) permits $K=\max(3,\lfloor r/4\rfloor)$ since entropy is of order $\sqrt N$. This gives $\Theta_i(X/\ln X)$, whereas (S′) forces $\omega(X/\ln X)$ on every background. To beat the former order, counting full blocks through the end of shell r forces $w_r/r\to\infty$. Two overstatements in Prop. 4.3(2) need repair.

1. In LS-28 (1) take $K=\lfloor r/4\rfloor+1$ and fixed nonzero frequency. Then $9^K/\sqrt N\le9$, so even with $J=\lceil K^{1/8}\rceil$ both error terms vanish although the literal cap fails. State the cap as a sufficient hypothesis of the quoted bound. Superlinear K does defeat these error estimates, and (3.3) itself excludes it.
2. At K = r one always has $u_n\le x_n<3N$. The quantity $3N-r+K$ is a strict upper bound. For fixed b the last observation has $x_n\ge3N-\alpha$ and $u_n>3N-\alpha-r-2+K$. Hence $K-r>\alpha+2$ suffices for crossing there. Such starts are dropped by the safe rule. Crossing alone proves no impossibility.

In §4.4 the LS-23 lower bound also applies to **each** class of a partition serving all signed patterns on $C_\gamma$. Take $c=-\mathbf1_{\{i\}}$ and apply [Theorem 3.4](../../notes/phase79/Selection/README.md#36-the-cost-of-any-selector-that-works) to $y-U(D_i)$. “Infinite classes only” understates this consequence. Neither Q79 on the grouped images nor the all-thin partition problem is settled.

## C4 and the nonlinear interface

On Hail I extracted the fenced declarations, prepended the two specified imports and disabled autoImplicit. I appended placeholder proofs only in memory and passed the result to Lean 4.36.0 via `lean --stdin` with the existing phase81-hail build and package libraries on LEAN_PATH. Both imported module source hashes matched the reviewed blobs. A first harness pass also attached a placeholder to the open command and exited 1. After correcting the extraction, exit 0 with nine expected placeholder warnings. I inspected the printed fiber sum and real loss types. This checks elaboration only. The two fiber counts include the empty and full cases, the phase sum requires membership of the exceptional label and has multiplicity (s−1)!, and the signed common-slot formula uses only upper cuts. The loss inequality remains true even when f ≥ w, since its left side is then negative. The lag sum includes K = 0,1. Nesting and prefix division require positive K. The chord has no K parameter, contrary to the §5 introduction.

In §6.1 replace “depends” by “can depend”. A constant polynomial already defeats the categorical conclusion. For a genuine obstruction take a scalar singleton and the identity polynomial at a straddling cut. Its exceptional slot can fall on either side, changing the intercept. In §6.2 the **exponentials** of the scaled intercepts are the unit phases. Conditioning on all other blocks leaves the complete common increment independent and removes both intercepts from the inner average. Both the increment and the remaining displacement from R are $O_{d,H}(3^{-N})$ by absolute tails, while $b^n\|\Delta\|\ll_{d,H}9^K$. Multiplying the Hessian estimate by the later scale costs $O_{P,d,H}(3^{-N}b^j9^K)$, with a further fixed factor depending on h in the phase error.

For each deterministic restriction, iterate on the shell-history atoms passing the frozen η/2 test. The true η test implies that frozen test eventually by the tail bound. Never condition on the future test. One witness differs from the modal column in projection by at least η/4. For every retained difference, $|\xi|\ge\eta/4$ and $|\xi|9^K\le C_{P,d,H,h} b^K9^K\le\sqrt N$ eventually. The slope is constant **across the shell on each atom**. The individual variance bounds can differ by chunk. Sum for each lag and difference before the supremum over real frequencies. Under the stated growing-range premise the diagonal, sampling and Taylor costs give the claimed exponent $\min(\kappa/2,1/4)$ after Cauchy–Schwarz. The proposed λ and fixed-dimensional restriction charge work. This remains conditional on that premise and the regular-stratum passage. Compact-range qualitative cancellation alone gives no such lag estimate.

## Hail receipt and finite scope

On 2026-12-21 at 08:51:45 UTC I streamed a Git archive of the three committed blobs from the reviewed SHA via `ssh -o BatchMode=yes hail` into a private `mktemp -d /tmp/p82cr.XXXXXXXX` directory with umask 077. Hail reported Linux 7.0.0-43-generic x86_64 and Python 3.14.4. Tar warned about a roughly six-second archive clock skew. Before and after hashes agreed. No WSL or shared timing directory was used. The exit trap removed the files and verified the private directory was gone.

~~~sh
python3 -I -B checker.py >plain 2>plain.err
python3 -I -B -O checker.py >opt 2>opt.err
cmp plain expected_output.txt
cmp opt expected_output.txt
cmp plain opt
~~~

All five commands exited 0. Wall times were 1.629 s and 1.698 s. Both runs reported 399 checks, zero failures, empty stderr, 28 lines and 2,314 bytes. No bytecode cache was created.

| Blob | SHA-256 |
| --- | --- |
| checker.py | `5f1dfe20a209d65329b5e8b66c872375768d46c3c5118b9065fc573997e0a0fa` |
| inputs.json | `e6a770185c05f2d9bbf864988d17093f7c60557072d5a8df215c55fad8ecb2ec` |
| expected_output.txt, plain and opt | `e967188ceb443d4d9ecc9619e487421ce994531016b86c44c37952af04cdc923` |

The [checker](../../notes/phase82/Costs/checker.py) has no asserts, float literals or float calls. The integer and Fraction paths cover 1,785 sampling pairs, 3 × 125 × 6 history cases, 620 width-four nonconstant patterns, the six-slot control and 30 formal atoms with 25 × 36 ordered terms each. The Gaussian units and formal cut layouts are algebra fixtures. The 399 counter counts successful require calls, including unconditional markers. It is not a population count.

* B enumerates 177,204 full-shell pairs and 31,050 interior-slice pairs. The latter are ten consecutive chunks starting near the midpoint, without a test of alignment to the global first chunk. Lines 650–656 sample at most seven prefix lengths per list and check quotient/remainder arithmetic only. Describe these as boundary tests. C checks 90 onsets and three cap witnesses. Lines 879–883 compare the drift with a chosen entropy proxy plus restriction cost, omitting the unknown moment-error constant in (3.6).
* D may use all odds because $4\cdot3^{160}<2^{256}$, below the first possible mark. D.2 evaluates analytic envelopes, with the common upper bound justified by the grouping proof. D.3 computes the leading proxy $2\ln(2)K/(t\ln K)$, excluding finite entropy corrections. The ψ example begins at 16, the LS-29 width comparison is at 600, and D.4 samples the square-root schedule at 49, 100, 225 and 400 only.
* The claim of uniformly outward operations needs qualification. B.2 lines 778–785 use FLOOR for both endpoints. Here integer thresholds are exactly representable and the positive affine floor test preserves them. For clarity evaluate the upper expression upward before taking its integer floor. In D.3 lines 1069, 1099 and 1143 a denominator is multiplied under the rounding direction intended for the quotient. Line 1153 rounds a subtrahend down for a lower bound. Use opposite rounding for positive denominators and subtrahends or convert padded endpoints to exact fractions. Compare the later upper endpoint to the earlier **lower** endpoint for a certified decrease.
* I independently recomputed B.2 and D.3 on Hail via `python3 -I -B -` using 320-digit logarithms widened by $10^{-310}$, rational operations thereafter, integer power comparisons for root floors and a 20-pad allowance for the nested logarithm. All B.2 categories matched. The three power schedules and ψ gave widths 954, 1517, 2413, 2068 and upper proxies 0.3213, 0.4786, 0.7159, 0.6259 at 600. All tested floors and monotonicity checks passed. The endpoint lower proxy 1.0745 and drift coefficient lower bound 1.0390 also survived. No printed numerical correction was found.

The requested repairs concern the scope of claims and the evidence descriptions. No change to the linear partition law, chunk length or concentration exponent is needed.
