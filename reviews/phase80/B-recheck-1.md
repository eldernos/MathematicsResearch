# Phase 80 · Wave 3 · Package B fresh recheck 1

**REVISE.** The claimed necessity of unbounded cost for the translated Cantor set is refuted. The three Ψ cost orders and the rapid-decay rates survive, but one asymptotic equivalence in their proof is false. The interface needs the integer frequency domain.

Reviewed clean HEAD `43ad1dced9bc70f1bc9345af572bf1efd3e62742` on 20 December 2026 in an isolated worktree. Independent AI recheck against [B-review](B-review.md). Cross-model review is not independent human peer review. Line references are to [Costs](../../notes/phase80/Costs/README.md) unless marked [Selector](../../notes/phase80/Selector/README.md). I used the classical inputs as checked in Wave 2 and audited the interface to A. Reverification of the external PDFs and A's moving-window proof is outside this recheck.

## Required corrections

1. **Line 232, comparison table.** Take the very $t$ and $P$ of line 91. Lemma 4.2 applied to the normal number $t$ already gives normality of every $t+p$ for $p\in P\subseteq\mathcal Z$. Thus $D=\varnothing$ serves the entire set in base three at cost zero. Even requiring nonemptiness, $D=\{3\}$ works by rational translation and meets the admissible budget. Replace “unbounded” and the best upper bound by zero under §5.1(i). The LS-12 construction remains sufficient. Also mark the A-route cell at line 231 inapplicable to the whole group, which contains all rationals and is unbounded. A requires compactness. The law-only floor still holds for every law of §3.6.
2. **Lines 208–222, Proposition 3.7.** S1 has $K^*=\lfloor\sqrt{L+1}\rfloor$, so $\ln K^*/\ln L\to1/2$, contradicting the asserted limit 1. Use comparability for S1 in both logarithm and $\varphi$ comparisons. S2 and S3 have limit 1. In (a) use $\varphi(\lfloor\log_3 X\rfloor)$ in the upper bound since $\varphi$ is defined only on integers. This is exactly $\varphi(s)$ in the proof. In (b) repeat the nonempty compact domain of §3.1 and A. For both parts the entropy estimate implies dimension zero by bracketing arbitrary precisions between consecutive scales whose exponents have ratio three.
3. **Line 353, Theorem A(2).** Write “every fixed $h\in\mathbb Z\setminus\{0\}$” as in Selector lines 14–15. An unrestricted simultaneous real-frequency reading fails even for $C=\{0\}$. On each infinite outcome take $h=-1/U(D)$, making every summand 1. The intended integer statement suffices for all applications.
4. **Local domain qualifications.** At line 141 specify the least **integer** $c\ge1$. For $X=4$ the strict inequality fails at 1 and holds at 2, with no least real solution. At line 176 the cap $K_s\le s/4$ is eventual (fails at $s=1$), and the squaring identity starts at $j=2$. At line 69 define the clipped value at $X=1$ explicitly as the checker does.

## Disposition and dependencies

| Wave 2 item | Verdict | Decisive check |
|---|---|---|
| B1.1, B1.2–4 and scope | PASS construction, REVISE table | Lines 56–69 minimize over positive integers. Monotonicity gives existence and the last selected exponent bounds the count even at a jump. Before the first choice both bounds are nonnegative. The stop is beyond the search cap. The classical series and multiplier −2 are unchanged. Line 91 correctly removes the blanket absence claim. See correction 1. |
| B2.1–2 | PASS with integer cutoff clarification | The rapid cover and strict packing use different rounded square roots. At $X=1$ the lower count is zero. The all-integer tail is bounded by $3^{-X}/(X+1)$ even for odd $X$. Testing $r+1,r+2$ gives $c_X=r+2$ for $X=4\cdot3^r$, $r\ge1$. The first differing birth gives strict separation by the $7/8$ gap. |
| B2.3 and §6.4 | PASS with eventual cap clarification | For eventual $q_s\ge1/s$, Chernoff errors are summable. Omitting or including the current shell bounds every real prefix on one event. Only density zero needs decay. The cumulative mean includes exactly the current $J$ odds. The irregular singleton example gives a divergent ratio along jump cutoffs, so the general local formula is withdrawn. |
| B2.4 | REVISE proof, rates PASS | See correction 2 and the rate check below. D.4 bounds are deterministic and require the initial cost and a late enough preceding shell. |
| B2.5 | PASS | The previous shell gives $d_D(X)>Xq_{s-1}/18$ eventually almost surely. The cap forces $sq_s\to\infty$. High entropy plus A's entropy relation forces $K_s=o(L(4\cdot3^s))$. Thus the general floors are $\omega(X/\ln X)$ and $\omega(X/L)$. Decreasing $\ln K/K$ strengthens these to $\gg X\ln\ln X/\ln X$ and $\omega(X\ln L/L)$ only for B's choice. The square-root logarithm examples beat the stronger orders. |
| B3.1 | PASS | Q79 restores $d_D\le L$ and excludes 1. Absolute convergence gives both decompositions. Oscillation ensures proper nonempty unions even with empty off-diagonal choice. Label 0 is available. Negation gives $-x-\Psi^{\rm full}(s)$ and prefix extension gives density only. This is necessary for that layout. The complement split uses the omitted nonzero pattern. |
| B3.2–3 | PASS | Marks contribute at most $L(L-1)/2$. Finite deletion eventually leaves uncapped ranges unchanged up to reindexing. Deleting 5 shifts the second endpoint to 7. Equal-offset thresholds can only increase, preserving strict displacement of equal-index endpoints. For $D^*=D\cap\mathrm{Res}$ every finite residual cylinder has positive mass. Closedness forces all projected all-ones differences into the enclosure. The $n/2-o(n)$ free bits give dimension at least $\ln2/(2\ln3)$. |
| B3.4 | PASS | For zero or one observed element the bound is immediate. Otherwise the preceding element left the group open, giving the size bound after adding one. The column allowance fits since $j(k)\ge k$. Coverage through the previous tower endpoint eventually removes caps. First hitting then gives fullness, excluding group zero. Two late groups exceed the later allowance. Finite changes preserve infinitely many intact groups in an infinite union. Finite witnesses remain. |
| B3.5 | PASS | Divide the odd count through $X'$ by the per-class allowance and discard at most one birth. Interlacing cannot defeat the tail gap. Density-one residual coverage and loss of at most $O(L^2)$ off-diagonal births preserve the order. Only the specified layouts get matching upper bounds. The cost consequence is almost sure and law-specific. |
| §6 | REVISE frequency domain | Selector A0, A1 and lines 430–449 match the internal closed nets, natural logs, entropy upper bounds, width and probability conditions, independent odd bits from 3, cumulative cost and all integer bases. Each fixed translate is a separate input. Section 6.3 correctly separates Paper proof via A for service from standalone count, entropy and partition proofs. See correction 3. |
| Checker | PASS | Finite certificate only. Details below. |

**Rate check.** For the linear capped width, half-shell and previous-shell widths are comparable to $\ln X$. Taking $\varphi(K)=(\ln K)^\theta$, $0<\theta\le1$, gives $\Theta(X(\ln\ln X)^\theta/\ln X)$ for $C_\gamma$. For Ψ the corresponding tower indices differ from $L=L(X)$ by at most one eventually. The widths have orders $\sqrt L$, $L/\ln L$, $L/(\ln L)^{1/4}$. All are $o(L)$ and satisfy A's entropy relation. The default tail infimum also has square-root order by the two-sided entropy bounds and monotonicity of the tower index. Substitution into the previous-shell lower bound and half-shell upper bound gives respectively $\Theta(X\ln L/\sqrt L)$, $\Theta(X(\ln L)^2/L)$ and $\Theta(X(\ln L)^{3/4}/L)$. These estimates use only comparability.

## Finite certificate and Hail receipt

I inspected [checker.py](../../notes/phase80/Costs/checker.py) and [expected_output.txt](../../notes/phase80/Costs/expected_output.txt). The AST walk rejects assert statements and parse failure. Explicit failures exit nonzero. A–C cover four identities, increments through 200 and generated increments, eight capped prefixes, integer cutoffs through 200000 and four periodic controls with both signs. Missing words concern the periodic part. D uses outward Decimal and rational brackets, including upper sum against lower envelope at all 261 indices. E.2 tests both endpoints for 21–160 and separately 20. E.3 uses $X/2$ and floor log at six cutoffs. E.4 certifies floors on both sides and samples four leading terms per schedule, with finite monotonicity checks through 300.

I independently recomputed starts from the four initial births and ceilings of the remaining odd counts divided by four then five. Integer comparisons with $0.693147180559<\ln2<0.693147180560$ give $3H_r/N>4/5$ throughout 1–160 and the interval $[0.277258,0.277259]$ throughout 21–160. At 20 the counts 1394715399 and 1394715401 put the ratio strictly in $(0.277259,0.277260)$.

F.1–2 cover 16 patterns and 32640 pairs. F.3 tests every observed group element and closure, including the final five odds from 399993 to 400001. Of 41640 groups, only indices 0 and 1 fail the late criterion, leaving 41638. Three groups cross boundaries. The pair test covers neighbours. F.4 checks 2500 equal-index comparisons excluding the partial tail. F.5 rechecks the exit inequality for 20–2000 and the strict numerical dimension constant. The infinite arguments are paper proofs.

I streamed the binary stdout of `git -c core.autocrlf=false archive 43ad1dced9bc70f1bc9345af572bf1efd3e62742 notes/phase80/Costs` directly to stdin of `ssh -o BatchMode=yes hail` via Python subprocesses. LF blobs, no seed, no persistent run directory or separate manifest. Remote commands were

```sh
set -eu
umask 077
T=$(mktemp -d /tmp/p80br1.XXXXXXXX)
trap 'rm -rf -- "$T"' EXIT
cd "$T"
tar xf -
cd notes/phase80/Costs
uname -srm
python3 -V
sha256sum checker.py expected_output.txt
time python3 -I -B checker.py >plain 2>err1
time python3 -I -B -O checker.py >opt 2>err2
cmp plain expected_output.txt
cmp opt expected_output.txt
cmp plain opt
wc -lc plain opt err1 err2
sha256sum checker.py expected_output.txt plain opt
cat plain
```

Linux 7.0.0-43-generic x86_64, Python 3.14.4. Plain and optimized runs exited 0 in 2.460 and 2.498 seconds. All three comparisons passed. Each output had 78 lines, 5861 bytes, 734 checks and zero failures. Both stderr files were empty. Input SHA-256 values were unchanged.

| Artifact | SHA-256 |
|---|---|
| checker.py | `cdbd602271dca7616e0d67477d2c7d3b4352bcfbc9cf1cdffe428dc4dbf2462d` |
| expected_output.txt, plain, opt | `50621e1151fd02137148b33ea2ba63362cc2faa5ef50bd810695c9954aed24e0` |

The remaining corrections concern the note. No checker change is required for them.
