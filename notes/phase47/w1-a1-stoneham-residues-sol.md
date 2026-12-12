# Phase 47, Wave 1, A1 — Base-six Stoneham gap residues

Let $x=\alpha_{3,5}=\sum_{i\ge1}(5^i3^{5^i})^{-1}$, $q=5^k$, $D=q3^q$, and $s=s_k=\min\{n:6^n\ge D\}$. Put $g_k=q-s_k$. A start $n$ refers to the digit $\lfloor6\{6^nx\}\rfloor$. The result below gives a lower bound on digit changes in every terminal suffix of a gap. The base-six simple-normality test remains **Open**.

## 1. Baseline and exact replay

Write $\theta=\log_6 3$. The integer threshold is $s_k=\lceil q\theta+k\log_6 5\rceil$, so $g_k/q\to1-\theta$.

**Kernel-verified (GF-365, `stoneham_35_radix6`).** Write $\rho=1-\frac54\log_6 2$. The lower frequency of every length-$L$ word is at least $\rho6^{-L}$, and the upper asymptotic interval discrepancy is at most $1-\rho<1/2$ (the named statement for $\alpha_{3,5}$ in base 6 is kernel-verified; the broader GF-365 family uses paper deductions). [Lean statement](../../NormalityChecker/CrossRadixStoneham.lean#L931)

**Paper proof (GF-414 and GF-418).** The exact rational gap digit law, cleared-window count formula and gap-prefix criterion are Theorem 10 and Corollaries 11–12. In each gap, the number of digit changes in any subinterval of length at least $\delta q$ tends uniformly to infinity for every fixed $\delta>0$. The latter result uses the Subspace Theorem and also covers pair families with simple cyclic components in their avoidance graph. [Phase 46 rational gap laws](../phase46/w1-bc-stoneham-transfer-sol.md#4-exact-pre-clearing-laws-c1) · [Phase 46 recurrence proof](../phase46/w3-escalation-sol.md#12-recurrence-and-the-missing-estimate-in-the-gap)

Write the level-$k$ truncation as $P_k=A_k/D$. Common denominators give $A_1=1$ and $A_{k+1}=1+5\cdot3^{4q}A_k$. In particular $A_k\equiv1$ modulo 3 and 5. The rational phase $y_n=\{6^nP_k\}$ obeys $y_{n+1}=\{6y_n\}$ and produces digits by starting at $F_s=6^sA_k\bmod D$ and taking $(d_n,F_{n+1})=\operatorname{divmod}(6F_n,D)$. At $j=n+1\le q$ the scaled phase lies on a grid of spacing $1/(q3^{q-j})$, and its scaled positive tail is less than $2\cdot6^j/(5q3^{5q})$. The ratio to one grid step is at most $2\cdot6^q/(5\cdot3^{5q})$. In particular the replay checks the integer guard $2q6^{q+1}<5q3^{5q}$ (stronger by a factor of $6$) at every level, and additionally verifies direct digit agreement of $P_k$ against $P_{k+1}$ for $k\le 5$ and checks the run-length inequality $6^L\le q3^e$ on every maximal run through $k=7$. The guard holds for all $q\ge1$ by $6<3^5$ and $12\cdot6<5\cdot3^5$. Thus all gap digits used below are exact digits of $x$.

**Finite certificate.** The independent verifier evaluates $\lfloor6^b(A_k6^u\bmod D)/D\rfloor$ at a fresh modular exponentiation for each block starting at $u$ with width $b\le512$. It decodes the result in base six, including leading zeroes, and checks every digit against the remainder loop. The following signed peaks are triples $(6H_{k,d}(j)-j,j,d)$. The endpoint column records the scalar $6E_k=\max_d|6H_{k,d}(g_k)-g_k|$.

- $q=625$, $s=387$, $g_k=238$, $6I_k=38$, $6E_k=28$. Counts $(35,39,44,43,37,40)$. Positive peak $(35,115,3)$ and negative peak $(-38,116,1)$.
- $q=3125$, $s=1921$, $g_k=1204$, $6I_k=147$, $6E_k=140$. Counts $(200,185,224,184,196,215)$. Positive peak $(147,1113,2)$ and negative peak $(-141,927,1)$.
- $q=15625$, $s=9586$, $g_k=6039$, $6I_k=353$, $6E_k=261$. Counts $(1050,1025,987,1000,992,985)$. Positive peak $(353,2785,0)$ and negative peak $(-264,3474,3)$.
- $q=78125$, $s=47909$, $g_k=30216$, $6I_k=779$, $6E_k=450$. Counts $(4969,5052,5111,5030,4989,5065)$. Positive peak $(627,19713,5)$ and negative peak $(-779,24449,0)$.

The endpoint control misses the maximum at all four levels. At $q=78125$ the endpoint reports 450 and the three-quarter cutoff already reports a digit-0 deficit of 678 in the same units. The true peak exceeds both at $j=24449$. At the same level, terminal lengths 64, 256 and 1024 have maximal endpoint errors 46, 94 and 38 in units of $1/6$. The replay includes the signed vectors at all four quarter cutoffs and the terminal histograms. These measurements establish only the listed finite counts. The replay stops at $k=7$ because the regression and both controls already distinguish the explicit finite hypotheses.

## 2. Fixed rational cutoffs

**Paper proof.** For any digit $d$, set $F_{k,d}(j)=H_{k,d}(j)-j/6$. For $m\ge1$ write $j_r=\lfloor rg_k/m\rfloor$ for $0\le r\le m$. Each step of $F_{k,d}$ has magnitude at most $5/6$, and consecutive $j_r$ differ by at most $\lceil g_k/m\rceil$. Comparison with the last mesh point at or below each $j$ gives

$$
0\le \max_{0\le j\le g_k}|F_{k,d}(j)|-\max_{0\le r\le m}|F_{k,d}(j_r)|
\le \frac56\left\lceil\frac{g_k}{m}\right\rceil
\le \frac56\left(\frac q m+1\right).
$$

Consequently the GF-414 test is equivalent to $F_{k,d}(\lfloor\lambda g_k\rfloor)=o(q)$ for every fixed rational $\lambda\in[0,1]$ and each $d$. First fix $m$, take the limsup in $k$, then let $m$ tend to infinity. If some signed deviation is at least $\epsilon q$ infinitely often at moving cutoffs, take $m$ large enough to make the mesh error at most $\epsilon q/2$ for all large $k$. Some fixed $r/m$ retains that sign and at least $\epsilon q/2$ along a subsequence. The reverse implication follows by inclusion of the fixed cutoff. Since $\sum_d F_{k,d}(j)=0$, an excess also forces a deficit in another digit of at least one fifth its magnitude, with the corresponding assertion for a deficit.

**Open.** The first arithmetic step is a signed estimate for a specific digit and fixed interior cutoff, for example $F_{k,0}(\lfloor g_k/2\rfloor)=o(q)$, or a fixed-sign lower bound of order $q$ there on infinitely many levels. Simple normality needs cancellation at every fixed rational cutoff, while a single signed witness disproves it. Subtracting two estimates gives the corresponding fixed-cutoff interior range estimate. The mesh proof accesses the new quantifiers but supplies neither sign of the arithmetic estimate.

## 3. Two decompositions and their short-block laws

**Paper proof.** For $s\le n<q$ put $e=q-n$. Since $6^{q/5}<3^q$, we have $n\ge q/5$ and $e\le4q/5$. This clears the previous truncation's factor of 3 and ensures $A_k\equiv1\bmod3^e$. For $k\ge2$, define $R_n$ as the least residue of $A_{k-1}6^n(3^{q/5})^{-1}$ modulo $q/5$. Define

$$
u_n=2^n(3^e)^{-1}\bmod q,\qquad
z_n=A_ku_n\bmod q,\qquad
t_n=2^nq^{-1}\bmod3^e.
$$

All inverses are taken in the indicated modulus. CRT applied just to the new summand gives

$$
\left\{\frac{2^n}{q3^e}\right\}=\left\{\frac{u_n}{q}+\frac{t_n}{3^e}\right\},\qquad
z_n\equiv5R_n+u_n\pmod q.
$$

The second congruence follows from $A_k-1=5\cdot3^{4q/5}A_{k-1}$ and $4q/5-e=n-q/5$ (for $k\ge2$). It follows that for $k\ge2$, the old head plus the new summand and the CRT split give the same phase:

$$
y_n=\left\{\frac{R_n}{q/5}+\frac{2^n}{q3^e}\right\}
=\left\{\frac{z_n}{q}+\frac{t_n}{3^e}\right\}.
$$

Each split evolves under multiplication by 6 on the circle. In particular $6\cdot 2^n/(q3^e)=2^{n+1}/(q3^{e-1})$ even before taking fractional parts. The recurrences multiply $u_n,z_n$ and $R_n$ by 6 in their respective residue rings, and send $t_n$ to $2t_n\bmod3^{e-1}$. At clearance $t_q=0$. The head and the CRT 5-part have respective periods $q/25$ and $q/5$, since the order of 6 modulo $5^a$ is $5^{a-1}$. In particular translating by $q/5$ wherever both starts are in the gap fixes both periodic components. On that overlap the difference $y_{n+q/5}-y_n$ modulo 1 equals $(6^{q/5}-1)t_n/3^e$ modulo 1. At the same start $n$ on the next truncation the phase change modulo 1 is the next summand multiplied by $6^n$. At the same distance $e\ge1$ before clearance on consecutive levels, the newer $t$ is the older $t$ times $2^{4q}5^{-1}$ modulo $3^e$, whenever both starts are in the gaps. These identities follow by substitution into the exact recurrence and give no independent sample of the transient coordinate.

For $0<m\le e$ set $W=\lfloor6^m t_n/3^e\rfloor$. The exact short-block identity is

$$
t_{n+m}=2^m t_n-3^{e-m}W.
$$

- **Modulo powers of 3.** For $1\le a\le e-m$, $t_{n+m}\equiv2^m t_n\bmod3^a$. Each $t$ is a unit while its modulus is positive. For a fixed $a$ the low residue has period $2\cdot3^{a-1}$ on the portion of the gap where that modulus survives. For an odd lag the truncated 3-adic valuation of the difference is zero. For an even lag it is $\min(a,1+v_3(m/2))$, by lifting $4^{m/2}-1$. The low residue and $z_n\bmod5^b$ visit the Cartesian product of their cycles on any full common period contained in the surviving portion, since the two periods are coprime.
- **Modulo powers of 2.** $t_{n+m}\equiv-3^{e-m}W\bmod2^m$. Thus $\min(m,v_2(t_{n+m}))=\min(m,v_2(W))$, using $v_2(0)=\infty$. The wrap controls the low dyadic digits.
- **Modulo powers of 5.** $t_{n+m}\equiv2^m t_n-3^{e-m}W\bmod5^a$ for each $a$. Hence the carry is visible from the two $t$ residues modulo $5^a$, and conversely it determines the new residue given the old one. This is separate from the autonomous 5-adic cycle of $z_n$.

**Finite certificate.** At every measured start in the four regression gaps, the replay verifies the two phase reconstructions as integer equalities and checks their digit against both independent streams. It bins each coordinate into its six equal real intervals, with one table for $(z_n/q,t_n/3^e)$ and one for the old head and wrapped new layer. For cell counts $c_{ij}$, row and column totals $r_i,c_j$ and $N$ starts, the reported total variation distance from the empirical product is $\sum_{ij}|Nc_{ij}-r_ic_j|/(2N^2)$. The respective CRT and layer distances were

- at $q=625$, $13048/113288$ and $14014/113288$;
- at $q=3125$, $132826/2899232$ and $172960/2899232$;
- at $q=15625$, $1741506/72939042$ and $1367662/72939042$;
- at $q=78125$, $21331118/1826013312$ and $26427726/1826013312$.

The last level has CRT wrap count 15214 and head-plus-layer wrap count 14961 out of 30216. Its 3776 complete width-eight transient blocks ending before clearance have terminal $t$ counts $(699,791,760,751,775)$ modulo 5, and truncated $v_2$ counts $(1932,951,428,213,121,71,27,17,16)$ in bins 0 through 8. The difference between the terminal and initial $t$ has 3-adic valuation one for every checked block with terminal $e\ge2$.

**Paper proof (limit of the six-bin test).** Uniform continuous marginals and a uniform leading-bin table can coexist with a digit bias in the circle sum. Let $a,b$ be independent uniform integers in $[0,5]$ and let $U$ be independently uniform in $[0,1)$. Use coordinates $(a+U)/6$ and $(b+V)/6$, where $V=\{1/2-U\}$ if $a+b\equiv0\bmod6$, and $V=\{-U\}$ otherwise. Both marginals are uniform and all 36 leading-bin cells have weight $1/36$. The carry $\lfloor U+V\rfloor$ is one almost surely outside the special cells and is zero with probability $1/2$ inside them. The sum modulo 1 has digit-0 mass $1/4$ and digit-1 mass $1/12$. Thus even exact uniformity at this resolution leaves the carry term undetermined. Finer joint real bins with vanishing atom mass near the sum boundaries, or direct estimates of the diagonal-strip indicators, would control the digit law.

## 4. Terminal runs and residue-preserving controls

**Paper proof (effective terminal digit changes).** For any $k\ge1$ and $s_k\le u<v\le q$, let $C(u,v)$ count adjacent digit changes with both starts in $[u,v)$. Then

$$
3^{1+C(u,v)}\ \ge\ \frac{2(q-u)+3k}{2(q-v)+3k}.
$$

In particular for any integer $1\le M\le g_k$ the terminal suffix satisfies

$$
C(q-M,q)\ \ge\
\left\lceil\log_3\left(1+\frac{2M}{3k}\right)\right\rceil-1 .
$$

To prove this, take a constant run of length $L$ starting at $n$ in the interval, with digit $d$. The base-six cylinder for $d^L$ contains $d/5$. Hence $|y_n-d/5|\le6^{-L}$. The number $d/5$ is on the grid with denominator $q3^e$, but it differs from $y_n$ because the latter has reduced denominator $q3^e$ and $e\ge1$. Their distance is at least $1/(q3^e)$, so $6^L\le q3^e$. From $5^k<6^k$ and $3^3<6^2$ it follows that $L<k+2e/3$. If $e'$ is the distance to clearance after that run, then $2e'+3k\ge(2e+3k)/3$. Apply this to the maximal constant runs of the restricted digit string and multiply the inequalities, including the two possibly clipped runs. The number of runs is $1+C(u,v)$.

Keeping the exact coefficient in $L\le\log_6 q+\theta e$ improves the terminal bound. Set $c=\log_3 q$, so $e'+c\ge(1-\theta)(e+c)$ for each run. Iterating gives

$$
C(q-M,q)\ \ge\
\left\lceil\frac{\log(1+M/c)}{\log(1/(1-\theta))}\right\rceil-1 .
$$

For fixed $\delta>0$, terminal suffixes of length $M\ge\delta q$ therefore have at least $\log q/\log(1/(1-\theta))-O_\delta(\log k)$ changes ($\Theta(k)=\Theta(\log q)$ changes). The bound uses only the reduced denominator and the tail guard. For intervals where both endpoint distances to clearance are proportional to $q$, the ratio stays bounded so this terminal bound is silent there, and GF-418 remains the source of the divergent interior count. A period-$p$ run also obeys $6^L\le(6^p-1)q3^e$ by comparison to the infinite repeating word. Its reduced denominator is prime to 3, so the same grid separation argument applies. Frequencies of the individual digits remain open. [Context on digit-change estimates in different bases](https://irma.math.unistra.fr/~bugeaud/travaux/BasesdiffDEF1.pdf)

**Paper proof (sharp obstruction with a fixed true suffix).** Fix a gap start $n$, its actual $z_n$, and the actual residue of $t_n$ modulo $3^a$ for any $1\le a\le e=q-n$. Among unit numerator comparison models, the allowed phases are a translate of a grid with exactly $3^{e-a}$ points, spaced $3^{-(e-a)}$ on the circle. Indeed $t$ ranges over the lifts of the fixed unit class and changing $t$ by $3^a$ adds $3^{a-e}$ to the phase. Every point is obtained by taking its reduced numerator modulo $q3^e$ and multiplying by the inverse of $2^n$ in that ring to recover a model numerator. This preserves the actual numerator modulo $q$ and $3^a$. All the resulting models agree exactly with the true phase at shift $n+e-a$, because $6^{e-a}3^{a-e}$ is an integer. Accordingly they share the entire last $a$ digits of the rational gap and the whole following cleared orbit.

Every width-$L$ word is attained at $n$ if and only if $6^L\le3^{e-a}$, i.e., $L\le\theta(e-a)$, which covers gap cutoffs $\lambda\le\theta(1-a/e)$. In that range each half-open cylinder has width at least the grid spacing. Above the threshold there are more cylinders than allowed points. For $n=s_k$ and $a=\lfloor e/2\rfloor$ at large $k$, this gives a common true suffix of length $\lfloor e/2\rfloor$ and allows an arbitrary initial prefix of length $L=\lfloor\theta(e-a)\rfloor\approx0.3066\,e$ (covering cutoffs $\lambda<\theta/2\approx0.3066$), including runs of 0 or 5 and a balanced repetition of 012345. To reach the gap midpoint $\lambda=1/2$, take $a\le\lfloor(1-1/(2\theta))e\rfloor\approx0.184\,e$, leaving a macroscopic true suffix of $\approx18\%$ of the gap while leaving both signs of the midpoint discrepancy undetermined. Thus the full periodic component, fixed low ternary digits and a macroscopic exact terminal suffix (of proportion $a/e < 1 - \lambda/\theta$) together leave both signs of the discrepancy at cutoff $\lambda$ undetermined for this class of comparison models. The Stoneham recurrence fixes the specific lift that must be studied.

**Finite certificate.** At $q=78125$ the comparison check keeps 15108 terminal digits ($a=\lfloor e/2\rfloor$) and constructs lifts for all-zero, all-five and balanced prefixes of width 9263 ($9263/30216\approx0.3066$). Exact CRT congruences, the unit conditions, the three target cylinder integers, and agreement at the start of the common suffix are checked. The true gap starts with 55420155.

## 5. Estimates tried and the next target

**Paper proof (negative estimates) and heuristic remarks.**
- Completing the 5-adic orbit controls the periodic coordinate. The mixed sum at a fixed cutoff is $\sum_{n=s}^{s+\lfloor\lambda g_k\rfloor-1}\exp(2\pi i h z_n/q)\exp(2\pi i h t_n/3^{q-n})$. Its weight moves at every step (heuristic remark: Fourier completion only in the 5-part lacks a known bound on that weight's twisted coefficients). Completing instead in the initial real modulus $q3^{g_k}$ and using Parseval and Cauchy–Schwarz for distinct powers of six gives the generic bound $\sqrt{q3^{g_k}J}$ for a sum of length $J$. Distinctness holds up to clearance because the powers have distinct 3-adic valuations in that range. The resulting bound exceeds the trivial $J$ on a macroscopic gap.
- Ordinary shift differencing at lag $\ell$ replaces $h$ in each lag correlation by $h(6^\ell-1)$, since $y_{n+\ell}\equiv6^\ell y_n\bmod1$. The new multiplier is still prime to 3 when $h$ is, and lag $q/5$ merely removes the periodic coordinate. This computation gives another incomplete transient sum at the same scale.
- The digit-mass telescope gives one linear statistic. The leading-bin counterexample shows the separate limitation of a carry estimate based solely on coarse product counts. The sharp lift obstruction applies even when low 3-adic data and the true terminal word (of proportion $a/e < 1 - \lambda/\theta$) are known. To obtain a digit-frequency estimate from carries, one needs control of the actual $2^nq^{-1}\bmod3^{q-n}$ near the moving boundary set, jointly with the 5-part.
- A terminal range with $e=O(\log q)$ contributes only $O(\log q)$ to any gap discrepancy. The terminal run bound helps on much longer suffixes (giving $\Theta(\log q)$ changes), while allowing $o(q)$ exceptional starts and leaving any prospective positive linear-frequency bound unresolved.

**Conditional.** Cancellation of each nonzero mixed harmonic over every fixed rational cutoff is sufficient for all fixed word frequencies there, by the circle equidistribution criterion and the finite word boundaries. The mesh argument applies to each word as well. This is a sufficient route to full normality. For the weaker one-digit objective a signed estimate for one actual diagonal strip at a fixed interior cutoff is the immediate target, with both an $o(q)$ bound and a subsequential $\Omega(q)$ one-sided deviation as mathematical possibilities.

## Milestone Checkpoint Card

- Base commit `8842c2b25c97c1c841d6f6d3b1a3a407519e8e3a`, branch `research/phase-47-cross-radix-digit-laws`.
- **Open statement.** For every $d\in\{0,\ldots,5\}$ and every rational $\lambda\in[0,1]$, $q^{-1}F_{k,d}(\lfloor\lambda g_k\rfloor)\to0$ as $k\to\infty$. Equivalently the moving gap-prefix maximum divided by $q$ tends to zero for every digit. A fixed $d,\lambda$ and sign with positive normalized limsup of that signed deviation disprove simple normality.
- **Best established steps.** The fixed mesh has error at most $\frac56\lceil g_k/m\rceil$. Terminal suffixes of length $M$ force at least $\lceil\log_3(1+2M/(3k))\rceil-1$ changes ($\Theta(\log q)$ on macroscopic suffixes). The exact fixed-suffix lift threshold is $6^L\le3^{e-a}$ (covering cutoffs $\lambda\le\theta(1-a/e)$, including the midpoint $\lambda=1/2$ for $a\le(1-1/(2\theta))e\approx0.184\,e$). The four regression rows and the signed, joint-phase, $P_{k+1}$-guard, maximal-run, and suffix measurements are finite certificates.
- **Failed estimates.** 5-adic orbit completion leaves a transient weight, full-modulus completion loses an exponential factor, and elementary differencing preserves the transient denominator. Endpoint and leading-bin controls miss interior errors or the carry term, respectively.
- **Files and exact replay.** [Research note](w1-a1-stoneham-residues-sol.md) · [Replay script](../../scripts/phase47_a1_stoneham_residues_sol.py). From the repository root run `python scripts/phase47_a1_stoneham_residues_sol.py` and `python -O scripts/phase47_a1_stoneham_residues_sol.py`. Both exit 0 with identical stdout and empty stderr. The script has zero float operators, literals or constructors, and zero assertions.
- **Wave 2 mathematical action.** At the fixed midpoint, use the actual quotient $2^nq^{-1}\bmod3^{q-n}$ to bound the count of hits of a digit-0 diagonal strip with its jointly evolving $z_n$. A signed fixed-cutoff bias witness must control the carry on the same actual representatives. A bound at cutoff $\lambda$ that uses just a cleared coordinate, prescribed low ternary digits and a true terminal suffix of proportion $a/e < 1 - \lambda/\theta$ (e.g. $a \le 0.18\,e$ for the midpoint $\lambda=1/2$) would also hold in the explicit comparison class, where arbitrary macroscopic prefix words occur.

Cross-model review is not independent human peer review.
