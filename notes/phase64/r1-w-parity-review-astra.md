# Summary

**R1-W verdict — correct only after the stated restrictions and corrections.** For every even $b\ge2$, the maximum of $|\Pi|$ among invariant probabilities with $D\le|\Pi|/b$ is $(b-2)/(2(b-1))$. The construction works on normalized continuous nondecreasing tails. The computable irrational witness works with nonnegative approximations. The two-sided excess bounds survive at the requested orders. The stronger explicit inverse estimate in Theorem 4.2 is false.

**Critical — none. Major — three findings below.** The threshold itself survives all three. I reviewed the full Team W note and script on `research/phase-64-classical-digit-laws` at HEAD `eb07a77d9d351fa429bb405b2683a735d290884e`. Both inputs were untracked, so the hashes below identify the reviewed versions. Line numbers refer to `notes/phase64/w1-w-parity-opus.md` unless marked Python. R1-W (Astra 6.3, high) performed the proof, boundary, implementation and exposition checks directly in a separate review session, with no further delegation. **Cross-model review is not independent human peer review.**

# Main mathematical concerns

**Major W1 — the stated operator domain permits a jump** (§§2.3 and 4.3, lines 124–132, 271–277, confidence 1.00). The gluing argument evaluates $S_j(1)$ where substitution actually gives $S_j(M(1))$. The displayed domain in Theorem 4.3 imposes only

```math
\{M:\ \max(c'u,\ u-g_1)\le M(u)\le u\}.
```

Take $M(u)=\max(c'u,u-g_1)$. This is continuous and nondecreasing, with $M(1)=1-g_1<1$. At $2/b$ branch 1 gives $(1-p+E(1-g_1))/b<2/b$ since $E$ is strictly increasing. Branch 2 gives $2/b$. The same test with $c,d,P$ works in §2.3. Hence the formula is ambiguous even on continuous monotone inputs satisfying the windows alone. In both places take the closed sup-norm space of continuous nondecreasing functions satisfying the displayed bounds **and** $M(0)=0$, $M(1)=1$. It contains the identity. The preservation, gluing and contraction checks below then apply. This is a local repair to the proof of existence.

**Major W2 — the explicit inverse bound fails** (Theorem 4.2, line 247, confidence 1.00). The assertion “which is at least δ/(*bm*(log<sub>*b*</sub>(1/δ) + *C*<sub>*b*</sub>)) for small δ” is false for every fixed $C_b$. Set $t=b^{-k}$, $a_k=k-1+1/(b-1)+(m-1)/m$ and $\delta_k=\Phi(t)=bm\,t\,a_k$. Indeed the first $k-1$ summands equal $t$ and the remaining geometric tail is $t/(b-1)$. For $m\ge2$ the inverse at $\delta_k$ is exactly $t$. The claim would require

$$
a_k\le k-\log_b(bm\,a_k)+C_b,
$$

which fails as $k\to\infty$. This refutes the asserted comparison for the inverse function. It leaves the true minimum free to be larger. Splitting at $\lfloor\log_b(1/t)\rfloor$ gives $\Phi(t)=bm\,t(\log_b(1/t)+O_b(1))$. Thus for $H=\log_b(1/\delta)$,

$$
\Phi^{-1}(\delta)=\frac{\delta}{bm\,(H+\log_b H+O_b(1))}.
$$

Indeed taking logs first gives $\log_b(1/t)\sim H$, then substitution gives the displayed expansion. Retain $\eta\ge\Phi^{-1}(\delta)\gg_b\delta/\log(1/\delta)$. For $b=2$ the series plateaus at 1 for $t\ge1/4$, so use the least generalized inverse there or specify $b\ge4$ throughout §4.

**Major W3 — some printed certificates are false as inequalities** (lines 191, 231, 303–308 and Python 626–638, 673–686, confidence 1.00). The function `fmt` truncates both endpoints downward. This invalidates the displayed upper endpoints even though the internal rational checks pass.

* Both printed product intervals collapse to single decimals. The exact products $5/1152$ and $13/1536$ strictly exceed their respective printed upper endpoints.
* For $(6,2)$ the true distance $1133/271170$ exceeds the printed `l1<=0.004178190802`. For $(4,2)$ the true distance $35/12036>0.0029$ contradicts the note's “rigorous ℓ<sup>1</sup> bounds of 0.0029, 0.0019 and 0.0042”. Use 0.00291, 0.00190 and 0.00418.
* The construction upper endpoint truncates below $\alpha$ in all 14 base-6 and base-10 rows. For example $1/156000>6.41\cdot10^{-6}$ at $b=6$, $\delta=10^{-4}$. The smaller printed value does not follow from this construction. Print fractions or round endpoints outward and regenerate the receipt. Use approximation signs for the six-decimal prefix contrasts. The four lower entries in the note round safely.

# Other mathematical concerns

**Minor W4 — positivity and path wording** (§3.2, lines 180–185, confidence 1.00). “The +1 is the "uniform flow" pad and makes every count ≥ 1.” This requires a nonnegative midpoint. For a zero cylinder a midpoint in $(-1/Q_0,0)$ gives zero copies. Intersect the enclosures with $[0,1]$ first, as the script already does at the lower end. “Each path changes only the out-degree of its start and the in-degree of its end” should refer to **net imbalance**. Internal visits add equally to both degrees, even with loops through the root.

**Minor W5 — parameter and scope** (lines 237–239, 310, confidence 0.99). With $\eta$ a function of $\delta=p-P$, the right derivative is $\eta'(0+)$ and the zero interval in this variable is $[-P,0]$. Equivalently use $p\mapsto D_{\min}(p)-p/b$ at $P$. Convexity allows intermediate orders between the two bounds. The sentence “The *z*-only family cannot do this, because it bounds *E* − id uniformly” needs restriction to the specific windows proved here. Uniform boundedness by itself does not exclude near-saturation at many scales.

# Exposition and organization

**Note — D1 passes** (§§0–1). With half-open digit cells, $|\sum_{\rm even}e_k|=|\Pi|/2\le mD$ supplies the absolute value missing from the one-sided reasoning at line 50. Equality forces all errors to be $(-1)^k\Pi/b$. For positive contrast, subtraction of the prefix leaves at least $u/b$ in each even suffix. The last odd suffix supplies $M(u/b)$. Invariance gives $M(u)\ge mu/b+M(u/b)$, hence $M(u)\ge cu$. At $1/b$ this gives $1-p\ge c$. For negative contrast, remove the suffix in each heavy odd cell and keep the cell-zero head, giving exactly the same recurrence for $N(u)=\mu[0,u)$. For $b=2$ this forces $p=0$, attained by Lebesgue measure.

The left endpoint belongs to its own cell, the split point to the suffix, and $1-u$ to the tail. A possible atom at zero belongs to the head for $u>0$. Empty and full preimages work at $u=0,1$. No reflection is used. Closed intervals approximate $[s,t)$ from within by taking the right endpoint up to $t$. For open intervals take $(s-\varepsilon,t)$ decreasing to $[s,t)$ when $s>0$. For $s=0$ use the complementary $[t,1)$ and absolute errors, treating the whole interval separately. Circle arcs admit the same endpoint limits, and complementary wrapped half-open arcs have opposite errors. This covers the usual discrepancy conventions while keeping the digit partition fixed.

At $p=P$, $M(1/b)=c/b$. Subtract $cu$ from the recurrence. The nonnegative slack dominates the next slack, so every slack at $b^{-n}$ vanishes. Every even suffix there has mass $b^{-n-1}$ and every other odd suffix except the last has mass zero. In particular $\mu[k,b-1]=0$ for odd $k<b-1$.

**Note — D2 passes on W1's domain** (§§2.1–2.5). The numerator of $L-c/b$ over $2m(2m-1)$ is $2(m-1)^2-1>0$, $L<1/2<c$, and $1-d=c+L<1$. The slopes of $E$ are $(b-1)/m,1,(m+1)/m,2$. Thus $E-z$ increases weakly to $P$. Everywhere on the closed state region, $cu\le A\le u$ and $u-P\le O\le u$ by $z\ge u-d$, $L+d=P$ and $c\ge u-P$. For $z\le c/b$, $E=z/c\ge u$. Above this cut $E-z\ge d$, hence $u\le E\le u+P$. These arguments cover all strip interiors and boundaries. There are no additional breakpoints.

Write $B_j=j-P(j\bmod2)$. Then $S_j(0)=0$ and $S_j(1)=B_{j+1}-B_j$ for every branch, including the last with $B_b=b$. The window bounds and $v-d\ge cv$ for $v\ge1/b$ preserve the space. The sup-norm factor is at most $2/b$. The fixed point defines an atomless probability by continuity and normalization. Specifically the tail difference at $(j+u)/b$ and $j/b$ removes exactly the $j$ complete cells to the right. Summing those differences gives

$$
\frac{A(M(u))+(m-1)O(M(u))+mE(M(u))}{b}=M(u).
$$

This is invariance on generating tails. For a finite iterate the sum gives the **previous** tail function, as Python 348–351 correctly tests. Cell masses are $(1\pm P)/b$ with plus on even digits. The oscillation of $M-\mathrm{id}$ is $d$, attained at 0 and $1/b$. Scaling with Lebesgue measure and reflecting atomless laws gives both signs. A depth-$k$ cell has mass at most $(2/b)^k$. An interval of length between $b^{-k-1}$ and $b^{-k}$ meets at most two such cells up to null endpoints, giving exponent $1-\log_b2$. The missing cylinders above exclude full support for $b\ge4$.

**Note — Markov checks pass** (§§2.5, 5). Finite base-$b$ endpoints recurse exactly to 0 or 1. Direct substitution in base 4 gives masses $5/384,1/3,1/16,13/96$ for $100,0,10,00$, respectively. The unequal products in W3 disprove one-step Markovity of this particular law. At equality the last-column joint masses for digits $0,1,2,3$ are $1/16,0,1/16,1/24$. Dividing by the corresponding stationary masses gives $T_{03}=T_{23}=3/16$, $T_{13}=0$, $T_{33}=1/4$.

For the extra conditions at line 319, $f_0,f_2\ge s$ and $f_3\ge cs$ are tight at $s=1/4$. Increasing $s$ by $1/16$ adds $4\lambda_{k2}\mu[2,3]=\lambda_{k2}/4$ by the Markov property. This forces $\lambda_{02},\lambda_{22}\ge1/4$ and $\lambda_{32}\ge1/6$. Removing the first quarter from cell 3 gives $4\lambda_{30}\mu[0]\le c/4$, even implying $\lambda_{30}\le1/8$. The floating search is explicitly heuristic and **Open**. It neither certifies a feasible ceiling nor excludes other Markov laws.

**Note — D3 passes with W4** (§3). For arbitrary computable signed contrast use weights $\max(\pm\Pi,0)/P$ on the original and reflected laws and $1-|\Pi|/P$ on Lebesgue measure. This avoids deciding equality to zero. Let $B=b^r(Q_0\delta+2)$ bound the initial count error in $\ell^1$. Invariance gives total absolute imbalance at most $2B$. Routes add at most $2(r-1)B$ integral edges. Each surplus vertex gets one additional departure per unit of surplus, each deficit vertex gets the required arrivals, and the root balances by zero total imbalance. Every count remains at least one, so appending any target vertex reaches it in $r-1$ steps. The positive graph is strongly connected and Eulerian. For corrected counts $a$ and $Q=\sum a$, normalization costs at most another copy of the error, so $\|a/Q-\nu_r\|_1\le2(2r-1)B/Q_0$. This yields effective choices and all shorter marginals.

Start at $T_1=0$. For $r>\ell$ sufficiently large, both $T_{r-2}$ and $Q_r$ are at most $T_{r-1}/(r-1)$ by the preceding stage's two conditions. Complete periods in the last two stages incur at most $1/(r-1)$ weighted error plus at most $2\ell$ join starts. The old stages and unfinished period therefore give precisely the uniform bound in line 214 for **every** $T_{r-1}<N\le T_r$. An eventual period of length $h$ would put limiting mass at least $1/h$ in some word of each length, contradicting $(2/b)^\ell\to0$. This argument precedes any greedy-expansion assumption. Thus the digit sequence defines a computable irrational. Fixed-grid convergence and monotonicity bound the uniform CDF error by the grid error plus $(2/b)^\ell$. Let $N$ grow first, then $\ell$. Discrepancy error is bounded by twice the uniform error and parity follows on the first grid.

**Note — frontier checks** (§4). Mix arbitrarily close competitors at each signed contrast and take the infimum to prove convexity without assuming minimizers. The odd-cell lower bounds give $x_{b-1}\le(1-p)/b+(m-1)\eta$. Even suffixes together give at least $m(u/b-\eta)_+$. Iterating from $1/b$ gives $x_{b-1}\ge m\sum_{n\ge1}(b^{-n-1}-\eta)_+$. Subtraction yields exactly $\delta\le\Phi(\eta)$, also for atoms, with heads for negative contrast. Continuity passes this to the infimum. W2 concerns only the subsequent inversion.

For $0<\delta<P$, put $x=\delta/(bc-1)$ as in Theorem 4.3. Then

$$
c'=c(1-bx),\qquad L'=c'/b,\qquad g_1=(1-c')/b.
$$

Here $bP<bc-1$ since $b(c-P)=b/(b-1)>1$. Hence $0<c'<1-p$, and $0<L'<1-p$, $L'\le p$ and $L'\le(b-1)g_1$ follow from $c'/b<c/b<L<P$. Also $L'P/c=g_1-x$ and $L'(1/c'-1/c)=x$. These give the two lower estimates for $E$ on either side of $L'$, while $E-z\le p$. Both $A,O$ lie between $u-p-x$ and $u$, with $A\ge c'u$. The later cone is exact at $1/b$. Testing $u=1/b,z=c'/b$ and $E(z)\le z/c$ forces $x\ge(\delta+x)/(bc)$ for preservation of this family of windows, explaining minimality in that restricted sense. With W1, the same normalized gluing and tail sum prove an invariant atomless probability, contrast $p$ and discrepancy at most $g_1$. Reflection gives the other sign. Thus $\eta\le x/b=(2m-1)\delta/[2m(2m^2-2m+1)]$. No equality for the true minimum follows.

# Claim and scope assessment

**Finite certificate — replay passed internally, printed bounds subject to W3.** Windows 11 AMD64, Anaconda Python 3.13.13, MSC 1942. Both commands ran from the phase worktree with raw byte capture, without writing run files.

```sh
python -I -B scripts/phase64_w1_w_parity_opus.py
python -I -B -O scripts/phase64_w1_w_parity_opus.py
```

Both completed with exit 0, zero stderr bytes and identical 7,106-byte stdout in 6.912 and 8.622 seconds respectively. Input hashes were unchanged before and after. The script and stdout hashes match §7.

| Artifact | SHA-256 digest |
|---|---|
| Note | `bb5025fb2f0fb9a956d4d85da9ae5e8b28b367aa7a0a21f984f99a3c1d27152c` |
| Script | `01ba401695d4cce47666ef2e5ec5f9dba5f4b9f21158e4bc8c077187197c2af4` |
| Raw stdout | `8537e57b078f86e9eaeaad02f9f1922dac244589b78feb9265d62193d6b39fa5` |

**Minor W6 — receipt** (line 357, confidence 1.00). “LF line endings” should read CRLF, with 106 CRLF pairs. LF normalization gives `7643ddc91637db7c2f84d3ffd17e3025d2ff882574913d3ad3602ff6145f44da`. The 88,437 checks across 67 families include AST and integer tests. An independent AST scan found zero asserts, floating or complex literals and float or complex constructors. A separate in-memory instrumented run exercised all 40 lines containing true division, always yielding fractions.

The finite checks cover 127 even bases from 4 through 256, 1,905 strip vertex evaluations, 18 piecewise-linear iterates across five bases and 17,964 grid checks. The strip boundaries include every slope change, so affine extrema occur at the enumerated vertices. I cross-checked all 21 sampled inversions by summing the unsaturated geometric tail exactly. For $j$ initial terms capped at $t$, the solution is $(\delta-bm\,b^{-j-1}/(b-1))/(b(m-1+mj))$. Each matched the 60-step bisection bracket. Independently evaluating the finite endpoint recursion against the routed counts gave the following exact results.

| $(b,r)$ | Added edges | Euler length | True $\ell^1$ error |
|---|---:|---:|---:|
| $(4,2)$ | 3 | 4,012 | $35/12036$ |
| $(4,3)$ | 12 | 20,052 | $135/71296$ |
| $(6,2)$ | 2 | 6,026 | $1133/271170$ |

The script verifies the entire cyclic count dictionary, balance and positivity. The 260,700-digit illustration uses stage totals only, despite the “worst interior join” comment at Python 548. The all-prefix conclusion rests on the **Paper proof**. The exact excess order, Markov ceiling, uniqueness and ergodicity remain labelled **Open**. I did not reproduce the separate heuristic optimization or evaluate Lean workload estimates. No kernel verification or novelty assessment is claimed. The cited GF-541 attainment question and Phase 63 bracket agree with the stated scope. `git diff docs/benchmarks`, the staged diff and untracked benchmark status were empty.

# Questions for the authors

None needed to settle this audit.

# Suggested revisions

Normalize the function space explicitly, correct the inverse estimate, and use fractions or outward rounding before refreshing the hashes. Clip midpoint enclosures, describe path corrections in terms of imbalance, and align the derivative variable and receipt with the actual definitions and output.

# Overall assessment

The exact parity threshold and computable realization stand with the local domain and approximation fixes. The exact series inequality and linear construction establish the advertised order bounds. The stronger inverse comparison and the affected decimal certificates should be withdrawn or corrected before reuse.
