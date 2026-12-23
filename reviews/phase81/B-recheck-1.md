# Phase 81 · Wave 3 · Package B recheck 1

**PASS** with two minor wording issues below. No major issue remains. I confirmed HEAD at `b52c7fc3140f2b102723f65fed1c53e32971dd3c` before editing. I checked [B](../../notes/phase81/Partitions/README.md), its [checker](../../notes/phase81/Partitions/checker.py) and [transcript](../../notes/phase81/Partitions/expected_output.txt) against the [Wave 2 review](B-review.md) and [A §3](../../notes/phase81/Selector/README.md#3-common-moving-block-lemma).

For each fixed compact background of upper box dimension zero and schedule (S), the combined **Paper proof** gives one probability-one event for all bounded nonconstant integer patterns and all prescribed background points, in every integer base. The uniform character limit fixes the base, frequency, bound and disagreement pair. The **Finite certificate** below checks examples only. The Lean targets remain open. Neither thinness nor normality of the constant diagonal follows. Cross-model review is not independent human peer review.

## Dispositions

| Repair | Verdict | Independent check |
|---|---|---|
| Thm 2.1(2),(5), H.1 | PASS | A full block gives all labels below the width. With no full block the ordered remainder gives exactly the first $3^t$ labels. Thus $i<\min(w_t,3^t)$ is exact for every outcome. Eventually $w_t\le t/4$, so blocks exist. Label 0 starts at 1. For positive labels take the first qualifying shell and the position assigned by its first bijection, or $3^t+2i$ when $q_t=0$. H.1 gets 1 at 5 and 3 only in shell 2, with 364 odd cutoffs per rule across three rules. |
| §§2.1–2.4 | PASS | Before $3N$ there are $(3N-1)/2$ odds. Charging every born label under thinness, losing at most $O_b(r+K+1)$ slots at the actual last cut and one binary choice for a pair, gives at least $(3\ln2/2-o(1))N/L(3N)$. The comparison uses $1536\ln2>1064$. The constants $36,18,2$ times $\ln3$ describe the split, direct and lower envelopes. The direct sum uses $12\sum_{j\ge0}3^{-j}=18$. The fixed image and earlier full-cylinder law are distinguished from a rebuilt image. |
| §3 and §8.2 | PASS | Both modal tie rules are permutation independent. An outside injection leaves $s!$ completions and each free subset comes from $(w-s)!$ injections. Collisions cannot occur. The proposed window target supplies one block only. |
| §4.1 and A §3 | PASS | The estimate transfers for every integer base under (S). See the calculation below. No stronger schedule or growing frequency range is needed. |
| §4(c) | PASS | The direct import requires a complete block in $W_n$. For base 3 and $K=3w$, odd offsets in $[w/2,w]$ occur on an asymptotic fraction $1/4$ away from the edges, since each offset occurs twice per cycle of $2w$ starts. The final slot is at most $B_n+3w-2$. On these starts $3^{n-m}/m\le9\,3^{-w/2}$, so the modulus tends to one. A wider rule needs its own estimate. |
| §5 and H.2 | PASS | From $r_0$ onward $3\le K\le r/4$ and $w>\max(u,v)$, hence $u_n<3N$ and both witnesses occur. Earlier failure events are empty and the fixed initial length costs one per observation. At $r=3$, starts 79 and 80 both give $(B_n,l_n,u_n)=(76,64,82)$, crossing 81. Two of six permutations put label 2 there. The jump schedule first satisfies all persistent conditions at 36. |
| §5 coupling and §6.2 | PASS | Freeze the schedule before subtracting the contribution of 1 and the first slot of each nonempty remainder. Freezing the first $w_r$ bits gives a net of size at most $2^{w_r}$ since the remaining weight is at most $9a_{3N}/8<3^{-3N}$. Adjacent logarithmic resolutions differ by a factor of three. |
| Prop. 7.2(3), H.3 | PASS | $L\ge1$ makes the tail proper and $\min_{i\ge L}\min D_i\ge m_*$ puts the whole tail under the odd geometric bound $9a_{m_*}/8$. In the displayed permutation label 2 starts at 9 and label 1 at 25. For $b=M=2$, $x$ lies between $a_9$ and $9a_9/8<1/2$. Thus the modulus is $\cos(\pi x)$ and its deficit is at least $2a_9^2>7(9a_{25}/4)$. Label 8 occurs before 25 and no larger one does, giving the first safe $L=9$. |
| §5 unrestricted uniformities | PASS | Late singletons give supremum one with symmetric witnesses $(0,L)$. Simultaneous approximation of the finite orbit gives a multiplier usable either as coefficient or frequency. For varying bases, denominator multiples handle rational $hW_u$. Otherwise every nonzero integer character of the positive powers has irrational leading coefficient, giving simultaneous returns near zero. Index zero costs at most $2/M$. Finite menus survive. Complement decay needs every fixed nonzero frequency. |
| §9 | PASS with clarification | LS-15 permits a density-one residual, LS-16 covers finite forms, LS-19 and LS-22 cover listed patterns and eventual constancy on the chosen subsequence, all for bases divisible by three. LS-25 covers 3 and its powers, LS-26 all bases. Compact upper-box-zero sets and countable lists are incomparable. |
| A.3, D.1, E.2 | PASS | 121 prefix/size cases from five vectors. Floor division gives width 2 at $r=28$. Of 33,295 retained visits with possible overlaps, 31,231 admit nesting tests. The widened $\ln r$ is converted to a fraction inside the precision-80 context alongside the prefactor log. The $10^{-70}$ margin dominates rounding at these magnitudes. A Python AST walk counted zero assert statements. |

## Transfer calculation and external inputs

The first slot coordinate $(l_n+1-N)/2$ rounds forward by at most $w-1$, leaving two blocks because $K\ge3w$. Eventually $u_n<3N-r+K\le3N-2s_r$. Hence B alone can keep only the extra case $l_n=N-1$. The half-open interval for $x-r$ has length two, giving at most $\lceil2/\log_3 b\rceil\le4$ extra terms of modulus at most one. On common starts choose B's block and set $h=k,d=1$ in A. The absolute sums differ by at most four per late shell.

In A the reversed slots give consecutive exponents. Linearization costs $O_k((r+2K+2)9^K/(wN))$. For a fixed interval the period energy is at most $K$. On the residue mesh the small logarithmic derivative region has length at most $18/\sqrt K$ by $g'\ge1/9$, hence costs at most $18K^{3/2}$. Substitution elsewhere costs $O(K^{3/2})$ or $O(K)$ for large slope after summing pieces. The mesh variation error is $O_{b,k}(K9^K/\sqrt N)$ per normalized mesh. Since $9^K\le\sqrt N$, the shell second moment is $O_{b,k}(NK^{3/2})$ independently of endpoints. Rounding both ends and applying Cauchy–Schwarz over at most $(J+1)^2$ intervals costs $O_{b,k}(1/J+1/K+(J+1)K^{-1/4})$ after normalization. Send $r$ to infinity before $J$, then sum over the fixed finite frequency list. This proves the required $o(N)$ absolute sum.

I checked [Kuipers–Niederreiter, Ch. 1 §6, Thm 6.2, Eq. (6.2), printed p. 48](https://math.rice.edu/~michael/teaching/426_Spr14/Kuipers_Nied_UD.pdf#page=64) for the nonzero integer vector tests and [Thm 3.2](https://math.rice.edu/~michael/teaching/426_Spr14/Kuipers_Nied_UD.pdf#page=43) for polynomial equidistribution. [Zhao, MIT 18.226, Fall 2022, Thm 9.2.8, PDF p. 4](https://ocw.mit.edu/courses/18-226-probabilistic-methods-in-combinatorics-fall-2022/mit18_226_f22_lec18-23.pdf#page=4) gives the one-sided real bound. Steps of size at most 2 and length at most $N/K$ give denominator at most $8N/K$, hence the stated exponent $-\varepsilon^2N/(1024K)$.

## Remaining minor wording issues

1. The last paragraph of §2.1 says every class meets every full block. For fixed $i$ this holds in shells with $w_t>i$, hence eventually. Theorem 2.1 already gives the correct condition and the lower bound uses only those shells.
2. In §9 explicitly qualify both LS-19 families as **nonconstant**, also inherited by LS-22. The [registry](../../docs/registry/LS.toml) makes this restriction explicit. The zero pattern at background zero would fail a literal unrestricted reading. Section 1 defines patterns as nonconstant, so this is a table readability issue.

## Hail replay receipt

At 2026-12-21 04:16:19 UTC on Hail, Python 3.14.4, I streamed the two reviewed Git blobs as base64 through `ssh -o BatchMode=yes hail`. Both had LF endings and zero CR bytes. With umask 077, `mktemp -d /tmp/p81b-recheck.XXXXXX` created `/tmp/p81b-recheck.9WH47e`. The shell installed `trap 'rm -rf "$D"' EXIT`. A separate SSH check confirmed the directory was absent afterward. No shared timing directory was used.

| LF file | Bytes | SHA-256 |
|---|---:|---|
| checker.py | 44,728 | `61ac92433be742c20bf04d51f2d5cf0ab03d38d203dcad58b1d9294d76be580b` |
| expected_output.txt and both stdout files | 5,568 each | `b424af498041a9a619959b502b41eb773d35e5a43c822723c0b5bd544a4f487d` |

| Command | Exit | Stderr bytes | cmp against expected |
|---|---:|---:|---:|
| `python3 -I -B checker.py` | 0 | 0 | 0 |
| `python3 -I -B -O checker.py` | 0 | 0 | 0 |

Direct `cmp plain opt` also exited 0. Each transcript has 69 lines, 114 checks and zero failures.
