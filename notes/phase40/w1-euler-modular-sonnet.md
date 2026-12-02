# W1-J-Sonnet: Euler's square, higher Euler powers, weight-one prime subseries and the Euler/modular publication dossier

**Phase 40, Wave I, Independent Dual Track J (Sonnet).** Written without reading the Astra Track J output. Base commit `9ca1247`. Cross-model review is not independent human peer review. No literature search beyond the repository records was performed: every statement about prior art below comes from repository notes or from the author's recollection and is flagged where it is unverified. A search that finds nothing would not establish novelty.

**Revision (R1-Sol repairs J1–J5).** The window identity of Prop. 3.2 now uses the exact left-boundary-clipped weights (the raw weights $H-h$ were wrong; counterexample $U=\{0,1,2\}$, $H=2$); the Serre classification is stated for positive even powers only, with $r=10,14,26$ credited to Serre §§2.5–2.7 and the tests reported as finite replications; the predecessor/successor symmetry and the sharpness claims are scoped to the averaged inequalities (GF-74 F1.2 for $K>7/4$); the sieve local-density bookkeeping is replaced by an explicit one-dimensional product; and the transition-density comparisons, the $E^{26}$ label and the gap/coefficient order statements are corrected. The verifier's AST audit is script-local and does not cover the transitive standard-library closure (`fractions.py` contains floating-point constants and mixed-number fallback paths, and `math`/`_decimal` are in the closure); only `int`/`Fraction` operands are used, which do not reach those paths, but the audit does not certify that.

**Net outcome in one paragraph.** The unconditional binary digit-frequency enclosure of $E_2^2$ was **not improved**: it stays $[c_*,1-c_*]$ with $c_*>0.114825295084$. What the note proves instead is (i) an exact anatomy of why the number is $0.1148\ldots$ and what level of distribution would move it (§2); (ii) a two-sided barrier and an exact pair-gap identity showing that successor sieving, left-endpoint signs and Bonferroni orders do not help (§3); (iii) a finite replication (through $q^{2000}$) of Serre's global support results for $E^{10},E^{14},E^{26}$ (Serre §§2.5–2.7) together with the observation that the nine deletions inside the $E^{26}$ union are squares whose prime factors are all $\equiv-1\pmod{12}$ (§5); (iv) **sharper unconditional stretch thresholds** for the non-normality of the CM prime subseries and for the Euler-power dichotomy, down from $47,93,139$ / $277,370,416$ to as little as $6,12,18$ / $35,47,52$ (§6–7); (v) a **new two-sided frequency theorem** for the prime Fourier subseries of the weight-one form $\eta(12\tau)^2$, with lower digit frequency $1/16$ (§8); and (vi) the requested publication dossier (§11).

## 0. Structured header

| Item | Content |
| --- | --- |
| **Exact mathematical target** | (T1) Higher sign-conditioned gap mass and tighter unconditional binary frequency enclosures $[f_1^-,f_1^+]$ for $\mathcal E_2^2=\prod_{n\ge1}(1-2^{-n})^2$ (and $\mathcal E_b^2$). (T2) Digit-distribution theorems for $\mathcal E_b^r$, $r\in\{4,6,8,10,14,26\}$, within Serre's list $\{2,4,6,8,10,14,26\}$ of lacunary *even* powers (Serre's classification concerns positive even powers; $r=1,3$ are the known odd examples and the other odd exponents are not classified there). (T3) Weight-one and higher-weight modular/theta classifications or sharp barriers. (T4) A publication assessment of the whole Euler program. |
| **Established inputs** | GF-04 (Lean-supported: $E_b^3\in K_b$, disjunctive, $0^L,(b-1)^L$ frequency $1/2$; $E_b^2\in K_b$), GF-16/17/20 (rational scalings, iterated derivatives, flagship laws), GF-29/43 (gap identity $f_{0^L}=W_+/N+o(1)$; $1/(3\pi)$), GF-53 (class $\mathfrak B(K)$, sharpness, thresholds $47,93,139$ / $277,370,416$), GF-74 ($c_*\in[0.114825295084,0.114825295086]$), GF-196 (BA-75…79 barriers); external: Serre 1985, Martin 1996, Murty–Petersen 2013 Thm 0.2, Matomäki–Radziwiłł (arXiv:2007.04290) Cor. 1.2(ii), Iwaniec 1980, Selberg/Bombieri–Davenport pair sieves, BBCP 2004. |
| **Current decisive obstruction** | For $E_2^2$ every argument built from the support/sign/gap-moment inputs gives exactly $1/(4K)$ with $K=K(A,\theta)$ (GF-53 D1.3, D1.4). $K_*=1/(4c_*)=2.17722061861\ldots2.17722061865$ splits as the level factor $2^{3/4}$ (Bombieri–Vinogradov barrier at $X^{1/2}$) times a sieve factor $1.294\ldots1.295$ (dimension-$3/4$ $\beta$-sieve). Neither factor can move without a new level of distribution or a lower-bound sieve for predecessor correlations (§2). For $E^r$, $r\ge4$, coefficients of size $n^{(w-1)/2}$ overlap for every fixed stretch; only prime subseries are accessible. |
| **Proposed method** | (a) Quantify the obstruction exactly (level table, ideal-sieve benchmark). (b) Replace the pair bookkeeping $\sum_{h\le H}\mathfrak S(h)\le H$ in the isolation count of GF-53 D4.1 by exact sums over *split-class shifts only* ($6\mid h$ or $4\mid h$), then by arithmetic-progression-restricted sieves, then by the dimension-one Bombieri–Davenport sieve. (c) Apply the first-order gap method to the *prime* subseries of the weight-one form, where endpoints are primes. |
| **Independent alternative** | Congruence-class splitting of the sieve (rather than of the signs), and exact window inclusion–exclusion instead of Hunter/Lasserre-type moment bounds. Neither uses the Astra route. |
| **Weakest sufficient new theorem** | For $E_2^2$: a Bombieri–Vinogradov-type estimate for the sign-selected endpoint measures at level $\theta>0.5600$ with the same $\beta$-sieve gives lower frequency $>1/8$; $\theta\ge0.8218$ gives $1/6$; $1/5$ needs $\theta>1$ and is out of reach of this sieve even under Elliott–Halberstam (§2, Table 2). For full $E(2^{-k})^r$, $r\ge4$: a direct estimate that a positive proportion of prime-index windows of length $\asymp\log X$ contain no other supported index (this is the one missing input for extending §6 to the full value; heuristically false, §7). |
| **Evidence classification** | **Paper proof:** Prop. 2.1(i), Thm 3.1, Prop. 3.2, Lemma 6.2, Thm 6.1, Cor. 6.4, Thm 8.1 (given the external inputs). **Lean-supported paper proof:** none new; prior items GF-04, GF-16, GF-17, GF-20 are cited with their Lean scope. **Finite certificate:** every table in §2, §3, §5, §6, §8 (exact `int`/`Fraction`, §10). **External input:** Serre 1985; Martin 1996; Murty–Petersen; Matomäki–Radziwiłł; Iwaniec; Selberg/Halberstam–Richert; Bombieri–Vinogradov; Bombieri–Davenport. **Conditional:** the level-$\theta$ and $\beta$-sieve gains of Table 1. **Open:** $E_2^2$ simple normality and disjunctivity; every digit law for full $E^r$, $r\ge4$; exact further cancellation inside the $E^{26}$ union (Serre §2.7 gives the decomposition and its two zero conditions; the finite replication here does not settle the exact zero set). |

**Results.**

| # | Statement | Label | Objective |
| --- | --- | --- | --- |
| J1 | Exact slack decomposition of $c_*$; level thresholds $\theta_\tau$; benchmark ceilings | Paper proof + Finite certificate | 3 |
| J2 | Successor-sieve inputs and left-endpoint signs are blind for the *averaged* inequalities: first-order limit stays $1/(4K)$ | Paper proof + Finite certificate | 4 |
| J3 | Exact boundary-clipped window / inclusion–exclusion identity behind class $\mathfrak B$ | Paper proof + Finite certificate | 4 |
| J4 | Finite replication of Serre's support results for $E^r$, $r\in\{2,\dots,26\}$ even in his list ($10,14$: Serre §§2.5–2.6; $26$: §2.7, two CM components); nine deletions in the $E^{26}$ union are squares with all prime factors $\equiv-1\pmod{12}$ | Finite certificate + External input | 1, 4 |
| J5 | Sharper isolation thresholds: $C_0=32,16,8$ in place of $64$ | Paper proof + External input | 2, 3 |
| J6 | Dichotomy for $E(2^{-k})^r$, $r=4,6,8$ from $k\ge35,47,52$ | Paper proof + External input | 2, 4 |
| J7 | Weight-one prime subseries of $\eta(12\tau)^2$: digit frequencies in $[1/16,15/16]$ | Paper proof + External input | 3 |
| J8 | Publication dossier | Assessment | — |

Notation as in GF-29/43/53: $E(q)=\prod_{j\ge1}(1-q^j)$, $a(n)=[q^n]E^2$, $s=\operatorname{sgn}a$, support $0=m_0<m_1<\cdots$, $g(m_i)=m_i-m_{i-1}$, $S\sim\rho N$ with $\rho=C_\eta(\log N)^{-3/4}$, $W_\sigma=\sum_{s(m_i)=\sigma}g(m_i)$, $D_N,K_2,M_2$ as in GF-43.

## 1. What was read and what is taken as given

The Euler-square chain (all binary, all written proofs): GF-29 gives $f_{0^L}=W_+/N+o(1)$, $f_{1^L}=W_-/N+o(1)$, $f_{0^L}+f_{1^L}=1+o(1)$; GF-43 proves $\liminf W_\sigma/N\ge1/(3\pi)$ by sign-selected single endpoints plus a predecessor Selberg sieve; GF-53 D1.1–D1.4 shows this is the exact output of class $\mathfrak B(K)$ and that a signed model satisfying all inputs attains $1/(4K)$; GF-74 replaces Selberg's constant by Iwaniec's $\beta$-sieve at $\kappa=3/4$ and certifies $c_*$. The higher-power chain: GF-27/43 (prime subseries of $\eta(6\tau)^4,\eta(4\tau)^6,\eta(3\tau)^8$ via NAF weight), GF-53 D4.0–D4.3 ($K_2=M_2$, $D^+\le1-\min(1/4,\tau/2)$, isolation thresholds, dichotomy). The sparse regime ($E_b$, $E_b^3$, iterated derivatives, rational scalings) is closed in GF-04, GF-16, GF-17, GF-20; this note does not duplicate it.

**Radix remark (reduction, not re-proved here).** The gap identity only uses that the digits of $\sum a(n)b^{-n}$ in a long gap are $0$ (next coefficient positive) or $b-1$ (negative), with $O(\sum\log_b|a(m_i)|)$ exceptional positions. So the same $W_\pm$ govern $f_{0^L}$ and $f_{(b-1)^L}$ in every radix $b\ge2$, and the enclosure $[c_*,1-c_*]$ plausibly holds for both in every radix (GF-20(4) records positive lower frequencies in every radix with the older constants). For $b\ge3$, $E_b^2\in K_b$ already forces $f_0+f_{b-1}\to1$, hence simple non-normality; the content is entirely binary.

## 2. The decisive obstruction for $E_2^2$, reconstructed exactly

By GF-53 D1.3(b), class $\mathfrak B$ with a dimension-$3/4$ upper sieve of constant $A$ (upper function $A s^{-3/4}$ on its initial branch) and remainder level $X^{\theta}$ gives

$$
K(A,\theta)=\frac{A\,\Gamma(1/4)}{4e^{3\gamma_E/4}}\,\theta^{-3/4},\qquad
\liminf_N\frac{W_\sigma}{N}\ \ge\ \frac1{4K(A,\theta)} .
$$

Writing $K_{\rm ref}(\theta)=\theta^{-3/4}$ for the value at which the predecessor density would equal the Hardy–Littlewood-type expectation at level $1$ (so $K_{\rm ref}(1)=1$), the output depends on two numbers only: the level $\theta$ and the ratio $K(A,\theta)/K_{\rm ref}(\theta)$.

### Proposition 2.1 (exact anatomy of $c_*=0.1148\ldots$)

**Paper proof for (i); Finite certificate (exact `Fraction` enclosures) for all numerics; (iii) is Conditional.**

(i) $3\pi/4=\bigl(\tfrac{3\pi\sqrt2}{16}2^{3/4}\bigr)\cdot2^{3/4}$ (since $\sqrt2\cdot2^{3/2}=4$). Hence for Selberg's constant, $K_{\rm Sel}=2.3561\ldots2.3562$ factors as the level factor $2^{3/4}$ times a sieve factor in $(1.401,1.402)$.

(ii) For the $\beta$-sieve, $K_*=1/(4c_*)\in[2.17722061861,2.17722061865]$ (it contains GF-74's tighter $[2.17722061862,2.17722061865]$), the ratio $K_*/K_{\rm Sel}=A_{3/4}/A_{\rm Sel}\in(0.9240,0.9241)$, and the sieve factor $K_*/2^{3/4}\in(1.294,1.295)$. Also $c_*/(1/(3\pi))\in(1.0822,1.0823)$.

(iii) *Conditional/diagnostic.* The table lists $c=1/(4K)$ at the stated level; the "benchmark" rows are not attainable by any known sieve and serve only to show where the slack sits.

**Table 1.** Slack decomposition (all entries certified by rational enclosures).

| sieve | level $\theta$ | $K$ | $1/(4K)$ | $K/\theta^{-3/4}$ | label |
| --- | --- | --- | --- | --- | --- |
| Selberg | $1/2$ | $3\pi/4\approx2.3562$ | $1/(3\pi)=0.106103$ | $1.401$ | GF-43, Paper proof |
| $\beta$, $\kappa=3/4$ | $1/2$ | $2.17722061861\ldots65$ | $0.1148252950\ldots$ | $1.294$ | GF-74, Paper proof |
| Selberg | $1$ | $1.4010$ | $2^{3/4}/(3\pi)\in(0.1784,0.1785)$ | $1.401$ | Conditional (level 1) |
| $\beta$ | $1$ | $1.2946$ | $2^{3/4}c_*\in(0.1931,0.1932)$ | $1.294$ | Conditional (level 1) |
| benchmark | $1/2$ | $2^{3/4}=1.6818$ | $2^{-11/4}\in(0.1486,0.1487)$ | $1$ | diagnostic only |
| benchmark | $1$ | $1$ | $1/4$ | $1$ | diagnostic only |

**Reading.** There are two independent sources of slack. (a) *Level:* the factor $2^{3/4}=1.682$ comes from the large-sieve barrier at $X^{1/2}$ for the Frobenius-class equidistribution of the selected endpoints (Murty–Petersen/Bombieri–Vinogradov). (b) *Sieve:* the factor $1.294$ is what a dimension-$3/4$ upper sieve loses at $s=1$. A heuristic explanation (not a theorem): the sifted set at the sifting limit $X^{1/2}$ contains, besides the support, all integers $\ell u$ with exactly one prime $\ell\in\mathcal P$ above $X^{1/2}$; removing them needs a lower-bound sieve for the binary problem $l-12h=\ell u'$, which meets the parity barrier. The class-$\mathfrak B$ ceiling with a perfect sieve at every level is $1/4$ (GF-53 D1.3), strictly below the $1/2$ of simple normality.

**Table 2.** Level needed by the $\beta$-sieve constant to reach a target $\tau$ (least $\theta$ on the grid $10^{-4}$ with $(2\theta)^{3/4}c_*\ge\tau$, tested through fourth powers; the grid point just below fails even for the upper end of the $c_*$ enclosure).

| target $\tau$ | $1/8$ | $1/7$ | $1/6$ | $1/5$ | $1/4$ |
| --- | --- | --- | --- | --- | --- |
| $\theta_{\min}$ | $0.5600$ | $0.6691$ | $0.8218$ | $1.0479$ | none $\le1.2$ |

So a level of distribution of only $0.56$ for the sign-selected measures would already give $\tau>1/8$ with the existing sieve, whereas $1/5$ is out of reach even under Elliott–Halberstam. This is the exact sense in which GF-53's remark "any gain must come from $A$ or $\theta$" is quantitative.

## 3. Two-sided barrier and the exact pair-gap identity

GF-53 D1.4 constructs a signed model $(U^*,s^*)$ ($K>9/4$) satisfying (a) support and sign asymptotics, (b) equidistribution of both signs modulo every $q$, (c) averaged predecessor bounds with constant $K$, (d) gap moments, with $W_+/N\to1/(4K)$. One may ask whether *also sieving for a successor*, or conditioning on the sign of the **left** endpoint, supplies extra information.

### Theorem 3.1. Successor inputs are blind

**Paper proof, objective 4; Finite certificate.** The model of D1.4 satisfies the time-reversed hypotheses (c′): for each sign $\sigma$ of the *left* endpoint, the **averaged** successor counts $Q^\sigma_h=\#\{m:s(m)=\sigma,\ m+h\in U^*\}$ obey the same uniform and triangular bounds with the same $K$ (these are averages over $m$ and over $h\le H$, exactly as in D1.4(c)). Consequently no argument that combines *averaged* predecessor and successor upper sieves, with sign conditioning at either endpoint, can exceed $1/(4K)$.

**Scope.** The statement concerns the *averaged* one-sign-at-a-time inequalities. It says nothing about the *pointwise* prime-pair bounds used in §8: the fixed-long-gap construction has a pointwise spike of order $S_-$ at $h=L$ (every long gap contributes a pair at exactly that distance), so it cannot be used to claim optimality for the pointwise bounds $P_h^\sigma\le(\Lambda/8+o(1))S(h)N/\log^2N$. Sharpness at a given $K$ is available from GF-53 D1.4 for $K>9/4$ only; for Iwaniec's $\beta$-sieve constant $K_*\approx2.177<9/4$ one uses GF-74 Theorem F1.2, which extends the same construction to all $K>7/4$ (retaining the exact $-mL$ term), and transfers the reflection argument below unchanged.

*Proof.* In the model the gap attached to a $+$ endpoint is uniform on $\{1,\dots,H_*\}$ and that attached to a $-$ endpoint is $L$, alternately. The distances from a $+$ endpoint to its successors are $L,\,L+g_1,\,2L+g_1,\,2L+g_1+g_2,\dots$, which is exactly the predecessor chain of a $-$ endpoint; the successors of a $-$ endpoint form the predecessor chain of a $+$ endpoint. So, for the homogeneous alternating renewal process, the *laws* of the successor distance chain of each sign equal the laws of the predecessor distance chain of the other sign, hence the expected successor counts equal the expected predecessor counts with signs exchanged, and the inequalities proved in D1.4(c) apply to the expectations. In the pasted dyadic-block realization the empirical averages follow the expectations by the same strong-law/concentration argument as in D1.4(c) at each fixed scaled $t=\rho H$, with a boundary correction of $O(H)$ endpoints per block junction, which is negligible because $H\asymp t/\rho$ while the blocks are dyadic and $N\rho^3\to\infty$. $\square$

The verifier builds the four chains independently from the alternating gap sequence (not by symmetry), checks that the successor array of each sign equals the predecessor array of the other for every distance up to $2016$, and checks the uniform and triangular inequalities for $K=113/48$ ($H_*=60$, $L=252$) on every $H<180$, the grid $180,187,\dots,2014$ and $H=2016$: **3,544 exact inequalities**.

### Proposition 3.2. Exact window identity (Bonferroni is class $\mathfrak B$)

**Paper proof; Finite certificate.** Let $U=\{0=m_0<m_1<\dots<m_S=m_{\rm last}\}\subset[0,N]$, where the **sentinel $0\in U$** is the left endpoint of the first gap, let $g_i=m_i-m_{i-1}$ $(i\ge1)$, fix $H\ge1$ and put $C_n=\#(U\cap(n,n+H])$ for $0\le n<m_{\rm last}$. Then

$$
\sum_{i\ge1}\min(g_i,H)=\#\{0\le n<m_{\rm last}:\ C_n\ge1\}=\sum_{j\ge1}(-1)^{j-1}\sum_n\binom{C_n}{j},
$$

and the first two sums are exactly

$$
S_1:=\sum_nC_n=\sum_{\substack{m\in U\ m\ge1}}\min(m,H),\qquad
S_2:=\sum_n\binom{C_n}2=\sum_{\substack{a<b\ \text{in}\ U,\ a\ge1\ b-a<H}}\max\bigl(0,\ a-\max(0,b-H)\bigr).
$$

The window domain starts at $n=0$, so points and pairs near the left boundary lie in fewer windows than in the interior (where a pair at distance $h$ has weight $H-h$ and a point has weight $H$). The raw replacements $S_1\to HS$ and $S_2\to\sum_{h<H}(H-h)P_h$ are therefore **not identities**. *Counterexample.* $U=\{0,1,2\}$, $H=2$: the window counts for $n=0,1$ are $(2,1)$, so $S_2=1$, while the two adjacent pairs have raw weight $H-h=1$ each, total $2$. Dropping the pair that contains $0$ does not repair this in general, since later pairs with $b<H$ are clipped as well. The raw sums differ from the exact ones by at most
$$
0\le HS-S_1=\sum_{m\in U,\ m<H}(H-m)\le\tfrac12H(H-1),\qquad
0\le\sum_{h<H}(H-h)P_h-S_2=\sum_{a<b<H}(H-b)\le\tfrac12H^3 ,
$$
(where $S$ counts $m\ge1$ and $P_h$ all supported pairs, including those with $a=0$). For a fixed $H$ these are $O(1)$, and for $H=\lfloor t/\rho\rfloor$ with $\rho=C_\eta(\log N)^{-3/4}$ they are $O((\log N)^{9/4})=o(N)$, so the boundary terms do not affect any limit in §2 or §8; the first-order inequality of GF-53 D1.3 is exactly the two-term Bonferroni **lower** bound $\sum\min(g_i,H)\ge S_1-S_2$, and the one-term Bonferroni **upper** bound is $\sum\min(g_i,H)\le S_1\le HS$.

*Proof.* The index $n$ lies in exactly one interval $[m_{i-1},m_i)$ with $i\ge1$, and $C_n\ge1$ iff $m_i-n\le H$; this gives $\min(g_i,H)$ values of $n$ in that interval (layer cake), and $\mathbf 1[C_n\ge1]=\sum_{j\ge1}(-1)^{j-1}\binom{C_n}{j}$. A point $m\ge1$ lies in the windows with $\max(0,m-H)\le n\le m-1$, i.e. in $\min(m,H)$ of them. A pair $a<b$ with $b-a<H$ lies in the windows with $\max(0,b-H)\le n\le a-1$, i.e. in $\max(0,a-\max(0,b-H))$ of them; pairs with $a=0$ contribute $0$. For $b\ge H$ this weight is $H-(b-a)$, and for $b<H$ it is $a$, which is smaller than $H-(b-a)$ by $H-b$; summing over the at most $\binom H2$ pairs with $b<H$ gives the second bound. $\square$

On the support of $E_2^2$ through $6000$ the verifier checks the identity, the full inclusion–exclusion sum, the exact clipped $S_1$ and $S_2$, both Bonferroni brackets and the two boundary bounds for $H\in\{1,2,3,5,8,13,21,34,55\}$ (**90 exact assertions**), and the counterexample $U=\{0,1,2\}$. It tests actual window counts and inequalities and never asserts the raw pair replacement. **Finite measurement:** the raw-weight minus exact pair-term defect through $6000$ is $0,1,4,20,77,276,973,3562,13673$ for these $H$, within the proved $H^3/2$. $S_+=1259$, $S_-=1249$, $\sum s\,g=61$ through $6000$, reproducing Phase 25/26. By GF-53 D2.3, truncations of higher order need lower bounds for correlations with a support factor left of the signed endpoint; no such lower bound is available.

## 4. Attack ledger for $E_2^2$

Each method named in the assignment is tested against the barrier; none moves $c_*$.

| Method | What it can deliver | Why it does not improve $c_*$ |
| --- | --- | --- |
| CM arithmetic of $\eta(12\tau)^2$ (sign = Frobenius class; Bauer non-congruence) | one-point and small-modulus signed tests (GF-43 Cor. 1.1) | signed-leftmost correlations vanish in a model with $\Phi=1/2$ (GF-53 D2.1); unweighted balance does not give weighted balance (D1.6). The dilation $m\mapsto13m+1$ reverses every sign ($13=4\cdot1^2+9\cdot1^2$) and preserves $U$, but sends a gap $[m,m']$ to $[13m+1,13m'+1]$, which contains on average $\asymp13\rho(m'-m)$ other supported indices: no gap transfer. |
| Congruence-class splitting | finer residue classes in the *sieve* (used in §6) or of the signs | the gap functional $\sum s\,g$ is not periodic; D1.6 gives exact stationary models with every residue class balanced and $\Phi=1/2$. |
| Short-interval theory (Matomäki–Radziwiłł, Selberg–Delange) | cancellation of $\sum s(m)$ over almost all short windows; sizes of $U$ | the functional is $\sum_n s(\mathrm{next}_U(n))$, the sign of the *first* support point after $n$, not a window sum. Model A of D2.1 has i.i.d. fair signs (all window sums cancel) and $\Phi_A=1/2$. |
| Weighted signed-digit methods | $\min(g,H)$-type truncations | exactly class $\mathfrak B(K)$ (D1.3): output $t/2-Kt^2/4$, maximum $1/(4K)$. |
| Exact pair-gap identities | Prop. 3.2 | equal to Bonferroni; higher orders require lower bounds (D2.3). |
| Two-sided sieving | Thm 3.1 | blind for the averaged inequalities (not for pointwise pair bounds). |

**Conclusion.** The unconditional enclosure for $E_2^2$ remains $c_*\le\liminf f_{d^L}\le\limsup f_{d^L}\le1-c_*$. The benchmark statuses of `BC-29` are unchanged.

## 5. Serre's list: what the support of $E^r$ looks like

**External input (Serre 1985, *Sur la lacunarité des puissances de $\eta$*, Glasgow Math. J. 27, 203–221).** For **positive even** powers, $\eta^r$ is lacunary (support of density zero) exactly for $r\in\{2,4,6,8,10,14,26\}$ (in his normalization these are $\eta^{2r'}$ with $r'$ in his list; indices below are rescaled by $2$). Serre records $r=1,3$ as the known *odd* examples and leaves the other odd exponents open; the classification is therefore **not** claimed here for odd exponents. Serre's §§2.5–2.6 already give global support equivalences for $r=10$ and $r=14$, and §2.7 gives the four-form decomposition of $r=26$ (two field contributions) with its two zero conditions; his Theorem 2 gives the support orders, including the two-sided order for $r=26$ (cited as reported by the R1-Sol review; not re-read here). **External input (Martin 1996, *Multiplicative eta-quotients*, Trans. AMS 348):** the classification there is for integral weight; $\eta(12\tau)^2,\eta(6\tau)^4,\eta(4\tau)^6,\eta(3\tau)^8$ are multiplicative (CM newforms), and with $\eta(8\tau)^3$ and $\eta(24\tau)$ complete the CM entries of the eight multiplicative quotients $\eta(d\tau)^{24/d}$. Martin does not by itself justify any statement about the odd exponents $1,3$ (weights $\tfrac12,\tfrac32$). The cases $r=12,16,18,20,24$ are not lacunary.

**Proposition 5.1 (Finite certificate, exact integer expansions of $E(q)^r$ through $q^{2000}$; a replication of Serre's results, not a new classification).** In the table $m$ is the modular index ($6n+1$, $4n+1$, $3n+1$, $12n+1$, $24n+r$) and "type" means: every prime $p\ne2,3$ with $p\equiv3\pmod4$ (resp. $p\equiv2\pmod3$) divides $m$ to an even power.

| $r$ | weight | support count through $2000$ | verified exact support set | expected support scale |
| --- | --- | --- | --- | --- |
| 1 | $1/2$ | 73 | generalized pentagonal numbers | $\sqrt X$ |
| 3 | $3/2$ | 63 | triangular numbers, coefficient $(-1)^k(2k+1)$ | $\sqrt X$ |
| 2 | 1 | 914 | $12n+1=v^2u$, $v$ from primes $5,7,11\bmod12$, $u$ from primes $1\bmod12$ | $X/(\log X)^{3/4}$ |
| 4 | 2 | 1267 | $m=6n+1$, $\mathbb Q(\sqrt{-3})$-type | $X/(\log X)^{1/2}$ |
| 6 | 3 | 1059 | $m=4n+1$, $\mathbb Q(i)$-type | $X/(\log X)^{1/2}$ |
| 8 | 4 | 908 | $m=3n+1$, $\mathbb Q(\sqrt{-3})$-type | $X/(\log X)^{1/2}$ |
| **10** | 5 | 1299 | **$m=24n+10$, $\mathbb Q(i)$-type (exact equality)** | $X/(\log X)^{1/2}$ |
| **14** | 7 | 1219 | **$m=24n+14$, $\mathbb Q(\sqrt{-3})$-type (exact equality)** | $X/(\log X)^{1/2}$ |
| **26** | 13 | 1603 | **$m=24n+26$: support $\subset$ ($\mathbb Q(i)$-type $\cup$ $\mathbb Q(\sqrt{-3})$-type) (contained in, not equal to); the union has $1612$ indices, the two types hold together at $913$, and the $9$ deletions $n=9,43,183,289,419,573,953,1219,1429$ are all inside the intersection** | $X/(\log X)^{1/2}$ |

The bold rows are **new records in this repository only**: the supports for $r=10,14$ and the decomposition of $r=26$ are already in Serre §§2.5–2.7 (External input). The tests here are **finite replications** with the cutoff $q^{2000}$, not theorems: they confirm the support equalities for $r=10,14$ in the tested range and the containment of the $E^{26}$ support in the union of the two types, whose coefficients cancel at nine of the $913$ doubly-allowed indices. All nine zeros $n$ satisfy that $12n+13$ is a perfect square all of whose prime factors are $\equiv-1\pmod{12}$ (for example $n=1219$: $12n+13=14641=11^4$), the shape of Serre's second condition; this is checked exactly for the nine listed $n$ (finite certificate). Exact further cancellation for $r=26$ remains **Open**; the support is *contained in* the union and is not equal to it. Any prime-subseries theorem for $r=26$ has to handle both components. Control rows: $r=12,16,18,20,24$ have support density above $0.9$ on $[0,2000]$.

**Finite measurement.** Largest coefficient bit lengths through $2000$: $r=4,6,8,10,14,26$ give $10,15,21,27,37,66$ bits.

### Observation 5.2 (power-lacunary versus log-lacunary)

**Paper proof for the table; External input for $r=10,14,26$.** Call $E^r$ *power-lacunary* if its support count is $O(X^{1-\varepsilon})$. Then $E^1$ and $E^3$ are power-lacunary (support $\asymp\sqrt X$), whereas every $E^r$ with $r\ge2$ in Serre's list is only *log-lacunary*: its support count up to $X$ is $\asymp X/(\log X)^{\alpha_r}$ with $\alpha_2=3/4$ and $\alpha_r=1/2$ otherwise (Landau/Wirsing for the CM supports; for $r=10,14,26$ via Serre's Theorem 2 and his CM description, not re-derived here). Consequently the **mean** gap between supported indices up to $X$ is of order $(\log X)^{\alpha_r}$ (an average over the support, not a pointwise statement about every gap).

This sorts the digit theory into three regimes, and the repository results fit them exactly: in the **sparse-isolated** regime ($r=1,3$; gaps $\gg\sqrt n$, coefficients $\ll n$) a coefficient occupies $O(\log n)$ digits far from its neighbours, giving $K_b$, disjunctivity and exact rational-scaling measures (GF-04/16/17/20); in the **sign-gap** regime ($r=2$; $|a(n)|\le d(n)$, mean supported-index gap of order $(\log n)^{3/4}$) the digits are runs of $0$ or $b-1$ and everything reduces to gap-weighted signs (GF-29…74, §2); in the **overlap** regime ($r\ge4$) the coefficients satisfy $|a(n)|\le d(n)\,n^{(w-1)/2}$ (Deligne) and, at a positive proportion of the supported primes, $|a(p)|\gg p^{(w-1)/2}$ (equidistribution of the Hecke angles of the CM forms; External input), i.e. about $\frac{w-1}{2}\log_2p$ bits for those primes, against a mean supported-index gap of order $(\log n)^{1/2}$: for such primes the coefficients overlap for every fixed stretch $k$, and only prime subseries are accessible (GF-27/43/53).

## 6. Sharper isolation thresholds for the CM prime subseries

**Setup (from GF-53 D4.1).** For $(w,c)\in\{(2,6),(3,4),(4,3)\}$ let $f=\eta(c\tau)^{4,6,8}$, $\lambda=(w-1)/(2k\log2)$, $y_{f,k}=\sum_pa_f(p)2^{-kp}$. A split prime $p$ is *isolated* if no other split prime lies within $H_p=\lambda\log X+O(1)$ of it; isolated large-weight primes give disjoint windows with transitions; $c'_2=1/5,\ c'_3=2/25,\ c'_4=1/22$ are the entropy constants. In GF-53 the isolated primes in $(X,2X]$ number at least $(\frac12-32\lambda-o(1))X/\log X$ (using $\sum_{h\le H}\mathfrak S(h)\le H$ and the prime-pair bound $\le(8+o(1))\mathfrak S\cdot2X/\log^2X$), which gives the lower transition density $\tau=(\frac12-32\lambda)c'_w\lambda/2$ and the thresholds $\lambda<1/64$.

**Normalisation (checked).** Let $S(h)=2C_2\prod_{p\mid h,\,p>2}\frac{p-1}{p-2}$ for even $h$, $0$ for odd $h$, $C_2=\prod_{p>2}(1-(p-1)^{-2})$ (the Hardy–Littlewood singular series, mean value $1$). The recorded bound is $\#\{p\le x:p+h\text{ prime}\}\le(\Lambda+o(1))S(h)\,x/\log^2x$ with $\Lambda=8$, and $\sum_{h\le H}S(h)\le H$ is then *exactly* tight over even $h$. The verifier confirms this reading: the C₀=64 formula $\tau=(\frac12-32\lambda)c'_w\lambda/2$ reproduces all six certified values of GF-53 ($\tau_{2,47},\tau_{2,94},\tau_{3,93},\tau_{3,186},\tau_{4,139},\tau_{4,278}$) as exact downward three-digit truncations. For the polynomial Selberg sieve $\Lambda=8$ is the standard constant (eight times the conjectured value); the Bombieri–Davenport argument (dimension-one Selberg sieve with Bombieri–Vinogradov in progressions) has $\Lambda=4$.

### Lemma 6.2 (split-class shift sums)

**Paper proof; Finite certificate.** For even $m$ and every $H\ge1$,
$$
\sum_{\substack{h\le H\\ m\mid h}}S(h)\le\begin{cases}H & m=2,\\ H/2 & m=4\text{ or }6,\\ H/4& m=12.\end{cases}
$$

*Proof.* With $r(d)=\prod_{p\mid d}(p-2)^{-1}$ for odd squarefree $d$, $S(h)=2C_2\sum_{d\mid h}r(d)$. Hence $\sum_{h\le H,\,m\mid h}S(h)\le2C_2H\sum_dr(d)/\operatorname{lcm}(m,d)$. Put $R=\sum_dr(d)/d=\prod_{p>2}(1+\frac1{p(p-2)})=1/C_2$ (the local identity $(1-(p-1)^{-2})(1+\frac1{p(p-2)})=1$) and $R'=\frac34R$ (the factor at $3$ removed). For $m=2,4$: $\operatorname{lcm}=2d,4d$, giving $R/2,R/4$. For $m=6$: $\operatorname{lcm}=2d$ if $3\mid d$ and $6d$ otherwise, giving $\frac12\cdot\frac{R'}3+\frac{R'}6=\frac R4$. For $m=12$: $\frac14\cdot\frac{R'}3+\frac{R'}{12}=\frac R8$. Multiply by $2C_2H$. $\square$

The verifier checks the identity and the four bounds with exact truncated products ($p\le101$) for every partial sum up to $H=1500$ (**1,500 exact inequalities**); the finite maxima of $\frac1H\sum S$ are $0.9988,\ 0.4987,\ 0.4989,\ 0.2489$ against the proved $1,\frac12,\frac12,\frac14$.

### Lemma 6.3 (restricted pair bound)

**External input (standard sieve, recomputed local factors).** For $q\in\{4,6,12\}$, $q\mid h$, $h\le(\log x)^2$,
$$
\#\{p\le x:\ p\equiv1\ (q),\ p+h\text{ prime}\}\le(\Lambda+o(1))\frac{S(h)}{\varphi(q)}\frac{x}{\log^2x},
$$
with $\Lambda=8$ (Selberg $\Lambda^2$ on $(1+qt)(1+qt+h)$) or $\Lambda=4$ (dimension-one Selberg sieve on $\{p-h:p\equiv1\ (q)\}$ with Bombieri–Vinogradov in progressions modulo $qd$).

*Reason (polynomial sieve, $\Lambda=8$).* The sifting densities at $\ell\nmid q$ coincide with the unrestricted ones; at $\ell\mid q$ they coincide with the unrestricted values because $q\mid h$. Only the mass changes, by the factor $\pi(x;q,1)/\pi(x)=1/\varphi(q)$. For the polynomial sieve this is the exact ratio of normalised local factors at $2$ and $3$: $\frac12$ for $n\equiv1\ (6)$ with $6\mid h$, $\frac12$ for $n\equiv1\ (4)$ with $4\mid h$, $\frac14$ for $n\equiv1\ (12)$ with $12\mid h$ (checked by the verifier, together with $\varphi(4),\varphi(6),\varphi(12)=2,2,4$).

*Reason (dimension-one sieve, $\Lambda=4$; explicit product).* Sift the shifted **prime endpoints** $A=\{p+h:\ p\le x,\ p\equiv1\ (q)\ \text{prime}\}$ by the primes $\ell<z$ (note $p+h\equiv1\ (q)$ as $q\mid h$). For $\ell\mid h$ the excluded proportion is $0$ (a prime $p>\ell$ cannot satisfy $p\equiv-h\equiv0\bmod\ell$); for odd $\ell\nmid h$ it is $1/(\ell-1)$ (one residue class among the $\ell-1$ reduced classes); every prime dividing $q$ divides $h$ and is covered by the first case; for $\ell=2$ and odd $h$ the proportion is $1$ (no pairs). Hence for even $h$
$$
V_h(z)=\prod_{\substack{2<\ell<z\\ \ell\nmid h}}\Bigl(1-\frac1{\ell-1}\Bigr)=\prod_{\ell<z}\Bigl(1-\frac1\ell\Bigr)\cdot S(h)=(1+o(1))\frac{e^{-\gamma}S(h)}{\log z},
$$
uniformly for $h\le\log^2x$ (all prime factors of $h$ are below $z$; the middle identity follows from $\frac{\ell-2}{\ell-1}=(1-\frac1\ell)(1-\frac1{(\ell-1)^2})$ and the definition of $S(h)$, and is checked exactly by the verifier for $P=101$ and thirteen shifts; the last step is Mertens). Take the remainder level $D=x^{1/2-\varepsilon}$ (Bombieri–Vinogradov in progressions modulo $qd$) and $z=D^{1/2}$, so $s=\log D/\log z=2$ and $F(2)=e^\gamma$ for the linear sieve. Then
$$
\#\{p\le x:\ p\equiv1\ (q),\ p+h\ \text{prime}\}\ \le\ |A|\,V_h(z)\,F(2)\,(1+o(1))\ +\ \text{(remainder)}=\frac{4}{1-2\varepsilon}\,S(h)\frac{|A|}{\log x}(1+o(1)),
$$
since $\log z=\frac{1-2\varepsilon}4\log x$ (checked exactly), with $|A|=\pi(x;q,1)\sim x/(\varphi(q)\log x)$. Discarding the finitely many small primes and the non-siftable exceptional endpoints costs $o(x/\log^2x)$, the average remainder is $\ll x/\log^{A}x$ for every fixed $A$ by Bombieri–Vinogradov modulo $qd$, and letting $\varepsilon\downarrow0$ gives $\Lambda=4$ relative to the density of prime endpoints. The numbering and uniformity statement of the cited sieve theorem should be verified by a specialist reading, as for GF-53.

### Theorem 6.1 (sharper isolation)

**Paper proof, objectives 2 and 3; External input as above.** In the setup, replace the isolation count by the following (the stated inequalities for $\tau$ are lower bounds proved for the analytic expression; the certified decimals below are strictly smaller). A split prime $p\in(X,2X]$ with another split prime $p'$ within $H$ has $p'-p=\pm h$ with $q\mid h$, where $q=6$ for $\mathbb Q(\sqrt{-3})$ (both primes are $1\bmod3$ and odd) and $q=4$ for $\mathbb Q(i)$. By Lemma 6.2 ($\sigma=\tfrac12$) and Lemma 6.3 the number of such $p$ is at most
$$
2\cdot\Lambda\cdot\sigma\cdot\rho_{\rm AP}\cdot H\cdot\frac{2X}{\log^2X}=\frac{C_0}{2}\,\lambda\,\frac{X}{\log X},\qquad C_0:=8\Lambda\sigma\rho_{\rm AP},
$$
where $\rho_{\rm AP}=1$ without progression restriction and $\rho_{\rm AP}=1/\varphi(q)=\tfrac12$ with it. There are $(\frac12+o(1))X/\log X$ split primes in $(X,2X]$, so at least $(\frac12-\frac{C_0}2\lambda-o(1))X/\log X$ are isolated. All other steps of GF-53 D4.1 (isolation window, NAF window argument, entropy count with $c'_w$) are unchanged. Hence if $C_0\lambda<1$,
$$
\tau\ \ge\ \Bigl(\frac12-\frac{C_0}2\lambda\Bigr)\frac{c'_w\lambda}2,\qquad D^+(y_{f,k};2)\le1-\frac\tau2<1,\qquad y_{f,k}\notin K_2 .
$$
In the Euler index the same holds with $\lambda$ replaced by $c\lambda$ throughout (the effective stretch is $k/c$). The three tiers are

| tier | $\Lambda$ | $\sigma$ | $\rho_{\rm AP}$ | $C_0$ | extra input beyond GF-53 |
| --- | --- | --- | --- | --- | --- |
| T0 (GF-53) | 8 | 1 | 1 | 64 | — |
| **T1** | 8 | $\tfrac12$ | 1 | **32** | none (Lemma 6.2 only) |
| **T2** | 8 | $\tfrac12$ | $\tfrac12$ | **16** | restricted polynomial Selberg (Lemma 6.3) |
| **T3** | 4 | $\tfrac12$ | $\tfrac12$ | **8** | Bombieri–Vinogradov in progressions + dimension-one sieve (Bombieri–Davenport 1966) |

Since $\frac{c'_w}{16C_0}=\max_\lambda(\frac12-\frac{C_0}2\lambda)\frac{c'_w\lambda}2$ (attained at $\lambda=1/(2C_0)$, exact identity $\frac1{16C_0}-(\frac12-\frac{C_0}2\lambda)\frac\lambda2=\frac{C_0}4(\lambda-\frac1{2C_0})^2$), $\tau\le c'_w/(16C_0)\le1/128$, so the cap $\min(1/4,\tau/2)$ of Lemma D4.0 is inactive. $\square$

**Table 3.** Least stretch $k$ (integers; both ends of the $\log2$ enclosure agree).

| tier | $C_0$ | modular index $k\ge$ ($\eta(6\tau)^4,\eta(4\tau)^6,\eta(3\tau)^8$) | Euler index $k\ge$ ($E^4,E^6,E^8$) |
| --- | --- | --- | --- |
| T0 (GF-53) | 64 | $47,\ 93,\ 139$ | $277,\ 370,\ 416$ |
| T1 | 32 | $24,\ 47,\ 70$ | $139,\ 185,\ 208$ |
| T2 | 16 | $12,\ 24,\ 35$ | $70,\ 93,\ 104$ |
| T3 | 8 | $6,\ 12,\ 18$ | $35,\ 47,\ 52$ |

**Certified lower bounds.** Write $E(\lambda)=(\tfrac12-\tfrac{C_0}2\lambda)\tfrac{c'_w\lambda}2$; Theorem 6.1 proves $\tau\ge E(\lambda)$. Each printed value $v$ is a downward three-digit truncation of an exact rational lower bound $E_{\rm lo}\le E(\lambda)$ ($\log2$ from below in $\lambda$ and from above in the outer factor), so $\tau\ge E\ge E_{\rm lo}>v$, and the strict inequality $E_{\rm lo}>v$ is checked for every printed row. Modular index, T2: $\tau_{2,12}>1.14\cdot10^{-4}$, $\tau_{2,24}>7.80\cdot10^{-4}$; $\tau_{3,24}>4.59\cdot10^{-5}$, $\tau_{3,48}>3.12\cdot10^{-4}$; $\tau_{4,35}>7.53\cdot10^{-6}$, $\tau_{4,70}>1.77\cdot10^{-4}$. T3: $\tau_{2,6}>2.29\cdot10^{-4}$, $\tau_{2,12}>1.56\cdot10^{-3}$; $\tau_{3,12}>9.18\cdot10^{-5}$, $\tau_{3,24}>6.24\cdot10^{-4}$; $\tau_{4,18}>5.21\cdot10^{-5}$, $\tau_{4,36}>3.54\cdot10^{-4}$. Euler-index prime parts: T2: $r=4$ at $k=70$: $3.31\cdot10^{-5}$; $r=6$ at $93$: $8.90\cdot10^{-6}$; $r=8$ at $104$: $8.59\cdot10^{-7}$. T3: $r=4$ at $35$: $6.63\cdot10^{-5}$; $r=6$ at $47$: $4.35\cdot10^{-5}$; $r=8$ at $52$: $1.71\cdot10^{-6}$. (The verifier prints every value and asserts each as an exact rational inequality.)

**What this does and does not say.** The results are about the *prime Fourier/Euler subseries* $y_{f,k}$ and $P_{r,k}$. They enlarge the range of stretches in which these lie outside $K_2$ by a factor between $4$ and $8$ in the primary thresholds. They do not decide membership of the full values.

## 7. The Euler-power dichotomy and its barrier

### Corollary 6.4 (dichotomy, improved thresholds)

**Paper proof, objectives 2 and 4.** For $r=4,6,8$, at most one of the full value $E(2^{-k})^r$ and its composite-index complement $C_{r,k}$ lies in $K_2$ as soon as $k$ is at least the Euler-index threshold of Table 3: $139,185,208$ (T1), $70,93,104$ (T2), $35,47,52$ (T3) respectively. *Proof.* $M_2$ is an additive group and $K_2=M_2$ (GF-53 D4.0); Theorem 6.1 gives $P_{r,k}\notin K_2$, and $E=P+C$. $\square$

**Barrier (heuristic, labelled as such).** The isolation argument cannot be transplanted to the full value. A prime-index window of length $\asymp\lambda\log X$ would have to contain no other supported index, whereas the mean spacing of the supported indices up to $X$ is of order $(\log X)^{1/2}\ll\log X$ (an average, not a pointwise gap bound). A rigorous version would need the distribution of supported indices in windows centred at primes, which no stated input provides. This is why the weakest sufficient new theorem for full $E^r$ ($r\ge4$) in the header is a window-emptiness estimate rather than a refinement of any constant.

## 8. The weight-one prime subseries of $\eta(12\tau)^2$

For $p\equiv1\pmod{12}$ the coefficient $a(p)=c(p)$ of $\eta(12\tau)^2=\sum c(l)q^l$ equals $+2$ if $p=x^2+36y^2$ and $-2$ if $p=4x^2+9y^2$ (GF-43; checked below). Put $y_k=\sum_{p\equiv1(12)}a(p)\,2^{-kp}$ and $P_{2,k}=\sum_{p\equiv1(12)}a(p)\,2^{-k(p-1)/12}$ (the prime part of $E(2^{-k})^2$).

### Theorem 8.1

**Paper proof, objective 3; External input (Murty–Petersen Thm 0.2 for the two Frobenius classes, exactly as in GF-43; Selberg/Bombieri–Davenport pair sieve).** For every $k\ge1$ and $d\in\{0,1\}$ (and $L\ge1$ for the constant words $d^L$),
$$
\frac1{4\Lambda}\ \le\ \liminf_Nf_{d^L}(N;y_k)\ \le\ \limsup_Nf_{d^L}(N;y_k)\ \le\ 1-\frac1{4\Lambda},
$$
with $\Lambda=4$ (so $1/16$) using Bombieri–Vinogradov for the Frobenius classes in dimension one, and $\Lambda=8$ (so $1/32$) with the polynomial sieve. The same holds for $P_{2,k}$.

*Proof.* **(1) Digit identity (elementary).** Let $p_1<p_2<\cdots$ be the primes $\equiv1\ (12)$. For $kp_{i-1}\le n\le kp_i-3$ the fractional part $\{2^ny_k\}$ equals the sum of the terms with $kp_j>n$ modulo $1$. The term $a(p_i)2^{n-kp_i}$ has modulus at most $2\cdot2^{-3}=\frac14$; the rest is bounded by $2^{-12k}$ times a geometric series, so $|r_n|<\frac12$ with the sign of $a(p_i)$. Hence the next digit is $0$ if $a(p_i)=2$ and $1$ if $a(p_i)=-2$. Only $O(1)$ positions per prime are exceptional, $O(N/\log N)$ in all. So $f_{0^L}=W_+/N+o(1)$, $f_{1^L}=W_-/N+o(1)$ where $W_\sigma$ is the total length (in digit positions) of gaps ending at primes of sign $\sigma$. The identity does not depend on $k$ because every gap is scaled by $k$. **Arbitrary cutoffs.** For a cutoff $N$ the gap containing $N$ is incomplete; its length is $o(N)$ (the prime number theorem in the progression gives $p_{i+1}-p_i=o(p_i)$), so it changes $W_\sigma/N$ by $o(1)$; equivalently one may clip the last gap at $N$ by definition.

**(1′) Euler-index version (for $P_{2,k}$), treated separately.** The positions are now $e_i=k(p_i-1)/12$, with successive differences $e_i-e_{i-1}=k(p_i-p_{i-1})/12\ge k$, which can equal $1$ when $k=1$. For $n\le e_i-3$ the first future term still has modulus $\le2\cdot2^{-3}=\frac14$, but the later terms are not automatically smaller than the first. Their total modulus relative to the first is at most $\rho_i:=\sum_{j\ge1}2^{-(e_{i+j}-e_i)}$. Since $e_{i+j}-e_i\ge j$, $\rho_i\le1$, and $\rho_i=1$ would need all later gaps to be $1$, i.e. infinitely many consecutive primes $p_i,p_i+12,p_i+24,\dots$; but five consecutive terms $p,p+12,\dots,p+48$ of that progression cover every residue class mod $5$, so one of them is composite (all are $>5$). Hence among any four consecutive gaps one is $\ge2$, so $e_{i+4}-e_i\ge5$ and $\rho_i\le1-2^{-5}<1$. Therefore the sign of the first future term is the sign of the whole tail, and the total modulus is $<2\cdot\frac14=\frac12$, so as before the next digit is $0$ for $a(p_i)=2$ and $1$ for $a(p_i)=-2$ (negative tails via reduction modulo one). For $y_k$ itself the gaps are $\ge12k$ and $\rho_i\le2^{-12k}/(1-2^{-12k})<1$ is immediate.

**(2) Sign classes.** By Chebotarev each sign class has density $1/8$ among primes, so $S_\sigma(N)\sim N/(8\log N)$ while the support $U=\{p\equiv1\ (12)\}$ has density $\rho=1/(4\log N)$.

**(3) Pair bound.** For sign $\sigma$ and a shift $h=12h'$, the number $P_h^\sigma$ of $p\le N$ of sign $\sigma$ with $p-h$ prime is bounded by a Selberg sieve for $A_\sigma=\{p-h:p\le N,\ p\ \text{of sign}\ \sigma\}$. For $d$ coprime to $6$ the Frobenius class and $\mathbb Q(\zeta_d)$ are linearly disjoint (the ring class field is ramified only at $2,3$; Minkowski), and Murty–Petersen's Bombieri–Vinogradov estimate (with the $3^{\omega(d)}$ factor handled as in GF-43 §1) gives the main term $\pi_\sigma(N)/\varphi(d)$ at level $N^{1/2-\kappa}$. The two singleton classes $\{p=x^2+36y^2\}$ and $\{p=4x^2+9y^2\}$ are disjoint sets of primes with equal main terms $\pi(N)/8$ each, so the same proof serves both signs. The explicit one-dimensional product of Lemma 6.3 applies verbatim to the shifted sign-$\sigma$ endpoints $A_\sigma=\{p-h:\ p\le N,\ p\ \text{of sign}\ \sigma\}$ with $|A_\sigma|\sim\pi(N)/8$ in place of $\pi(N;q,1)$ and $q=12$: the local excluded proportion is $0$ at $\ell\mid h$ and $1/(\ell-1)$ otherwise, giving the factor $\frac{4}{1-2\varepsilon}S(h)|A_\sigma|/\log N$ before $\varepsilon\downarrow0$. Relative to the unrestricted bound $\Lambda S(h)N/\log^2N$ the restricted set loses the factor $1/\varphi(12)=1/4$ (Lemma 6.3) and the sign class another $1/2$ (the main term is $\pi_\sigma(N)$). So $P_h^\sigma\le(\Lambda/8+o(1))S(h)N/\log^2N$, uniformly for $12\mid h\le\log^2N$.

**(4) Averaging.** By Lemma 6.2 ($m=12$), $\sum_{h\le H,12\mid h}S(h)\le H/4$ for every $H$; by Abel summation the triangular sum $\sum_{h<H}(H-h)P_h^\sigma$ is at most $\frac12\cdot\frac\Lambda{32}\cdot\frac{N H^2}{\log^2N}(1+o(1))$. Since $K\rho S_\sigma=K\,N/(32\log^2N)$, this is the class-$\mathfrak B$ hypothesis with $K=\Lambda$.

**(5) First-order method.** With $H=\lfloor t/\rho\rfloor$ the pointwise inequality $\min(g,H)\ge H-\sum_{h<H,\,p-h\in U}(H-h)$ (GF-53 D1.3) gives $W_\sigma/N\ge t/2-Kt^2/4+o(1)$, maximised at $t=1/K$: $\liminf W_\sigma/N\ge1/(4\Lambda)$. Complementarity ($W_++W_-=N+O(1)$) gives the upper bound. $\square$

The verifier confirms the arithmetic of (3)–(5) exactly: $\Lambda\cdot\frac14\cdot\frac12\cdot\frac14\big/\bigl(\frac14\cdot\frac18\bigr)=\Lambda$ for $\Lambda=8,4$, giving $1/32$ and $1/16$.

**Sharpness within the method.** GF-53 D1.4 provides a signed model satisfying the *averaged* inputs (a)–(d) for every $K>9/4$ (this covers $K=\Lambda=4$ and $8$), and by Thm 3.1 the averaged successor inputs; GF-74 F1.2 extends the construction to all $K>7/4$. So $1/(4\Lambda)$ is the exact limit of the averaged inputs, as for $E_2^2$. The statement does not apply to the pointwise pair bounds $P_h^\sigma\le(\Lambda/8+o(1))S(h)N/\log^2N$ (the fixed-long-gap model has a pointwise spike at $h=L$), so it does not show that these pointwise bounds are optimal.

**Finite certificates and measurements.** For all $1033$ primes $p\equiv1\pmod{12}$ up to $40000$, $a(p)=\pm2$, exactly one of $x^2+36y^2$, $4x^2+9y^2$ represents $p$, and the sign rule matches ($507$ plus, $526$ minus; `Fraction`-exact against the pentagonal convolution). For $y_1,y_2,y_3$ truncated at primes $\le6000$ the digit-run claim of (1) is checked digit by digit: $4,842$, $10,782$ and $16,722$ digits verified. **[finite]** the gap-weighted masses are $W_+/N=0.5090$, $W_-/N=0.4909$ and the ones-frequency of the first $5953,\ 11906,\ 17859$ digits is $0.4906,\ 0.4913,\ 0.4915$; these are finite prefixes and carry no limiting information. The restricted-pair sanity check ($p\le200000$, $4\mid h\le96$) finds $37468$ of $75352$ prime pairs with both primes $\equiv1\bmod4$ ($0.4972$, against the sieve ratio $1/2$).

**Contrast.** For weights $w\ge2$ the prime coefficients carry $\asymp\frac{w-1}2\log_2p$ bits and the prime subseries are non-normal for large stretch (GF-43, §6). For weight one the coefficients are $\pm2$, the windows never overlap, and the question is purely about gap-weighted signs, as for $E_2^2$.

## 9. Digit-law status by family (updated)

| Family | Regime | Established | This note |
| --- | --- | --- | --- |
| $E_b$, $D^jE_b$ | sparse-isolated | $K_b$ (Lean for $D^j$), simply normal in base 2, disjunctive for $j\ge1$ (GF-17, GF-20) | — |
| $E_b^3$, $D^jE_b^3$, $(a/d)E_b^{1,3}$ | sparse-isolated | $K_b$, disjunctive, $0^L,(b-1)^L$ at $1/2$, $\sqrt2\log_bN/\sqrt N$ (GF-04); exact rational measures (GF-16/20) | — |
| $E_b^2$ | sign-gap | $K_b$; $f_{0^L},f_{(b-1)^L}\ge c_*$ binary; simple normality, disjunctivity **Open** | anatomy (§2), barriers (§3–4) |
| $E^r$, $r=4,6,8$ | overlap | prime subseries non-normal for large $k$; dichotomy (GF-43/53) | thresholds $\times\frac14$ to $\times\frac18$ (§6–7) |
| $E^r$, $r=10,14,26$ | overlap | supports and decomposition: Serre §§2.5–2.7 (External input) | finite replication through $q^{2000}$ (§5); exact further cancellation for $r=26$ Open |
| $\Theta_Q$, $\Theta_3$, $D^j\Theta_3$ | sparse | $f_{0^L}\to1$ (GF-20) | — |
| $\Theta_3^3,\Theta_3^4$ | overlap | inert barrier (GF-53 D3.2) | — |
| prime subseries of $\eta(12\tau)^2$ | isolated, sign-gap | — | Thm 8.1 |

## 10. Reproduction, evidence scope and labels

```sh
python -B scripts/phase40_euler_modular_sonnet.py
```

**Finite certificate.** The verifier [phase40_euler_modular_sonnet.py](../../scripts/phase40_euler_modular_sonnet.py) uses `int` and `Fraction` only. It first parses its own source and aborts on any float literal, any `/` operator, any non-whitelisted import, any negative or non-literal power exponent, or any call to `eval`, `exec`, `compile`, `float`, `round`, `getattr`, `open` outside the self-reader. The audit is **script-local**: it covers only this file's source and does not cover the transitive standard-library closure (`fractions.py` contains floating-point constants and mixed-number fallback paths; `math` and `_decimal` are in the closure). Only `int`/`Fraction` operands are used, which do not reach those paths, but the audit does not certify that. The audit passes on $10{,}686$ AST nodes. The script then exits $0$ after **41,135 exact assertions**, in about four seconds. It encloses $\pi$ (Machin) and $\log2$ to better than $10^{-40}$ and $2^{-80}$; it checks Table 1 and Table 2 through fourth-power comparisons; the successor-chain model (3,544 inequalities); the exact boundary-clipped window/Bonferroni identities, the two boundary bounds and the $U=\{0,1,2\}$ counterexample (90); the explicit one-dimensional sieve product of Lemma 6.3 (per-prime identity and thirteen shifts); the singular-series lemma (1,500 partial sums) and local-density ratios; Table 3 and the certified lower bounds including the six GF-53 regression values; the exact expansions behind §5 for $r=1,2,3,4,6,8,10,14,26$ (a finite replication of Serre's supports, plus the square/prime-factor test of the nine $E^{26}$ deletions) and the control powers; the strict inequality between each analytic lower bound and its printed certificate; and the prime-subseries digit identity and constants of §8.

**Not used as evidence:** the line-tagged `[finite]` measurements (finite prefixes), and the numbers copied from earlier certificates (`[ext]`: $c_*$ from GF-74).

**Scope.** Nothing here has a Lean certificate. Theorems 6.1 and 8.1 rest on external sieve and equidistribution inputs whose numbering and uniformity should be verified by a specialist: Halberstam–Richert Thm 3.11 (as cited in GF-53), the restricted-progression form of Lemma 6.3, Bombieri–Vinogradov in progressions and the Bombieri–Davenport construction, Murty–Petersen Thm 0.2. No benchmark status changes: `BC-29` stays at $\ge c_*$ with simple normality and disjunctivity open. Cross-model review is not independent human peer review.

**Labels.** *Paper proof:* Prop. 2.1(i), Thm 3.1, Prop. 3.2, Lemma 6.2, Thm 6.1, Cor. 6.4, Thm 8.1. *Finite certificate:* all exact tables; the identification of the supports in §5. *External input:* Serre, Martin, Murty–Petersen, Matomäki–Radziwiłł, Iwaniec, Selberg/HR, Bombieri–Vinogradov, Bombieri–Davenport. *Conditional:* level-1 rows of Table 1. *Open:* §0.

## 11. Euler and modular-form publication dossier

### 11.1 Inventory of the program (with scope)

| Block | Principal results | Evidence |
| --- | --- | --- |
| $E_b$ and derivatives | $D^jE_b\in K_b$; simple normality in base 2; disjunctivity ($j\ge1$) | Lean for $K_b$ (GF-17 `DerivativeTransfer`); written for the rest (GF-20) |
| $E_b^3$ | simply normal in base 2, **disjunctive, yet $D^+=1$** (maximal discrepancy); $1-D_N=\sqrt2\log_bN/\sqrt N+O(1/\sqrt N)$ | Lean for $D_N\to1$ and mass bounds (GF-04); the exact constant, disjunctivity: written |
| rational scalings, polynomials | $(a/d)E_b,(a/d)E_b^3$: exact limiting discrepancies and word laws via residue automata; $(a/d)E_b\in K_b\iff a/d\in\mathbb Z[1/b]$ | Lean for automaton periodicity (GF-16), written otherwise |
| $E_b^2$ | $\in K_b$; frequency of $0^L,(b-1)^L$ at least $c_*=0.1148\ldots$; first-order class and its sharp limit | written, external sieve inputs (GF-29/43/53/74) |
| $E^r$, $r=4,6,8$ | prime subseries non-normal at large stretch; dichotomy; thresholds improved here | written (GF-27/43/53; §6–7) |
| modular values | $\Theta_3^r$ cube/fourth power: inertness barrier; $K_2=M_2$ | written (GF-53) |
| this note | exact obstruction, finite replication of Serre's supports, thresholds, weight-one prime subseries | §§2–8 |

### 11.2 Prior art (verified status)

- **Verified in the repository.** Bailey–Borwein–Crandall–Pomerance, *On the binary expansions of algebraic numbers*, J. Théor. Nombres Bordeaux 16 (2004), 487–518: $\Theta_3(1/2)^2$ one-count $C_0N/\sqrt{\log N}$; heuristic "higher powers $z^3,z^4$ are likely 2-normal" (read from the scan in GF-53 §3.1). Murty–Petersen, Trans. AMS 365 (2013), 4987–5032; Iwaniec, Acta Arith. 36 (1980), 171–202 (primary-text audited in Phase 28); Matomäki–Radziwiłł arXiv:2007.04290 (a 2020 preprint; its publication status should be rechecked).
- **From recollection, citation details to be verified.** Serre, Glasgow Math. J. 27 (1985), 203–221 (the list $\{2,4,6,8,10,14,26\}$ and $1,3$); Martin, Trans. AMS 348 (1996), 4825–4856; Jacobi's identity for $\prod(1-q^n)^3$ and Euler's pentagonal theorem; Bombieri–Davenport (Proc. Roy. Soc. A 293, 1966) for the factor $4$ pair bound; Halberstam–Richert, *Sieve Methods* (1974); transcendence of $\prod(1-q^n)$ at algebraic $q$ via Nesterenko (1996) and the Duverney–Nishioka–Nishioka–Shiokawa line (not used in any proof here).
- **Named in the assignment, not verified.** "Borwein–Corless": the reference and its relevance (presumably experimental work on binary expansions of Euler-product values) could not be identified from the repository. A literature check must establish whether any prior paper states digit-distribution results for $\prod(1-2^{-n})^r$ before the group is cited as prior art.
- **Not found in the repository (priority question open).** Digit laws for lacunary Euler powers of the type in GF-04 ($E_b^3$ simply normal, disjunctive and $D^+=1$ simultaneously); the sign-gap reduction for $E_b^2$; the nonnormality of prime Fourier subseries of $\eta(6\tau)^4,\eta(4\tau)^6,\eta(3\tau)^8$; Thm 6.1 and Thm 8.1 above. No external search was run.

### 11.3 Novelty and proof scope

1. *Cube (GF-04).* The mechanism is elementary once Jacobi's identity is granted; the notable point is the coexistence of simple normality and disjunctivity with maximal discrepancy. Partly Lean-supported. **Novelty: plausible, low technical depth, striking statement.**
2. *Square ($E_2^2$).* Technically the deepest block: a CM weight-one form, Frobenius-sign selection, Bombieri–Vinogradov for a dihedral ring class field, a dimension-$3/4$ sieve, plus the exact barrier theory (GF-53). **Novelty: plausible; priority depends on whether any digit-frequency result for a weight-one CM series exists; external inputs include one preprint.**
3. *Higher powers.* Nonnormality of prime subseries and the dichotomy are elementary on top of the CM coefficient formulas; Thm 6.1 improves the isolation range by a factor $4$–$8$ with ordinary sieve bookkeeping. **Novelty: moderate; strength of conclusion limited to prime subseries.**
4. *Weight-one prime subseries (Thm 8.1).* New here; short; same inputs as GF-43.
5. *Barriers (GF-53, §§2–3, 7).* Exact class $\mathfrak B(K)$ output, sharp signed model, successor blindness: new in this repository, no external analogue found.

Lean covers only the elementary skeleton ($K_b$ membership, automata, pentagonal gap cancellation). Every sieve and short-interval step is a written proof checked by exact finite certificates, not formalised.

### 11.4 Recommendation

**A standalone manuscript is warranted, as a new candidate and not as a revision of a released paper.** Proposed title: *Digit distributions of Euler-product values: lacunary cubes, the weight-one square, and the overlap regime*. Proposed assessment, in the vocabulary of `papers/CANDIDATES.md`: **Category 3, a strong candidate for a future public preprint**, conditional on the gates below. It is more coherent than a revision because the program has a single organising principle (the sparse-isolated / sign-gap / overlap regime split of Observation 5.2) that no existing paper states. The immutable archives `manuscripts-v2.0.0` and the published release tags must remain untouched; the candidate would enter the registry through a new entry, and `papers/CANDIDATES.md` has **not** been edited here.

**Proposed contents.** (A) $E_b^3$ and derivatives/scalings (sparse regime, with the Lean skeleton). (B) $E_b^2$: the gap identity, the first-order class, the exact obstruction (§2–4), and the frequency enclosure. (C) The overlap regime: Serre's list, CM prime subseries, dichotomy with the improved thresholds (§5–7), and Thm 8.1 as the weight-one counterpart. (D) An honest *Open problems* section: simple normality of $E_2^2$, full $E^r$ ($r\ge4$), $\Theta_3^{3,4}$.

**Gates before any release decision.**
1. *Literature priority search*, including the "Borwein–Corless" reference of the brief and any digit-distribution work on lacunary modular/theta values beyond BBCP.
2. *Specialist reading of the external-input usage* (short-interval gap moment, Frobenius-class Bombieri–Vinogradov, $\beta$-sieve at $\kappa=3/4$, restricted-progression sieve). The normalisation $\Lambda$ of Lemma 6.3 and the constants $K=3\pi/4$, $c_*$ should be re-derived independently by a human reader.
3. *Status of Matomäki–Radziwiłł 2020* (preprint versus published theorem) and whether the gap-moment input can be replaced.
4. *Scope hygiene*: label every statement by its evidence class; make the weight-$\ge2$ results explicitly about prime subseries; do not imply that $E_2^2$ simple normality or any $E^r$ ($r\ge4$) membership is decided.

**Specialist reviewer pools** (no contact has been made; the names are the authors of the cited inputs, not endorsements): short-interval behaviour of multiplicative functions (K. Matomäki, M. Radziwiłł); Bombieri–Vinogradov for Frobenius classes (M. R. Murty, K. L. Petersen); sieve theory and the $\beta$-sieve constants (H. Iwaniec, J. Friedlander, J. Wu); lacunary eta powers and CM/dihedral forms (the Serre–Martin tradition); binary and $b$-ary expansions of theta/Euler-type values and experimental number theory (D. Bailey, C. Pomerance, Y. Bugeaud, B. Adamczewski). Natural venues, to be chosen by the owner: *Acta Arithmetica*, *Journal of Number Theory*, *Journal de Théorie des Nombres de Bordeaux* (home of BBCP), *Experimental Mathematics*.

**Risks.** (i) A specialist may reduce the $E_2^2$ block to a corollary of known sieve technology; (ii) a priority hit on the cube; (iii) dependence on an unrefereed external preprint; (iv) the improved thresholds of §6 are quantitative refinements of GF-53 and should be presented as such.

*Cross-model review is not independent human peer review.*
