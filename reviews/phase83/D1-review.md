# Phase 83 D1 · Independent referee report and comparison

## Summary

**B0(5)(ii) under (S) — ACCEPT WITH MINOR REVISIONS. G recommendation — APPENDIX.** The simultaneous extension to $F(C)$ survives. The first false quantitative claim is in the separate finite illustration in §8. Its checker compares the entropy cost with half the available exponent and prints a claim about the whole exponent. **REVISE that illustration and fixture before citing them.** The proof of summability never uses those numbers.

Reviewed clean HEAD `8d0307edfdebe6fc313efb21c55522fc4ee02176`, tree `9a897a703ebbb163fbfa1ff3249c0d659951222d`, verified before editing. I read the [dispatch](../../docs/phase83-dispatch.md) (§D and independent review), [D1](../../notes/phase83/Parameters/README.md) §§0–11, [checker](../../notes/phase83/Parameters/checker.py), [fixture](../../notes/phase83/Parameters/expected_output.txt), [Nonlinear](../../notes/phase82/Nonlinear/README.md), [B-review](../phase82/B-review.md) and [ABC combined review](../phase82/ABC-combined-review.md). Line numbers below refer to this HEAD. The builder reports exposure to the §7 heading and the preamble announcing a net argument, with no §7 body or prior reviews. The original reconstruction `fb6cab5cd7f7d53b65c4df9182a1771d4f7f546a` and integrated `b3fe796f` have identical Parameters subtrees. The subsequent D1 diff adds the §10 receipt only.

This is a comparison review with the prior work available. I performed the mathematical, adversarial, notation, exposition and claim checks myself in this single report, with no child reviewers. The builder's reading history is self-reported. **Cross-model review is not independent human peer review.** The theorem is a **Paper proof**. The replay is a **Finite certificate** limited to the predicates actually evaluated.

| D1 claim | Verdict | Scope or repair |
|---|---|---|
| §2 finite templates and §4 reciprocal bounds | ACCEPT | All specialization denominators are absorbed into one regularized observable. |
| §3 B1′, Steps 1–6 and (5.2′) | ACCEPT | Fixed integral tests, rational thresholds and one law. The centered variables use deterministic indices. |
| §1(a), §5 independence and label corollaries | ACCEPT | Only relations vanishing identically on the affine space survive. Qualify the opening summary accordingly. |
| §1(b), §6 polynomials and translations | ACCEPT | Nonconstant restriction, all $y\in C_0$ and all post-selected bounded integer columns. |
| §1(c), §6 rational functions | ACCEPT | Denominator nonzero as a polynomial on $A$, quotient nonconstant there. Take the absolute value of the derivative when choosing $\eta$. |
| §1(d), §6 joint laws | ACCEPT WITH MINOR REVISIONS | State the integer-combination condition explicitly for rational lists too. |
| §7.1 fixed Lipschitz image and field avoidance | ACCEPT WITH MINOR REVISIONS | Retain width growth and enough full blocks in addition to the entropy estimate. |
| §7.2 dimension-zero obstruction | ACCEPT WITH MINOR REVISIONS | Retain the structural schedule hypotheses. The counterexample rules out the unrestricted replacement by dimension alone. |
| §8 test counts and uniformity | ACCEPT WITH MINOR REVISIONS | Upper counts and fixed-stratum convergence. Distinguish loss of a bound from failure of convergence. |
| §8 positive-exponent thresholds, checker C.2–C.4 and corresponding output | REVISE | The stated sign is false at each reported lower endpoint. |
| §§9–10 reproducibility | ACCEPT | Both committed blobs replay exactly. Check 0.2 alone cannot detect CRLF. |

## Main mathematical concerns

I found no outstanding gap in the extension under (S). The following reconstruction specifies where the quantifiers enter.

### Field and cutoff

Fix countable $F\ni\ell=\ln 2$, compact $C$, the internal nets of $C_0=C\cup\{0\}$ and one admissible schedule before sampling. Write $N=3^r$, $K=K_r$, $w=\max(1,\lfloor K/3\rfloor)$, $H_r$ for the log net size and $B=H\sqrt d$. The columns and $b,h$ are integral as in Nonlinear §1, with $b\ge2$, $h\ne0$. Arbitrary real columns would invalidate the restriction count.

The finite generated subfields form a directed union. In the image ring $F[c]$, each fraction representing a coefficient has an actual nonzero denominator, even if the entries of $c$ satisfy polynomial relations. With common products $\Delta_P,\Delta_Q$, the cleared pair is
$$
(\widehat P,\widehat Q)=(\widetilde P\Delta_Q,\widetilde Q\Delta_P),\qquad
\widehat Q(c,x)=\Delta_P(c)\Delta_Q(c)Q(x).
$$
For a polynomial use $(\widetilde P,\Delta_P)$. The equality of rational values is needed only at the chosen specialization where the denominator is nonzero. At other parameters, even a whole zero denominator slice, evaluate the global $\Phi=\widehat P g_{\rho/2}(\widehat Q)$. No factor $1/\Delta(s)$ is evaluated separately. For example $x/s$ at a nonzero parameter can use a net containing zero. Its regularized value at zero is finite. Agreement of value and gradient at the true point follows from $|\widehat Q(c,X)|\ge\rho>\rho/2$ and continuity. In §4 line 124, “It follows from (a) in §6” should point to **§5** for (a), then §6(c) for its application to the denominator.

For $a=\rho/2$, the profile $h(s)=3s-3s^3+s^5$ has jets $(\pm1,-1,\pm2)$ at $\pm1$. Two triple roots force uniqueness among quintics. This also excludes degree four. The cubic $2s-s^3$ gives second derivative $-6$ at 1. Independently of the Sturm code, $h'=3-9u+5u^2$ for $u=s^2\in[0,1]$ ranges from $-21/20$ to $3$. On $[0,1]$ the maximum of $h\ge0$ occurs at $u=(9-\sqrt{21})/10$ between $441/1000$ and $442/1000$. There
$$
h^2=u(12/5-6u/5)^2\le(442/1000)(1871/1000)^2<25/16.
$$
Also $h(2/3)=302/243>1$. The extrema of $h''=-18s+20s^3$ occur at endpoints or $s^2=3/10$, giving magnitude at most $12\sqrt{3/10}<7$. Parity, the outer reciprocal and the chain rule give $5/(4a),3/a^2,7/a^3$. These are valid bounds. The argument needs bounded Lipschitz variation of the relevant first derivatives. Global $C^2$ is sufficient. The cubic fails the stated matching requirement, which alone does not prove $C^2$ necessary for every proof.

### A single shell and a single event

1. **Truncation.** Use Nonlinear §§1–2. The odd tail beyond $t$ is bounded by $3^{-t}/(t+1)$ by summing over all integers. Set $R=X_{N-1}$, $L_n=X_{l_n}$ and $D=X_{u_n}-L_n$. Then $\|L_n-R\|+\|D\|\le3B3^{-N}/N$, $b^n\|D\|\le9B9^K$. Integrating the gradient along the segment gives error at most $T(\|L_n-R\|+\|D\|/2)\|D\|$ about the **exact** intercept $\Phi(s,L_n)$ and slope $\nabla_x\Phi(s,R)$. The scaled errors are at most $27TB^2 3^{-N}9^K/N$ and $9GB3^{-K}$ for linearization and upper truncation respectively. The box contains the whole segment for every completion. Whole permutations are exposed at their first slot, so the lower straddler is known. Since $2w-1\le K$, a fresh full block fits in the $K$ odds before $B_n$.
2. **Parameter and translation nets.** Write $d_r=3^{-4N}$. Nearest net points satisfy $\|c-c'\|_2\le\sqrt k\,d_r$, $|y-y'|\le d_r$, including the singleton empty product for $k=0$. Since $b^n<3^{3N}$, the scaled value shift is at most $L\sqrt k\,3^{-N}$, the translation costs $3^{-N}$, and the unscaled slope shift at $R$ is at most $L'\sqrt k\,d_r$. All bounds hold on the convex box, including segments leaving $C^k$. The true projection of magnitude at least $\eta$ loses at most $2B(T\|X-R\|+L'\sqrt k\,d_r)=o(1)$, hence retains $\eta/2$ eventually. Translation has zero spatial derivative.
3. **Means.** For each deterministic restriction and net pair, $g=\nabla_x\Phi(c',R)$ is fixed on a past atom for the entire shell. A modal column has multiplicity $f\ge w/(2H+1)^d$. One witness differs from it in projection by at least $\eta/4$. Expose the other labels and average back over the uniform remaining subset of size $s=f+1$ before bounding the modulus. Diagonal and off-diagonal inclusion probabilities $s/w,s(s-1)/(w(w-1))$ give the second moment $|\mu|^2+(w-s)(1-|\mu|^2)/(s(w-1))$, including $s=w$. Thus the loss beyond $|\mu|$ is at most $(2H+1)^{d/2}/\sqrt w$. Other fresh factors have modulus at most one. The at most $(4H+1)^d$ differences give fixed frequencies $|h|\eta/4\le|\xi|\le2|h|BG$. With $C_*=\max(1,2|h|BG)$ and $9^K\le\sqrt N$ eventually, Nonlinear §3 (2) applies to each **sum** over starts. Its mesh bound with $J=\lceil K^{1/8}\rceil$ costs $O(NK^{-1/8})$ per difference. There is no pointwise frequency supremum inside that sum. Together with the uniform Taylor error this gives $o(N)$ for the sum of absolute means.
4. **Concentration.** Monotone widths and the deterministic remainder put every required label below $w$, even after early oversized shells. Use the true truncated $Z_n$ and finite-completion mean $A_n$ on **all** pasts, without a gate. The difference has modulus at most 2. Since $B_{n+8K}-B_n\ge8K\log_3 b-2\ge3K$ eventually, the tower property centers each progression at its preceding upper field. A bad prefix forces a signed component above $\varepsilon N/(8\sqrt2 K)$ on one progression of length at most $N/K$. [Zhao, Theorem 9.2.8, PDF p. 4](https://ocw.mit.edu/courses/18-226-probabilistic-methods-in-combinatorics-fall-2022/mit18_226_f22_lec18-23.pdf#page=4) (**External input**, checked) gives denominator at most $8N/K$ in the real tail. Every nonempty progression prefix has a unique last observation across all residues. Thus no extra $8K$ factor is needed. The bound is
$$
4(4N+1)\exp\left((k+1)H_r+dw\log(2H+1)-\frac{\varepsilon^2N}{1024K}\right).
$$
   For fixed $k,d,H$, (S) and $Kw=O(r^2)$ absorb the positive costs including the log prefactor into $\varepsilon^2 N/(2048K)$ eventually. The remaining exponential is summable since $K\le r/4$. “Makes” in §8 line 170 means **at most** this many tests before taking the tail bound.
5. **Post-selection.** Finite bad events depend on finitely many permutations. Intersect their eventual complements over countably many templates, strata, integer bases and frequencies, and positive rational tolerances. Now substitute the realized restriction and one net pair per shell in the simultaneous inequalities. The selected pair itself need never be past-measurable. In particular the measurability in Step 3 of D1 is for each fixed index before substitution. The full phase equals its difference from the net truncation plus $(Z_n-A_n)+A_n$ there. This costs at most $2\pi|h|((1+L\sqrt k)3^{-N}+9GB3^{-K})$ per retained start for the first difference. Add the $O_b(r+K+w+1)$ omissions, $\varepsilon N$ and $o(N)$ for every prefix. The scales up to $\alpha M$ sum to at most $3\alpha M/2$, $\alpha=\log_3 b$. Vary rational $\varepsilon$ with the other indices fixed. No uncountable intersection or conditioning on a chosen $c$, $y$, column sequence or future gap occurs.

### Degree descent and consequences

If $\dim V=0$ the tuple is empty and no nonconstant restriction exists. Otherwise a nonsingular row minor gives a rational left inverse $B_0$ of the basis $U$. Since $p=\ell v_0\in F^d$, a hypothetical least-degree nonzero relation $Q(t)=0$ over $F(C)$ lifts after clearing to
$$
P_*(s,x)=\widetilde Q(s,B_0(x-p))\in F[s,x].
$$
Minimality is over specialized nonzero polynomials, so characteristic zero gives some $\partial_j Q(t)\ne0$. The direction $Ue_j=v_i-v_0$ gives derivative $\Delta(c)\partial_j Q(t)\ne0$ by $B_0U=I$. B1′ already covers this template with denominator 1, $\rho=1$, a positive rational threshold below the modulus, and $(y,b,h)=(0,2,1)$. Its average is identically 1, a contradiction. The argument neither assumes A3 nor requires choosing a measurable minimal relation.

Independence now prevents vanishing of a nonzero restricted denominator or polynomial partial. For a rational restriction, a zero derivative of a reduced nonzero fraction in one variable forces each factor to divide its derivative. Degree and characteristic zero remove that variable. Removing all would contradict nonconstancy. Thus some tangent numerator survives at $t$. Choose $\rho$ below the absolute cleared denominator and $\eta$ below the **modulus** of the tangent derivative. The cutoff agrees on a neighborhood. Constants from $F(C)$ can be absorbed in the numerator, so $C_0+F(C)$ translations cost no new schedule. A spare zero column makes each finite list of distinct label indicators full rank, giving the stated avoidance corollaries, including ratios. The $x_1-sx_2$ test can use the first coordinate against a spare zero even at $s=-1$.

For rational lists the product denominator is nonzero in the affine polynomial ring. Apply the scalar argument at $y=0,h=1$ to **every nonzero integer combination**. This is exactly [Kuipers–Niederreiter, Ch. 1, Theorem 6.2, p. 48](https://math.rice.edu/~michael/teaching/426_Spr14/Kuipers_Nied_UD.pdf#page=64) (**External input**, checked). The individual test alone admits $(x,x)$, killed by $(1,-1)$. D1 line 42 should repeat the list condition. The scalar Fourier conclusion matches [normal_of_fourier](../../NormalityChecker/Correlations.lean#L113). I checked the statement interfaces of [frozen_taylor, projected_label_gap and hermite_boundary](../../NormalityChecker/Phase82Extensions.lean#L196) and [moving_lacunary_le](../../NormalityChecker/Phase82MovingWindow.lean#L832). They supply local estimates or identities. The parametric event, asymptotics and descent remain on paper. No Lean build was performed.

## Other mathematical concerns

### The finite exponent claim needs correction

**Moderate, confidence 1.00, refuted.** D1 §8 line 171 says “its exponent is certified **positive**” and [checker lines 328–359](../../notes/phase83/Parameters/checker.py#L328) print “union-bound exponent positive for k >= %d”. Set
$$
B_*=\frac{\varepsilon^2N}{2048K},\qquad
D=\log(4(4N+1))+dw\log(2H+1)+(k+1)H_r.
$$
The log of (5.2′)'s right side is $D-2B_*$. The test at `k_fail` establishes only $D>B_*$. Even including the prefactor the actual sign at each advertised endpoint is negative. I checked the following upper bounds on Hail with exact fractions for $\varepsilon=1/10$, $d=H=1$. With $\operatorname{bits}(n)$ the binary digit count, substitute
$$
D\le\frac7{10}\left(\operatorname{bits}(4(4N+1))+2w+(k+1)\lfloor\sqrt{4N}\rfloor\right).
$$

| $r$ | Reported first positive $k$ | Upper bound on $D-2B_*$ | Sufficient $k$ for positivity |
|---|---:|---:|---:|
| 40 | 1,233 | −5,848,951,443,640 | 2,467 |
| 60 | 48,566,560 | −13,599,216,418,699,856,024,617 | 97,133,120 |
| 80 | 2,150,855,104,141 | −35,563,152,457,584,713,802,447,107,112,246 | 4,301,710,208,282 |

The last column uses $\lfloor 2B_*/(0.69\lfloor\sqrt{4N-2}\rfloor)\rfloor$, ignoring the positive overhead. These are sufficient bounds only. The simplest repair is to label the existing failure threshold **loss of the half-exponent margin** in the checker, fixture and §8. Alternatively compare the lower estimate with $2B_*$ and adjust C.3 accordingly. The pass thresholds and the fixed-$k$ limit stand. A positive upper-bound exponent would still say nothing about a lower bound for actual failure probability.

### Entropy and the negative control

For §7.1, fix $\Sigma,R$ before sampling. Conditional on the complement of one shell, there are $w^{q_r}$ equiprobable position lists for label $i$ once $w>i$, $q_r=\lfloor N/w\rfloor$. At the first differing block with earlier slot $m$, the other slot costs at most $a_m/9$ and later adverse terms at most $a_m/8$. Separation is at least $55a_m/72>3a_{3N}/4$. The latter equals $3^{-3N}/(2N)$ and eventually exceeds $4\Lambda\sqrt k\,3^{-4N}$. A representative in each occupied product cell doubles its radius, so each image ball contains at most one value. This proves the bound $e^{kH_r}w^{-q_r}$ uniformly over outside permutations. Rational images on compact slices $|\Delta|\ge1/j$ are Lipschitz by the difference-of-fractions identity and bounded polynomial gradients. Countably many such slices suffice. There is no simultaneous assertion over arbitrary Lipschitz maps.

**Minor, confidence 1.00.** Line 154 says “The only part of (S) it uses is $K_rH_r=o(N)$.” Retain the structural width assumptions. Constant $K=3$ and $C=\{0\}$ give zero entropy but no randomness and $W_0=\ell$. Likewise “$w_r\ge2$ eventually” at line 158 alone would allow constant width 2, for which the separation already gives a positive lower bound on the covering exponent along these scales. Use nondecreasing $K\to\infty$ with $K\le r/4$ eventually, dropping just the entropy clause for §7.2. In particular $w\to\infty$ and $w=o(N)$.

Under those hypotheses the range $S_0$ is fixed by the **law**, independent of the draw. It is compact by uniform tail convergence on the compact product. Freezing through shell $r+1$ leaves slots from $9N$ onward, giving diameter below $3^{-4N}$. The log count is bounded by $\sum_{t\le r+1}3^t\log(w_t)/w_t=o(N)$ by splitting off finitely many early terms and using a geometric sum. Consecutive log resolutions differ by a factor of three, so the upper box dimension is zero at all scales. Conversely, fix all choices outside shell $r$. The separation above exceeds twice the net radius, so
$$
H_r(S_0)\ge q_r\log w,\qquad
K H_r(S_0)/N\ge(K/w-K/N)\log w\longrightarrow\infty.
$$
The indicator of label 0 gives $A=\mathbb R$. On every outcome $c=W_0\in S_0$ allows $x-c$, yielding zero. For $-S_0$ the translation $-W_0$ defeats the countable-field version already. This answers the unrestricted dimension-only question left in Nonlinear lines 473–481. One can specify the deterministic pair $(S_0,K)$ before drawing any permutations. **The entropy mismatch excludes it** even if the set is named first.

**Scope of necessity.** Relative entropy control is required for this union bound at every rational tolerance. Dimension zero alone cannot replace it in a theorem for arbitrary pairs. The exact condition is not necessary for each individual pair. To see this, fix a reference outcome and take $C'$ consisting of its $W_0$ and the values obtained by varying only one shell at a time, over all shells. These finite sets accumulate only at the reference value by the uniform tail estimate. Thus $C'$ is countable compact, contained in $S_0$, and still has the same shellwise packing lower bound. Yet $F(C')$ is countable. Apply Nonlinear §§1–6.1 with this fixed field and background $\{0\}$ on the same schedule, absorbing each $y\in C'_0$ into the constant term. This gives (a)–(d) for $C'$ although $KH_r(C')/N$ diverges. This observation concerns the simultaneous conclusions, without claiming the same uniform estimates over all templates.

## Exposition and organization

D1 line 7 says “every hostile relation $P(c,X)=0$” and calls $F(C)$ “the uncountable field”. Require $P(c,\cdot)|_A\not\equiv0$ and say **possibly uncountable**. Repeated coordinates and $P(s,x)=sx$ at $s=0$ illustrate the two degeneracies. The inherited integer conventions should be explicit in lines 37 and 62. For unbounded $H,h,b$, the scalar examples of [Partitions §5](../../notes/phase81/Partitions/README.md#L211) apply. For $k,\eta,\rho$ report only the uniformity proved. A growing union cost or a deteriorating derivative bound alone cannot prove failure for all families. The entropy cost may even be zero for $C=\{0\}$.

## Claim and scope assessment

### Comparison with Phase 82, in source order

| Nonlinear §7 lines | D1 lines | Prior proof and what changes |
|---|---|---|
| 437–441 | 24–48 | Same fixed compact set and schedule. D1 separates (a)–(d) and assumes nonempty $C$. For empty $C$ take $k=0$ and $C_0=\{0\}$. |
| 443–451 | 50–58, 128–132, 140–142 | The current prior text already includes both repairs requested by B-review §2.2, padding with zero and the two denominator products. D1 uses the empty tuple directly and clears the minimal relation before lifting it. |
| 452–456 and §6.1 | 62–70, 112–124 | Same countable regularizations. B-review §2.1 already gives the quintic in $\rho$ coordinates. D1 supplies explicit mixed derivative control, the three numerical bounds and finite checks. |
| 458–459 | 81–84, 98–102 | Same product entropy with $j=k$. B-review §2.2 already spells out the full exponent. Neither proof changes the law or nets the slopes. |
| 460–465 | 86–106 | The earlier proof transfers centered variables. D1 keeps both centered term and mean at the net point, transfers the gap there, then compares the full phase directly. Both are valid. |
| 466–467 | 79–96 | The earlier proof estimates the mean at the actual parameter. D1 additionally pays the mixed-gradient error and estimates at the net parameter. Only a fixed frequency interval is needed. The eventual range qualification requested by B-review §1.3 is already in Nonlinear lines 157–159. |
| 468–471 | 102–108, 126–144 | Same simultaneous regular assertion followed by pathwise descent. D1's denominator-1 lift makes the noncircularity transparent. |
| 473–481 | 146–166 | The earlier proof warns about unrelated entropy and adaptive cancellation. B-review uses $[0,1]$. D1 adds a fixed dimension-zero range that fails, and a separate shell packing proof of avoidance. |

For the precise centered comparison, let $\delta_r=2\pi|h|(1+L\sqrt k)3^{-N}$. Uniformly over every completion, $|Z_n(y,c)-Z_n(y',c')|\le\delta_r$. Finite averaging gives the same bound for $A_n$, so the centered difference is at most $2\delta_r$. Translation rotates both terms by the same unit at each $n$, which may vary with $n$. This is why one cannot simply drop translation from the centered prefix sum. Phase 82 pays $2\delta_r$ and needs no net-point gap. D1 pays $\delta_r$ in the final comparison and separately proves the net-point gap. These are alternative valid proofs of the same step.

The [combined review §5](../phase82/ABC-combined-review.md#L244) held this out pending reconstruction. D1 supplies that missing argument under **(S)**. The reference in its §4 S8 to a lift over $F$ requires retaining the formal parameters, as above. Its discussion of (S′) involves different concentration and paired observations. This report makes no D1+D2 admission, no claim at the faster cost on Ψ, no effectivity or benchmark change, and no conclusion about normality of $\ell$.

### Independent Hail replay

I streamed raw `git show HEAD:notes/phase83/Parameters/checker.py` and the corresponding fixture blob via base64 over `ssh -o BatchMode=yes hail`. On 2026-12-21 at 19:02:42 UTC, Hail reported Linux 7.0.0-43-generic x86_64 and Python 3.14.4. I used `set -eu`, `umask 077` and `mktemp -d /tmp/p83_D1_rev.XXXXXX`. The EXIT trap removed the private directory and confirmed absence. No WSL or shared timing directory was used. Both input hashes matched before and after the runs.

| File | Bytes | SHA-256 |
|---|---:|---|
| checker.py | 20,355 | `5346c83d8b2e3851b57112bb674e53cf321a32e007ca262d1f00b11277542fa2` |
| expected_output.txt, plain, opt | 1,703 each | `d3a95d5d6f3b539882d1c2931f03edfef4475b53ba3e71b3716c35a39cccdfda` |

~~~sh
python3 -I -B checker.py >plain 2>err1
python3 -I -B -O checker.py >opt 2>err2
cmp plain opt
cmp plain expected_output.txt
cmp opt expected_output.txt
~~~

Both runs exited 0 (0.161 s and 0.224 s wall), both stderr files were empty, and all comparisons exited 0. Each output had 29 LF lines, 128 checks and 0 failures. I checked the raw blobs for absence of CR and a final LF. Check 0.2 reads in universal-newline text mode and would also pass CRLF. Use a binary read for that check.

I inspected §§0 and A–F. The integer-power log brackets, normalized Sturm tests, six-bit enumeration (2,016 pairs and 4,096 ordered pairs), shell sums (27 and 19,683), polynomial substitutions, 729 grid triples and finite window bounds are deterministic. I separately checked exact divisibility of the scaled weights at every slot for both enumerated shells on Hail. E.3–E.4 test two quotient derivative examples, not the general coefficient-clearing identity claimed at line 58. The proof above supplies it. D.7 prints **4.599** at $r=80$, so line 166 should copy that downward bound or justify 4.6 separately using $\log6=\log2+\log3>1.78$. The replay reproduces the erroneous C-section labels as well.

## Questions for the authors

None affecting the theorem under (S).

## Suggested revisions

1. Correct C.2–C.4, the fixture and §8 together, then replay both modes. Exclude the sign claims from G until repaired.
2. Specify nonzero restriction after specialization, integral tests and the joint rational character condition. Keep the structural hypotheses in §7 and the precise dimension-only obstruction.
3. Correct the §4 cross-reference, the scope of E.3–E.4 and the two finite reporting details above.

## Overall assessment

**APPENDIX** for B0(5)(ii) as a paper theorem under (S), subject to G's separate integration checks. The short centered argument from Nonlinear §7 plus D1's explicit cleared lift suffices. The fixed-set counterexample merits a remark. Keeping the main exposition on countable coefficients preserves focus. No substantive repair to the prior extension proof is needed. The finite threshold error is independent of that proof.
