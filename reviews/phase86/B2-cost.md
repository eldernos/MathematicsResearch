# Phase 86 · B · Independent B2–B3 cost challenge for Wide and WideFast

*Complexity review of `notes/phase86/Selection/Wide`. Reviewed HEAD `c322301126ba16509fbbe8bf44abfe3f0d421d71`, tree `dd8427d39be82b7b1c2baa2ad8171e493ac679fe`. Identical Wide subtree at `7f181586f2ccda2386e95fba9bdda1d7b1a36e02`, tree `93df39079e24f6c3eac00d7851b27864a51f7635`. Cross-model review is not independent human peer review. Finite computations establish finite facts only. No Lean claim is made. No benchmark status changes. Nothing here bears on the digits of the unpartitioned constants ln 2, ln 3, π, π² or ζ(3).*

[Dispatch B2–B3](../../docs/phase86-dispatch.md) · [Wide note](../../notes/phase86/Selection/Wide/README.md) · [Interface](../../notes/phase86/Selection/Wide/Interface.md) · [Checker](../../notes/phase86/Selection/Wide/checker.py) · [LS-44](../../notes/phase85/Efficient/README.md) · [LS-47](../../notes/phase85/Mixed/README.md) · [LS-50](../../notes/phase85/Common/README.md)

## 0. Verdict

**ACCEPT WITH REVISIONS.** Wide and WideFast are total deterministic selectors whose class counts meet the B2 targets, and whose cold bit time and workspace are polynomial in the **numerical** index *X*. The written §5 account supports the displayed exponents only after the schoolbook and incremental-history sentences in §8. The finite checker replay succeeds in both modes and certifies only the finite controls in §7 of the note.

| # | Claim | Verdict | Evidence |
| --- | --- | --- | --- |
| 1 | Wide blobs at `c3223011` and `7f181586` are identical | **Succeeds** | Same four blobs and the same subtree `415520ea`, §1 |
| 2 | Wide count $\Theta(X J_r/r)$, stronger than $O(X\log\log X/\log X)$ | **Succeeds** | Schedule reconstruction and sampled counts, §2 |
| 3 | WideFast count $\Theta(X/r)$ on the subclass (1) | **Succeeds** | Width $\lfloor r/96\rfloor$, §2 |
| 4 | Test count, local states and concentration slack together | **Succeeds** | $T'\le N^{\sigma+o(1)}$ and $T'r^6=o(N)$, §3 |
| 5 | Product recursion pays for growing periodic windows | **Succeeds** as a cost input | $(w+1)^{A_c}=N^{o(1)}$ states per block, §3 |
| 6 | Precision, truncation and grid $D$ stay polynomial-bit | **Succeeds** after naming the factorial denominator, §4 |
| 7 | Affected observations, prior history and slot scores | **Succeeds** | Cuts, formula (2), $12r^3$ starts, §5 |
| 8 | Cold time $X^{3+\sigma+o(1)}$, space $X^{1+o(1)}$, next slot $N^{2+\sigma+o(1)}$ | **Succeeds** after the §8 recount | Paper count, §6 |
| 9 | Fixed-expression evaluation $n^{3+\sigma+o(1)}$ | **Succeeds** for a fixed defined expression | Tail $16\cdot 2^{-h}$, §6 |
| 10 | Polynomial cost in the binary length of $X$ | **Not claimed, and not proved** | §6 |
| 11 | Comparison with LS-44/47/50 published counts and rates | **Succeeds** as a comparison of published statements | §7 |
| 12 | Old selectors also drop to $X^{3+o(1)}$ with unchanged labels | **Incomplete** until §8 repairs are copied there | §7 |
| 13 | Finite checker, ordinary and optimized modes, both pins | **Succeeds** | Hail replay, §9 |
| 14 | Checker implements a full Wide shell | **Fails**, and the note already says so | §9 |
| 15 | Linear width with unrestricted bounded rows | **Open for this argument** | Binding inequalities in §3 and §7 |

**First incomplete written step.** Section 5 converts a history scan of $O(NP_r)$ steps on $O(NP_r)$-bit operands into $O(N^2 P_r)$ bit work, and charges $O(N^2 P_r)$ bit work for turns, without stating schoolbook multiplication of two long integers and without stating that $Z_l$ and the window factors are updated incrementally. The exponent 3 is the right order when those two facts hold. A from-scratch rebuild of an $O(N^2)$-bit slot-product history at every affected start would raise the stage cost.

**Strongest defensible version.** The algorithms of Wide §§2 and 5, with the factorial recurrence, the product recursion and slot-by-slot scoring, compute one shared label $\lambda(m)$ in bit time polynomial in the numerical odd index $m$. Wide has class count $\Theta(X J_r/r)$ and the LS-47 deterministic scope. WideFast has class count $\Theta(X/r)$ on the subclass (1). Both give every-prefix estimates for their scored tests. There is no onset uniform over post-selected patterns, no practical runtime at the first wide stage, no polynomial bound in $\log X$, and no conclusion for a constant pattern or an unchanged total.

## 1. Sources and identity

`HEAD` of this review worktree is `c322301126ba16509fbbe8bf44abfe3f0d421d71`. The Wide directory tree is `415520ea31301d12e24172200c28532ad7339014` at both reviewed commits. The two commits have different parents (`e71f24ea` and `a266fd53`) and different full trees. Only the Wide source is identical. Dispatch `17e08383` is an ancestor of both.

| Path | Blob | LF SHA-256 |
| --- | --- | --- |
| `Interface.md` | `9e26bef8a618cbb983f54c8d9195992efd21f179` | `c45773d0acffbaeeb3f7dabe383f347b15ef07f8e89c366ddaa0357882627b54` |
| `README.md` | `5cf6f06c8cdc79ffce547a9883b7cd40e1b9347a` | `0ec719f6bcf1484e9d729606beb059f86721ba41de4734c91d9cf329cd955409` |
| `checker.py` | `45c71961c82086436fd56083c72082f3fecdeb02` | `96942be8ac86643c00269b9f8cd68e58b31a3e64e62cb5258f9d9866b3eec456` |
| `expected_output.txt` | `663b8b5c6856ce0debf0ff1e25b222b9a9cf76c4` | `d2847d3d0d28c2eb5bc210e3d204bfb6d8af71e5ca174a0e368656189bdb8053` |

The committed blobs are LF. The Windows working tree of the same files is CRLF, so a replay from that checkout changes byte counts. This review replayed the LF blobs.

## 2. Schedule, births and counts

Wide uses $N=3^r$, $J_r=\mathrm{bitlength}(\mathrm{bitlength}(r))$, $w=\max(1,\max_{1\le i\le r}\lfloor i/J_i\rfloor)$ and $K=3w$. WideFast uses $w=\max(1,\lfloor r/96\rfloor)$. Direct evaluation through $r=20000$ gives:

- Wide width 2 first at $r=4$; WideFast width 2 first at $r=192$;
- widths 1024 and 42 at $r=4096$;
- $J_{\lceil\sqrt r\rceil}\ge J_r-1$ on that range;
- the sandwich $r/(2J_r)\le w\le 2r/J_r$ for every $256\le r\le 20000$;
- $\sqrt r\le r/J_r$ on the same range.

These are finite checks of the schedule inequalities. They match the written onset and the checker's printed births.

Each label $i>0$ first appears when $w>i$. Charging the unfinished shell and splitting at $\lfloor r/2\rfloor$ gives the written upper bound

```math
1+r+\tfrac32\sqrt X+\frac{3X}{2w_{\lfloor r/2\rfloor+1}}.
```

An identity-stream simulation, whose counts are independent of the chosen permutations, stayed under that bound at $X\in\{80,242,728,2186,6560,19682,59048\}$. The previous full shell supplies the matching lower order for each fixed label. The same order bounds the supremum, because every label occurring in shell $r$ is less than $w_r$.

$J_r=\Theta(\log\log r)$. The first B2 target is $O(X\log\log X/\log X)=O(X\log r/r)$. Wide's count $\Theta(X J_r/r)$ is smaller by a factor of order $\log r/\log\log r$. The LS-44 width-tradeoff variant already has order $X(\log r)^2/r$. Wide is a different selector with a still smaller count. WideFast meets the second target $O(X/\log X)$ on subclass (1).

The first block of every shell is identity: every retained start has $l\ge N$, so $s_n$ already includes that block and formula (2) never changes a forecast while it is chosen. Both streams therefore differ from the cube-root selectors before stage 216.

## 3. Tests, completions, periodic windows and the binding count

Wide's syntactic family, before merging grid lengths, is at most

```math
(r-1)(r+1)(r^3+1)
\sum_{d=1}^c (r-1)^d\Bigl(2+r\sum_{p=1}^r p^d\Bigr) A_d^w,
```

with $c=\lfloor J_r^{1/3}\rfloor$, $H=2^c$ and $A_d=(2H+1)^d$. The factor $r$ in front of the residue sum is the range of $M$. The inequality $\log_2 A_c\le c(c+2)\le 3J_r^{2/3}$ held for every $2\le r\le 20000$. Combined with $w\le 2r/J_r$, this gives $w\log_2 A_c=o(r)$ and $T'=N^{o(1)}$ on Wide.

A conservative evaluation of that same upper bound produced:

| $r$ | $w$ | $\log_2 T'$ | $\log_2(T'/N)$ |
| --- | ---: | ---: | ---: |
| 32 | 10 | 67.22 | 16.50 |
| 64 | 21 | 101.76 | 0.32 |
| 128 | 42 | 159.52 | $-43.35$ |
| 256 | 64 | 219.60 | $-186.15$ |
| 1024 | 256 | 683.41 | $-939.59$ |
| 4096 | 1024 | 2484.65 | $-4007.35$ |

These are finite values of a syntactic majorant, not runtimes. The comparison $T'=o(N)$ is already visible at $r=128$ for this majorant.

WideFast enumerates histograms and accepted words under (1). Replacing $A_d^w$ by $\lfloor\sqrt r\rfloor(w+1)^{\lfloor\sqrt r\rfloor A_d}2^{16w}$ gives $T'\le N^{\rho+o(1)}$ with $\rho=\log_3(2)/6\approx 0.10515$. The same majorant had $\log_2 T'/\log_2 N$ equal to $0.688,0.609,0.560,0.507,0.460,0.405,0.383$ at $r=96,192,384,768,1536,3072,4096$. The ratio is still falling toward $\rho$. The $o(1)$ is not small at those stages.

The local recursion stores at most $(w+1)^{A_c}$ states per block. Since $A_c=r^{o(1)}$, that table is $N^{o(1)}$. Ordinary windows expose at most five blocks. Periodic windows with $M\le r$ expose at most $\lceil 9r/2\rceil$ blocks. Enumerating $(w!)^{\Theta(r)}$ joint completions would not stay polynomial. The product recursion is the step that pays for the growing periodic exponent. The nonlinear matrix $e((x+y)^2/4)$ has determinant 2, so a raw coupled phase need not factor. The checker records that obstruction.

At one slot, a change requires $m_0-L\le B<m_0+2L$. Wide has $L=MK\le 3r^2$ and $\alpha\ge 1/r$, hence at most $12r^3$ affected starts per pair. That numerical inequality held for every $2\le r<5000$. Each change has modulus at most $48r^3$. The potential therefore rises by at most $T'(48r^3)^2$ per slot. Grid prefixes of spacing $r^3$ make the interpolation term at most $10/r^2$ on the sampled stages $r\in\{4,16,64,256,1024,4096\}$; the normalized gap is asymptotic to $8/r^2$. The budget onset $J_r\ge 64^3$ forces $\mathrm{bitlength}(r)\ge 2^{262143}$ and is ineffective. The later effective version correctly treats that threshold as a budget device only.

**Binding inequalities.** For unrestricted words of a fixed large alphabet, $w\log A$ is not $o(r)$ at linear width, and $T'r^6=o(N)$ fails. Default (1) accepts only a vanishing fraction of words on $2^{17}$ letters. For a general periodic test, $q^{4MK}\le N$ cannot hold for arbitrarily large $M$ at fixed positive $K/r$. These are limits of this argument. They do not exclude other thin laws. The dispatch proposal $w\asymp r/\log r$ remains a viable intermediate schedule: $wd\log(2H+1)=o(r)$ and $\log(w!)=O(r)$ still hold, while growing $M$ still needs the recursion.

WideFastCode truncates each of the first $r$ programs after $2^{\lfloor\sqrt r\rfloor}$ steps and keeps only exact parses. The extra list bound $2^{16w+1+c}r(2r)^{2c+14}$ exceeded $2^{r/2}$ at $r=64$ and $r=256$, and fell below it at $r=1024$ and $r=4096$. The note claims the combined $2^{r/2}$ budget only at the later threshold, which is the correct quantifier.

## 4. Precision and truncation

The observation keeps the exact rational history through the lower cut and truncates only the endpoint vector. Absolute slot weights are at most $16\cdot 2^{-m}$ before column multipliers, so the box of radius $16H$ contains the partial sums. The cutoff

```math
16(1+G)r^{3N}2^{-h}\le 1/D
```

uses $r^{3N}$ because assigned radices on Wide may be as large as $r$, and $b^n<q^{3N}$. The decoder's first $r$ strings have length $O(\log r)$, so $G$ and the cutoff have polynomial bit length in $r$ and $h=O(N\log r+\mathrm{poly}(r))$.

$D$ is the least power of two at least $4096 r^3(1+3rK)$. On every sampled Wide stage through $r=4096$, $5(1+3L)/D<1$ with $L\le 3r^2$, so the product-error passage from $\exp(5(1+3L)/D)-1$ to $10(1+3L)/D$ is legitimate. Each grid factor uses the LS-47 rational angle rule at this $D$. The intercept includes the whole history through $l$. Replacing it by the shell-start value would cost a factor $b^n$.

The factorial recurrence stores a scalar series through $h$ over denominator $h!\,j^h$. That denominator has $O(h\log h)$ bits. The unreduced product of slot denominators through $h$ has order $h^2$ bits. At $N=59049$ those sizes are about $9.4\cdot 10^5$ bits against $1.7\cdot 10^9$ bits. The $O(NP_r)$-bit operand claim in §5 is the factorial representation. It is load-bearing for the exponent 3.

Checker `real_window` uses $B=N+1+2L$. For $q=b=3$ that value equals the true even centre at the printed starts $n=98$ and $n=110$. The printed lower cut 82 and the fresh-block counts 4 and 9 match the shell-4 geometry. Slot 83 is a lower straddler. These are local finite checks.

## 5. Affected observations, prior history and scores

The filtration discloses one slot at a time. A lower straddler is entirely known at $s_n$. A partial upper block is completed at $t_n$. Formula (2) changes a forecast only for $s_n<j\le t_n$. A partially disclosed lower straddler contributes nothing until that block is finished. Empty scores take the identity. No horizon enters a decision.

The intercept at $Z_l$ is prior history. Faster sources remain in the turns. The auxiliary average is the product of independent block completions, including unused upper slots and repeated columns. Scores are sums of squared forecast moduli, compared exactly, with the smallest unused label winning ties.

The artificial miniature in the checker compares 9690 node-observation increments with exhaustive leaf averages, including a constant row, equal disclosure counts, a partial top and repeated letters. Constant columns give identical leaf values and zero centered forecasts. That is the constant control required by the dispatch. The checker also requires a strict score distinction and a non-identity winner.

History cost is acceptable only if $Z_l$ is maintained as $n$ increases. $B$ is monotone on the shell, so the retained starts can be scanned in order and the intercept updated by the newly included slots. Window factors can likewise be formed along increasing odd indices. The written §5 text says that each trial has the needed lower history by (2), and that no recursive label calls are made. It does not spell out the incremental scan.

## 6. Bit time, space, streaming and the numerical index

Use schoolbook multiplication and long division. Write $P_r$ for a polynomial in $r$.

A stage stores $T'$ parent forecasts. There are at most $N(w+1)(1+12r^3)T'$ trial and update visits, apart from enumeration overhead already charged in $T'$. On Wide, $w=O(r)$ and $T'=N^{o(1)}$, so the visit count is $N^{1+o(1)}$. On WideFast the same count is $N^{1+\rho+o(1)}$.

One history scan through $O(NP_r)$ by the factorial recurrence uses small multipliers and $O(N^2 P_r^2)$ bit operations. One template evaluation on those rationals, one angle, and one unrounded product of $O(L)$ grid factors likewise cost $N^{2+o(1)}$ bit operations, because the operands have $O(NP_r)$ bits and the unrounded product has $O(L\log D)=O(r^2\log r)$ bits. Completions cost $N^{o(1)}$ further work after the factors exist. Charging $N^{2+o(1)}$ bit work per visit therefore gives stage time $N^{3+\sigma+o(1)}$.

Workspace is dominated by the earlier labels: $O(X\log w)=X^{1+o(1)}$ bits. Forecasts and tables are $N^{\sigma+o(1)}$. Summing geometric stage costs gives cold time $X^{3+\sigma+o(1)}$ through numerical index $X$. Streaming once through $X$ has the same total. One next slot in the current shell costs $N^{2+\sigma+o(1)}$ if the shell state is kept.

A single next label computed from a cold start still rebuilds earlier shells, so that query costs $X^{3+\sigma+o(1)}$. The binary length of $X$ is $\Theta(r)$. The displayed times are exponential in that length. No proof in the note gives a polynomial bound in $\log X$, and none is claimed.

For a fixed defined expression, exponential decay lets absolute precision $2^{-n}$ use leaves through $h=n+O(1)$. Computing those labels costs $n^{3+\sigma+o(1)}$ bit time. Interval arithmetic then doubles working precision until divisions exclude zero. There is no uniform lower bound for small divisors and no exact digit cost near a boundary.

The comparison table's published LS-44 and LS-50 costs $X^{7+o(1)}$ time and $X^{2+o(1)}$ space match the Phase 85 notes. LS-47 is recorded there as polynomial in the numerical index. Every-prefix guarantees and the published separated rates $O(K^{-1/8})$ and the fixed-$M$ periodic residual match those sources. The new ordinary rate $O(w^{-1/2})$ and the Wide periodic residual $O((1-1/p)^{\lfloor J_r/(24q)\rfloor}+J_r^2/\sqrt r)$ are paper claims of §4; this review checked the cost hypotheses $q^{4L}\le N$, $L\le r$ under (4), and $M=\lfloor J_r/(24q)\rfloor$, and did not re-prove the mesh estimate.

## 7. Comparison, old implementations and limits

The published counts remain $X/r^{1/3}$ for LS-44, LS-47 and LS-50, with the LS-44 variant at $X(\log r)^2/r$. Wide and WideFast improve the count by changing the schedule. The note's further claim that the old labels themselves admit $X^{3+o(1)}$ cold time is a new implementation count. It keeps each old phase rule, uses (2) at block boundaries, and quotes changed-start bounds $8K$, $4K^3$ and $9K$. Those three bounds match LS-44, LS-47 §6 and LS-50's $q\in\{2,3,5\}$ count. The completions $(w!)^8$ and $(w!)^{O(K)}$ remain $N^{o(1)}$ on the old schedules. The same schoolbook and incremental-history repairs are required before that speedup is accepted. Until then the reviewed costs of the old labels stay the published ones.

WideSlow$(g)$ gives a continuum of unrestricted counts $O(X g(r)/r)$ for $g(r)\le J_r$. That is the sharp tradeoff inside this width family. The first missing implication remains simultaneous polynomial-time control of unrestricted bounded rows at linear width.

## 8. Required repairs

These repairs complete the written cost account. They do not change the Wide or WideFast schedules.

1. In §5, name schoolbook multiplication and long division. Charge $O(N^2 P_r^2)$ bit operations for one product of two $O(NP_r)$-bit integers, and record that the factorial recurrence uses $P_r$-bit multipliers.
2. State that retained starts are processed in increasing $n$ and slots in increasing order, so $Z_l$, intercepts and window factors are updated by the newly included terms. If any implementation rebuilds history from scratch at every affected start, recount that rebuild.
3. Record that the unrounded product of $1+3L$ grid factors has $O(L\log D)=O(r^2\log r)$ bits, still $P_r$, and that scores remain polynomial-bit.
4. Keep the factorial denominator $h!\,j^h$ visible in the operand-length sentence. An $O(N^2)$-bit slot-product representation would change the exponent.
5. Pin the LF SHA-256 of `checker.py` in the replay recipe, and state that a CRLF checkout is a different byte string.
6. Name the exact negative controls already present: constant rows, coincident disclosure, the nonlinear determinant, and rejection of a mutated expected file.
7. Repeat repairs 1–4 for the §6 claim that LS-44/47/50 drop to $X^{3+o(1)}$ with unchanged labels. Until then, quote only the published costs of those selectors.
8. Keep the finite-certificate disclaimer: the checker does not implement a full Wide shell and does not certify the asymptotic bit bound.

**Next test.** Implement one genuine Wide shell with $w\ge 2$, one ordinary test and one periodic test, and compare every slot forecast with exhaustive completion. Separately freeze the syntactic $T'$ majorant as a checker whose only claim is the finite count.

## 9. Hail replay

The LF blobs of both pins were extracted into isolated directories under `/tmp/p86-b2-cost.T3UgEw` on Hail. Python 3.14.4 was used. For each pin a fresh temporary directory received only `checker.py` and `expected_output.txt`.

```sh
python3 -I -B checker.py >plain
python3 -I -B -O checker.py >opt
cmp plain opt
cmp plain expected_output.txt
sha256sum plain opt expected_output.txt checker.py
```

Both pins, both modes, exited 0. Both outputs matched each other and the expected file. Each output is 419 LF bytes with SHA-256

```text
d2847d3d0d28c2eb5bc210e3d204bfb6d8af71e5ca174a0e368656189bdb8053
```

as claimed in the note. The checker SHA-256 is

```text
96942be8ac86643c00269b9f8cd68e58b31a3e64e62cb5258f9d9866b3eec456
```

The seven output lines are

```text
births {'Wide': 4, 'WideFast': 192} widths at 4096 1024 42
toy histogram pairs accepted 2097 of 2187
fourth moments 90 filters OK
shell 4 M 1 n 98 cuts 82 100 fresh 4 leaves 16 sum 423a04c90d6070a8cf24
shell 4 M 2 n 110 cuts 82 118 fresh 9 leaves 512 sum ff99966e3866c0a5eb3d
toy leaves 216 nodes 646 increments 9690 winner (2, 0, 1, 1, 2, 0, 1, 2, 0) unequal steps 6 score 946c35e66395d74d51ba
nonlinear determinant 2
```

Exact negative controls, each run from a mutated copy in the same isolated directory:

- a one-byte mutation of `expected_output.txt` failed `cmp`;
- replacing the fourth-moment identity by the same identity plus one raised `ArithmeticError` in ordinary and optimized modes;
- replacing the nonlinear determinant test by a zero determinant raised `ArithmeticError`;
- replacing the constant-row zero oracle by a nonzero value raised `ArithmeticError`.

The checker certifies births, the toy histogram, fourth moments, the factorial recurrence through 81, the two shell-4 local projections, the artificial three-block tree and the rank-two obstruction. It does not build the stage test list, does not evaluate $G$, and does not select a real Wide shell. The replay confirms the finite certificate. It does not confirm the asymptotic bit bound.

An independent audit script, also run on Hail, recomputed the schedule inequalities, the $T'$ majorants, the shell-4 clocks, the factorial recurrence and the sampled label counts reported above.

## 10. Limits

The completed algorithms are polynomial in the numerical index $X$ and exponential in the binary length of $X$. The first Wide width-2 stage is $r=4$, which is early, but the scored test family and the bit cost at large $r$ remain far from a practical evaluator. The budget onset $J_r\ge 64^3$ is ineffective; effective separated onsets exist only after a stratum, a derivative gap and, for WideFast, a coverage onset for (1) are supplied. Constant patterns remain translations by the original endpoints. Finite checker agreement is a finite certificate only. A proof for this method does not exclude arbitrary thin laws.
