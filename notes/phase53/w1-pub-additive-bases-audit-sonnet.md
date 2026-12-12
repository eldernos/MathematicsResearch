# W1-Pub: internal publication and priority audit of the unrestricted additive 2-basis and *h*-basis range theorems (`GF-474`)

1. **Desired conclusion.** Decide, from verified sources only, whether the Phase 52 bound $\limsup n_2(k)/k^2<1000/2297<0.43536$ (Lean: $\le 50/111<0.45046$) and its $h\ge3$ analogues are new for *unrestricted nonnegative* bases, and choose the manuscript vehicle.
2. **Strongest established input.** **Kernel-verified:** `finite_additive_two_basis_111` ($n+1<\tfrac{50}{111}(k^2+4k)$ for every finite $A\subset\mathbb N$ covering $[0,n]$, no external input) and `finite_additive_two_basis_coefficient_lt` ($50/111<0.4585$). **Paper proof** with **Finite certificate:** $\beta_2>2297/2000$, $\beta_3>57/50$, $\beta_4>229/200$, $\inf_{D\ge4}\beta_D>1121/1000$ and the $h$-basis weak-limit transfer. [W1-Q2](../phase52/w1-q2-extremal-bases-astra.md) · [W2-Ex-Q](../phase52/w2-ex-q-sectors-degree-d-sol.md) · [R1](../phase52/r1-q2-extremal-bases-review-opus.md) · [R2](../phase52/r2-ex-q-log-review-opus.md) · [Lean](../../NormalityChecker/ClassicalDigitObstructions.lean)
3. **First missing implication.** Primary-text access to Yu (2015), Yu (2009), Habsieger (2014), Rohrbach, Moser, Klotz and Mrose, and any MathSciNet/zbMATH search. Neither this lane nor Phase 52 obtained them (publisher HTTP 403). Every comparison constant below is therefore **External input** quoted from a secondary source. Separately, **no manuscript in `papers/` contains the additive-basis theorem** (see §3).
4. **Proposed new arithmetic input.** None. This lane adds an audit: a convention matrix, an exact small-$k$ enumeration, a threshold test ($\beta_2>1.09051\ldots$ is needed to beat Yu), and a restricted/unrestricted separation. Finding F1 below is the one result that changes the publication plan.
5. **Smaller result worth keeping.** **Finite certificate:** exact $n_2(k)$ for $k=1,\dots,12$ is $0,2,4,8,12,16,20,26,32,40,46,54$. The finite inequality is *trivially true by pigeonhole for $k\le26$* (for $50/111$), so exact values up to the known $n_2(25)$ cannot test the theorem. The quadratic-digit constant of Candidate P v1 ($\beta_2>10899/10000$) gives $5000/10899=0.45876>0.4585$, so **that certificate alone does not beat Yu**.
6. **Closest previous attempt and its exact countermodel.** Alzahrani's 2016 thesis ($0.45504$; the printed grid value $H$ is used as the continuous maximum $M\ge B_{\rm th}/2$, audited in W1-Q2) is the closest earlier claim; it is unpublished and is beaten by both $50/111$ and $1000/2297$. Two countermodels guard the statements: the naive forms $n+1<ck^2$ and $k^2>2B_2n$ fail for $k\le6$ (a linear term is needed), and a *restricted* constant ($0.41983$) is below ours, so no priority claim is available on restricted bases.

**Scope and labels.** Evidence labels follow the repository (`Kernel-verified`, `Paper proof`, `Finite certificate`, `External input`, `Open`). The replay script checks conventions and arithmetic. It does **not** re-verify the 85-row sector certificate, the weak-limit argument, or the Lean build (no `lake build`, no Hail, no git write was run). No benchmark status changes. **AI review is not independent human peer review.** Nothing was submitted or sent anywhere.

## 1. Mathematical re-derivation

**Conventions.** Let $A\subset\mathbb Z_{\ge0}$, $k=|A|$, and let $n_h(k)$ be the largest $n$ with $\{0,\dots,n\}\subseteq hA$ ($h$ summands, repetition allowed). Covering $0$ forces $0\in A$, so "at most $h$" and "exactly $h$" summands coincide. Put $N=n+1$.

| Source | Cardinality | Covered set | Ambient | Notes |
|---|---|---|---|---|
| This work, Kohonen 2017, Weltge–Zyhalko 2026 | $k=\lvert A\rvert$ includes $0$ | $[0,n]$ | $\mathbb N$ | $n_2(2)=2$ |
| Stamp problem (Challis–Robinson, OEIS) | $s=k-1$ positive stamps | $[0,n]$ | $\mathbb N$ | $n_2(s{=}1)=2$ |
| van Doorn–Monticone–Nathanson 2026 (arXiv:2610.19470) | $\lvert A\rvert=k+1$ | $[0,n]$ | $\mathbb N$ vs. sets with a negative element | their $n_h(2)=\lfloor(h^2+6h+1)/4\rfloor$, reproduced here for $h=2..10$ |
| Faust–Tait v1 | $F_h(n)=\min\lvert A\rvert$ | $[1,n]$, at most $h$ summands | $\mathbb Z$ (negatives allowed) | v2 withdrawn |

*Finite shift.* In stamp variables the theorem reads $n+1<c(s^2+6s+5)$, checked exactly for $s\le11$. The shift $k\mapsto k+1$ changes only the linear term. The ratios $n/k^2$, $(n+1)/k^2$ and $n/s^2$ at $k=12$ are $0.375000$, $0.381944$, $0.446280$, and all agree asymptotically. The family $\{A\ni0\}$ equals $\{T\cup\{0\}\}$ with $T$ a stamp list; all 1024 sets $T\subseteq[1,10]$ verify $(\le2\text{ stamps})=(T\cup0)+(T\cup0)$.

*Direction.* The minimum-cardinality function $k_h(n)=\min\lvert A\rvert$ satisfies $k_h(n)=\min\{k:n_h(k)\ge n\}$, because adding an element never destroys coverage, so $n_h$ is nondecreasing. The bound $n+1<c(k^2+4k)$ is equivalent to $(k+2)^2>4+(n+1)/c$, verified for every $n\le54$. Hence $\limsup n_h/k^h\le\tau$ is equivalent to $\liminf k_h(n)^h/n\ge1/\tau$. The directions reverse and the constants are reciprocal: $0.4585\leftrightarrow2.1810$, $50/111\leftrightarrow2.2200$, $1000/2297\leftrightarrow2.2970$ (that is $2\beta_2$).

**Transfer, step by step (re-derived).**

1. *Reduction to $A'=A\cap[0,n]$.* By nonnegativity every representation of a target $\le n$ uses $A'$. Then $k'\le k$.
2. *Ordered counts.* With $r_j$ the ordered representation count, $r_j+\mathbf 1_{j\in2\cdot A'}\ge2$ for $0\le j<N$ (where $2\cdot A'=\{2a:a\in A'\}$ is the diagonal set of size $k'$), since an unequal pair contributes two orders and the sole equal pair one. For general $h$, a column with an $h$-distinct representation has $r_j\ge h!$. A column without one is reached by an ordered tuple with a repeated entry, so the number of exceptional columns is at most $\binom h2k'^{\,h-1}$. The script verifies both statements exhaustively for all subsets of $[0,11]$ ($h=2$, 2048 sets), $[0,9]$ ($h=3$, 512 sets) and $[0,7]$ ($h=4$, 128 sets), each containing $0$.
3. *Measures.* Atoms of mass $(h!N)^{-1/h}$ sit at $(a+1/(2h))/N<1$. An $h$-fold sum of atoms lands at $(j+\tfrac12)/N$ with weight $r_j/(h!N)$. Hence $\mu_N^{*h}+E_N\ge\sigma_N$ with $E_N(\mathbb R)\le\binom h2k^{h-1}/N=O(1/k)$ when $N\gg k^h$. For $h=2$ the exact $e\le k'/(2N)$.
4. *Compactness.* If $\tau=\limsup n_h/k^h>0$, take $k\to\infty$ with $n_h/k^h\to\tau$. The $h$-th powers of the masses are bounded by $1/(h!\tau)$. Prokhorov/Banach–Alaoglu on $[0,1]$ gives a weak limit $\mu$ along a subsequence. Product measures converge by Stone–Weierstrass on products of continuous functions, so pushforwards under addition converge to $\mu^{*h}$. Midpoint sums converge to $\int\varphi\,dt$ for continuous $\varphi\ge0$, so $\mu^{*h}\ge\sigma$ by Riesz. The constant test gives $\mu([0,1])^h\ge\beta_h$ and the mass formula gives $\mu([0,1])^h\le1/(h!\tau)$.
5. *Strictness.* A minimizing measure for $\beta_h$ exists (weak compactness plus closedness of domination). Every feasible $\mu$ has $\mu([0,1])^h>B_h$ by the certificates, so $\beta_h>B_h$ and $\tau\le1/(h!\beta_h)<1/(h!B_h)$. The strictness is a **Paper proof**. The Lean theorem yields only the non-strict $\limsup n/k^2\le50/111$, which already beats $0.4585$.
6. *Finite $4k$.* $B<m^2+4e\le(k'^2+4k')/(2N)$ with $m^2=k'^2/(2N)$, $e\le k'/(2N)$, so $4e\le 4k'/(2N)$. Small $N\le6$: $k'=1\Rightarrow N\le1<5c$, $k'=2\Rightarrow N\le3<12c$, $k'\ge3\Rightarrow N\le6<21c$. All three verified exactly for $c=50/111$ and $c=12500/28621$. Lean treats $N\le6$ the same way (`finite_additive_two_basis_111`, last cases).

**Is $4k$ sharp?** No, and the data cannot say how far it is from sharp.

- The exact data $k\le12$ require a linear coefficient strictly exceeding the equality thresholds $133/100=1.3300$ for $c=50/111$ (at $k=2$), $35863/25000=1.43452$ for $12500/28621$, and $2891/2000=1.4455$ for $1000/2297$, against the proof's $4$ (noting that at $1000/2297$, the Phase 52 result is asymptotic and the finite row tests a proposed inequality shape).
- A positive linear term is genuinely necessary: $n+1<ck^2$ fails at $k=1,\dots,6$ for all three $c$, and the naive $k^2>2B_2n$ fails at $k=2..6$. Both are finite artifacts of an asymptotic statement.
- In W1-Q2 the certified worst row has $(P-a+L+U)/L=3.4958\le4$, so $4$ could be replaced by $3.5$ for that certificate. The Lean 7-row certificate was not re-optimized. Any such gain is irrelevant to the limsup, and sharpness of the true $O(k)$ term is **Open**.
- Pigeonhole $N\le k(k+1)/2$ already proves $n+1<c(k^2+4k)$ for all $k\le26$ ($c=50/111$) and $k\le19$ ($c=12500/28621$ and $1000/2297$). Thus the exact tables through $|A|=25$ lie wholly in the pigeonhole range for $50/111$, whereas $20\le k\le25$ already lies beyond the pigeonhole cutoff for the other two coefficients.

## 2. Literature and priority audit

Search date 2026-12-06. Tools: web search and fetch of arXiv/HTML pages. Reading levels: **P** primary text read in this lane or by the cited lane; **S** secondary quotation; **N** not accessible (HTTP 403 or no text).

| Source | Claim | Convention / class | Level | Bearing |
|---|---|---|---|---|
| Rohrbach 1937 *Math. Z.* | originator; early bounds | — | N | no constant used |
| Moser 1960; Moser–Pounder–Riddell; Klotz 1969 | upper-bound methods | — | N (titles via Candidate P bib) | no constant used |
| Mrose 1979 | construction, $\liminf n/k^2\ge2/7$; equivalently $c_2\le3.5$ | unrestricted | S (Kohonen, Faust–Tait) | lower side |
| Güntürk–Nathanson 2006, *Acta Arith.* 124 (arXiv:math/0503241) | $\limsup\le0.4789$ | $n(2,k)$ | S (search snippet) | superseded |
| Yu 2009, *PAMS* 137, 11–18 | $0.46972$ (Thm 1.1); Thm 1.2 restricted case | unrestricted; restricted | S (Alzahrani table, KKR §6.1 summary) | superseded |
| Habsieger 2014, *Trans. AMS* 366, 6629–6646 | $0.46972\to0.46906$ | unrestricted | S (AMS abstract page snippet) | superseded |
| **Yu 2015, *JNT* 156, 95–104** (title: *A new upper bound for finite additive $h$-bases*) | $\limsup n(k)/k^2\le0.4585$; $h$-bases via $\epsilon_h$ | nonnegative sets with $0$, $k=\lvert A\rvert$ (Kohonen) | **S** (Kohonen §1; Faust–Tait Thm 1.2). Full text and abstract: **N** (403) | **the benchmark** |
| Alzahrani 2016 thesis, advisor G. Yu | $0.45504$, with the audited gap | unrestricted | P (W1-Q2 read the OhioLINK PDF). SDL record: Master's thesis, no abstract | unpublished; beaten |
| Kohonen 2017, *JNT* 174, 518–524 (arXiv:1606.04770) | $\liminf n/k^2\ge85/294>0.2891$; cites Yu for $0.4585$ | counts $0$; no use of "restricted" | P (arXiv HTML v2) | lower bound only |
| Kohonen–Koivunen–Rajamäki 2018, *JIS* 21, 18.9.8 (arXiv:1711.08812) | §6.1 uses $0.45851$ (Yu 2015) and $0.41983$ (Yu 2009 Thm 1.2) | restricted means $A\subseteq[0,n/2]$ | P for definitions; the two attributions are from a summary | restricted constant is **below** ours |
| Finch, *Errata and Addenda* (arXiv:2001.00578 v4) | repeats $0.45504$ | counts first missing integer | S (W1-Q2) | secondary repetition |
| Faust–Tait 2025 (arXiv:2507.23627) | v1 Thm 1.2 quotes Yu 2015: $c_h\ge h!/(1-\epsilon_h)$, $\epsilon_2=0.0830$, $\epsilon_3=0.0724$, $\epsilon_5=0.0789$, $\epsilon_7=0.0806$, $\epsilon_9=0.0813$, even $h$: $0.0830$; "$2.1810\le c_2$" | $\mathbb Z$ ambient, covers $[1,n]$, at most $h$ summands | P (v1 HTML). v2 withdrawn: "gap in the proof of the lower bound" | quotation of Yu is unaffected; their new bounds are not used |
| Weltge–Zyhalko 2026 (arXiv:2605.19449) | exponential counting of 2-bases | $X\subseteq[0,n]$ | P | no range constant |
| Nathanson 2026 (arXiv:2605.26425); van Doorn–Monticone–Nathanson 2026 (arXiv:2610.19470) | structure problems; $k=2$ exact formula; negative-element comparison | $\lvert A\rvert=k+1$ in the latter | P | no asymptotic constants, no mention of Yu 2015 constants |
| Erdős problem 791 page | $g(n)^2\le7n/2$ (Mrose) per search snippet | $A\subseteq[0,n]$ | N (403) | not used |
| Difference bases (Rédei–Rényi, Leech, Golay) | $A-A\supseteq[0,n]$ | autocorrelation $f*\tilde f$, transform $\lvert\hat f\rvert^2$ | N | different problem; no comparison made, no constants quoted |

**Searches that returned no improvement of $0.4585$ for unrestricted nonnegative 2-bases or of Yu's $h$-basis constants:** English queries on the constants $0.4585$, $0.45504$, "finite additive 2-bases", "postage stamp", "$h$-bases", author queries (Challis, Eastman, Moskvin, Schlage-Puchta, Matolcsi–Ruzsa, Kohonen–Corander), 2017–2026 listings, and the forward references named in the papers above. The only 2017–2026 hits with relevant constants are Kohonen 2017 (lower bound), KKR 2018 (uses Yu), Faust–Tait 2025 (cardinality bounds for large $h$; v2 withdrawn), and the three 2026 papers above (no constants). An An-Ping Li paper "On $h$-basis" (arXiv:1409.6537, abstract only) announces a construction; its text was not readable.

**Restricted versus unrestricted, stated plainly.**

- *Unrestricted:* $A\subset[0,n]$ with $A+A\supseteq[0,n]$. The number $0.4585$ (cardinality form $2.1810$) is Yu 2015. The Phase 52 bounds are on this class.
- *Restricted:* $A\subseteq[0,n/2]$ (KKR). The sharper upper constant $0.41983$ (reciprocal $2.3819$) is credited by KKR to Yu 2009 Theorem 1.2. Restricted bases are a subfamily, so our theorem applies to them but gives $0.43536$ there, which is weaker than $0.41983$. **No priority claim is available on the restricted class.** The reciprocal $2.18\ldots$ in the brief belongs to the *unrestricted* $0.4585$, not to the restricted constant.
- *Kohonen 2017* does not use these words. His $0.4585$ is Yu's unrestricted constant.
- *Differences* concern a different kernel and are untouched.

**Priority verdict.** Within the verified scope: **Open**, with the prior-art status "apparently new". For unrestricted nonnegative $2$-bases, $50/111=0.450450\ldots$ (**Kernel-verified**) and $1000/2297=0.435350\ldots$ (**Paper proof** with **Finite certificate**) are below the strongest published benchmark we could identify, Yu (2015) $0.4585$, and below the unpublished thesis $0.45504$. In cardinality form, $2.2200$ and $2.2970$ exceed $2.1810$. For $h=3,\dots,10$, $1/(h!B_h)$ lies below Yu's $(1-\epsilon_h)/h!$ in every case, by 2.7–5.4 percent (table in §4). All of this rests on Yu's constants as quoted by Kohonen and Faust–Tait. It does **not** rule out earlier or independent results that our index coverage misses. Required caveats for any text: (i) Yu 2015's full text, abstract and the other primary papers were not accessed; (ii) MathSciNet and zbMATH were not searched; (iii) the Yu 2015 convention (nonnegative sets with $0$) is taken from Kohonen; (iv) the $h\ge3$ comparison uses Faust–Tait v1's quotation of $\epsilon_h$.

## 3. Findings on the repository's own claims

- **F1 (Major, priority and scope).** No released or draft manuscript contains the additive-basis theorem. `candidate-p-quadratic-binary-digits-v1` proves $\beta_2>10899/10000$ and cites Yu only as *adjacent* work ("a finite-basis hypothesis is a pointwise covering and does not follow from the interval estimate"). Its constant gives $1/(2\cdot1.0899)=0.45876>0.4585$. Beating Yu needs $\beta_2>1/(2\cdot0.4585)=1.09051254$. The $111/100$ (Lean), $28621/25000$ and $2297/2000$ certificates clear it; $10899/10000$ does not. The statement "paper `1000/2297`" in the task brief refers to Phase 52 notes and registry `GF-474`, not to Candidate P.
- **F2 (Minor).** W1-Q2 attributes the $0.4585$ convention to "the publisher abstract". This lane could not reproduce that (HTTP 403 at ScienceDirect and ResearchGate), nor could R1/R2. Record it as **External input** via Kohonen only.
- **F3 (Minor).** R2 used "$\epsilon_h\le0.0830$". Faust–Tait v1 prints explicit values ($0.0724$, $0.0789$, $0.0806$, $0.0813$ for $h=3,5,7,9$). The script uses the explicit values, and the uniform check $1000/1121=0.892060<0.9170$ covers every $h\ge5$. The printed "as $n\to\infty$" in their theorem is evidently $h\to\infty$.
- **F4 (Minor, Lean scope).** The kernel-verified statement covers $h=2$ only and gives the non-strict $\limsup n/k^2\le50/111$. The strict inequality and every $h\ge3$ statement are **Paper proof**.
- **F5 (Nit).** Faust–Tait define $F_h$ with $A\subseteq\mathbb Z$. Yu's theorem as quoted therefore applies to a larger class than ours, and the comparison is apples-to-apples only if Yu's theorem covers nonnegative sets. Kohonen's wording says it does for $h=2$; for $h\ge3$ that is inferred.

## 4. Replay results (**Finite certificate**)

Exact output summary (`python -I -B scripts/phase53_pub_additive_bases_sonnet.py`; 2.1 s):

- $n_2(k)$, $k=1..12$: $0,2,4,8,12,16,20,26,32,40,46,54$ with witnesses (each replayed by plain set arithmetic).
- $n_3(k)$, $k=1..7$: $0,3,7,15,24,36,52$. $n_4(k)$, $k=1..6$: $0,4,10,26,44,70$. Stöhr's $n_h(\lvert A\rvert=3)=\lfloor(h^2+6h+1)/4\rfloor$ reproduced for $h=2..10$.
- Decimals: $50/111=0.4504504504$, $12500/28621=0.4367422521$, $1000/2297=0.4353504571$, Yu $0.4585$; restricted $0.41983$.

| $h$ | $B_h$ | $1/(h!B_h)$ in units of $1/h!$ | Yu $(1-\epsilon_h)$ | ours / Yu | $B_h$ needed to beat Yu |
|---|---|---|---|---|---|
| 2 | 2297/2000 | 0.87070091 | 0.91700000 | 0.949510 | 1.090512 |
| 3 | 57/50 | 0.87719298 | 0.92760000 | 0.945658 | 1.078050 |
| 4 | 229/200 | 0.87336244 | 0.91700000 | 0.952412 | 1.090512 |
| 5 | 1121/1000 | 0.89206066 | 0.92110000 | 0.968473 | 1.085658 |
| 6 | 1121/1000 | 0.89206066 | 0.91700000 | 0.972803 | 1.090512 |
| 7 | 1121/1000 | 0.89206066 | 0.91940000 | 0.970263 | 1.087665 |
| 8 | 1121/1000 | 0.89206066 | 0.91700000 | 0.972803 | 1.090512 |
| 9 | 1121/1000 | 0.89206066 | 0.91870000 | 0.971003 | 1.088494 |
| 10 | 1121/1000 | 0.89206066 | 0.91700000 | 0.972803 | 1.090512 |

The thresholds $25/171$, $25/687$, $25/3363$ ($h=3,4,5$) are reproduced exactly. The comparison margins at $h\ge5$ shrink to about $2.7$–$3.2$ percent, so the claimed improvement is small beyond $h=4$ and rests entirely on Yu's constants as quoted.

**Replay receipt.** The script's embedded AST audit rejects `assert`, true division (as `BinOp` and `AugAssign`), float and complex literals, the names `float`, `complex`, `eval`, `exec`, `compile`, `__import__`, `__debug__`, negative literal exponents, and any `math` import other than `comb` and `factorial`. Negative controls (injected `1.5`, `3 / 2`, `assert`, `float(2)`) each fail the audit. The audit is syntactic. Windows 11, CPython 3.13.13.

```console
python -I -B scripts/phase53_pub_additive_bases_sonnet.py
python -I -B -O scripts/phase53_pub_additive_bases_sonnet.py
```

Both exited 0 with empty stderr and byte-identical raw Windows stdout (4,068 bytes, 66 CRLF endings; LF-normalized 4,002 bytes).

- Script SHA-256 `8870ddb596868333ed9b5286ea92c56ff82b9edb322652493839b1033bcfd16f` (unchanged before and after both runs).
- Raw Windows CRLF Stdout SHA-256 `9927ad8b1a9ae3f55153198bd7434a9210f3fb85cc47f54e5db4fd5e98ab6863` (both modes); LF-normalized Stdout SHA-256 `72d00cf48c91a805de86648fb18ac34a73f352f53efe38625471e7d256c608b4`.

## 5. Manuscript recommendation and blueprint

**Recommendation: (a), a concise standalone internal manuscript `papers/candidate-q-additive-bases-v1/`, not a v2 of Candidate P.** Reasons:

1. Candidate P v1 is a digit-count paper with $\beta_2>10899/10000$ and its own readiness gates. A v2 would have to restructure it around a different audience (additive combinatorics) and a different constant that is not in P at all (F1).
2. The headline result is self-contained and *kernel-verified without external input*: `finite_additive_two_basis_111` plus the coefficient lemma. This is rare in the repository and should anchor the paper.
3. The venue and the referees differ (extremal additive bases versus digit expansions).
4. Candidate P still needs a small, separate digit-constant update (`quadratic_binary_digits_strict_111_of_dyadic`, $\sqrt{111/100\,\kappa}$). It should cite Candidate Q for $\beta_D$ and nothing else about bases.

**Title (working).** *Sector-splitting convolution bounds and range bounds for unrestricted additive $h$-bases.*

**Outline.**

1. *Introduction and statement.* Conventions table (§1 above). Theorem A ($h=2$): $n+1<\tfrac{50}{111}(k^2+4k)$ for every $k$; $\limsup n_2(k)/k^2<1000/2297$. Theorem B: $\limsup n_h(k)/k^h<1/(h!B_h)$, $B_3=57/50$, $B_4=229/200$, $B_h=1121/1000$ ($h\ge5$). Cardinality corollary. Scope sentence: unrestricted nonnegative bases only; restricted bases ($0.41983$) not improved.
2. *Literature and priority.* The §2 table with the four caveats; Yu 2015 is cited as the benchmark, with its constant quoted, not proved. Include the restricted/unrestricted and difference-basis separations and the withdrawn Faust–Tait v2 note.
3. *The convolution constants $\beta_D$.* Definition; weak compactness and existence of a minimizer; the Abel witness $t^{1/D-1}/\Gamma(1/D)$; $\beta_2\le4/\pi$.
4. *The sector dual.* Fourier identities, sector and tangent inequalities (equations (1)–(4) of W2-Ex-Q), the compact seven-row quadratic certificate ($111/100$), the 85-row octant certificate and the cubic, quartic and uniform tables. Certificates in appendices with exact rows; the verifier is cited, not reproduced.
5. *The finite basis transfer.* Quarter-shifted atoms, diagonal and collision accounting, the $4k$ term, the midpoint identity, small cases, and the weak-limit argument for the strict limsup and general $h$.
6. *Comparison.* Table of §4, with $B_h$ needed to beat Yu; honest statement that the $h\ge5$ margin is under 3.3 percent and rests on quoted constants.
7. *Limits and open problems.* The sharp linear term; $\beta_2=4/\pi$ (Abel optimality) **Open**; unrestricted dual ceiling; no lower bound beyond Kohonen's $85/294$.
8. *Formalization and verification.* Map below. Hail receipt, replay of both scripts, and this note.

**Theorem inventory and verification map.**

| Statement | Label | Artifact |
|---|---|---|
| $\beta_2>111/100$ (atomic $10^{-6}$-approx. on $10^9$-bounded/$10^9$-Lipschitz tests; $N\ge7$ midpoint form with $+4e$) | **Kernel-verified** | `atomic_approx_dominating_111`, `atomic_midpoint_dominating_111` |
| $n+1<\tfrac{50}{111}(k^2+4k)$, all $k$ | **Kernel-verified** | `finite_additive_two_basis_111` |
| $50/111<0.4585$ | **Kernel-verified** (comparison number itself is **External input**) | `finite_additive_two_basis_coefficient_lt` |
| $\limsup n_2/k^2\le50/111$ | **Paper proof** corollary of the formal finite theorem | `finite_additive_two_basis_111` |
| $\limsup n_2/k^2\le 1/(2\beta_2)<1000/2297$ and the weak-limit transfer | **Paper proof** | W1-Q2 §"independent finite-basis transfer", W2-Ex-Q §3 |
| $\beta_2>28621/25000$; $\beta_2>2297/2000$ | **Paper proof** with **Finite certificate** | `phase52_q2_extremal_bases_astra.py`, `phase52_w2_ex_q_sol.py` |
| $\beta_3,\beta_4,\inf_{D\ge4}\beta_D$ | **Paper proof** with **Finite certificate** | `phase52_w2_ex_q_sol.py` |
| general $h$ transfer | **Paper proof** | W2-Ex-Q §3; structural checks in `phase53_pub_additive_bases_sonnet.py` §5 |
| Yu constants, $\epsilon_h$ | **External input** | Kohonen §1; Faust–Tait v1 Thm 1.2 |
| conventions, exact $n_2(k)$, thresholds | **Finite certificate** | `phase53_pub_additive_bases_sonnet.py` |

**Pre-release gates (suggested, not performed here).** Obtain Yu 2015, Yu 2009, Habsieger and Alzahrani's thesis in full through a library; run MathSciNet and zbMATH searches; have a human additive-combinatorics reader verify the Fourier sector argument; add Lean for the weak-limit step if strictness is to be kernel-verified; run the full Hail gate. The decision to register a manuscript or edit `papers/manifest.toml` belongs to the coordinator and is not done here.

*Cross-provider AI review is not independent human peer review.*
