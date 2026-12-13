# Decimal changes and variable-lag repetitions in Euler’s number

**Internal manuscript candidate · Phase 65, §6.4.** Let $e=\exp(1)$, and number its fractional decimal digits $d_1,d_2,\ldots$ from 1. For every integer $n\ge2$, there is a position $n<j<2n$ with $d_j\ne d_{j+1}$. Thus the $n$ digits in positions $n+1,\ldots,2n$ always contain a change. The prefix of length $N\ge3$ contains at least $2+\lfloor\log_2(N-2)\rfloor$ adjacent changes, with equality at $N=3,4$. Both statements are `Kernel-verified`. [All-index Lean statement](../../NormalityChecker/Phase65DecimalEulerEffective.lean#L725) · [Count and equality cases](../../NormalityChecker/Phase65DecimalEulerEffective.lean#L740)

The inputs are the Phase 64 Padé and decimal results, the Phase 65 E1 paper argument (Opus), the E2 variable-lag and interpolation analysis (Astra, building on Opus’s exact verifier), and the E1–E2 exchange (Astra). The effective decimal formalization is due to the Wave III Sol lane. The internal reviews by Neon and the separate literal and greedy analyses by E3a (Opus) and E3b (Astra) retain their own attribution. The input base is `250deacac3e2a771e6ea40e00ef4a8fb92737f57`. Cross-model AI review is internal review and **not independent human peer review**. [Phase 64 decimal proof](../phase64/w1-e1-decimal-e-opus.md) · [Wave I E1](w1-e1-decimal-effective-opus.md) · [Wave I E2](w1-e2-euler-lags-astra.md) · [Wave II exchange](w2-ex-e1e2-astra.md) · [Wave III verification](w3-lean-decimal-effective-sol.md)

## 1. Denominator products and matching digits

For integers $q\ge1$, let $P(q)=\lfloor qe+\tfrac12\rfloor$ be the unique nearest integer to $qe$, and write $\|y\|=\min_{m\in\mathbb Z}|y-m|$. Then
```math
C(q)=q\|qe\|=q|qe-P(q)|=q^2\left|e-\frac{P(q)}q\right|.
```
For a base $b\ge2$, use fractional digits $d_m=\lfloor b^m e\rfloor-b\lfloor b^{m-1}e\rfloor$. Let $L_e(i,j)$ count matching initial digits at the shifts $i,j$ in this base, where $0\le i<j$. The two strings may overlap. Write $r=j-i$, $q=b^j-b^i$, and $\Delta=\{b^je\}-\{b^ie\}$. Subtracting the integer parts gives the exact formula $C(q)=q\min(|\Delta|,1-|\Delta|)$. A match of length $L$ puts both fractions in a common half-open cylinder of length $b^{-L}$, so
```math
C(q)<(1-b^{-r})b^{j-L}.
```
For $j>c$, the condition $L_e(i,j)\ge j-c$ means that the block at positions $i+1,\ldots,2j-c$ has period $r$, allowing a smaller least period. At $r=1$, the length of the longest constant block from position $i+1$ is $1+L_e(i,i+1)$. [Paper proof and endpoints](w1-e2-euler-lags-astra.md#21-from-two-words-to-one-denominator) · [Periodic blocks](w2-ex-e1e2-astra.md#12-constant-and-periodic-blocks)

For a decimal block of length $m$ starting at $n+1$ and consisting of the digit $d$, counting its place values gives
```math
9\{10^ne\}-d=10^{-m}\bigl(9\{10^{n+m}e\}-d\bigr).
```
The integer $9\lfloor10^ne\rfloor+d$ then gives $C(9\cdot10^n)\le81\cdot10^{n-m}$. A constant doubling window has $m=n$ and forces $C(9\cdot10^n)\le81$. [Decimal block proof](w1-e1-decimal-effective-opus.md#L80) · [Prior Lean carry bound](../../NormalityChecker/Phase64DecimalEuler.lean#L1316)

## 2. Effective decimal theorems

The main window theorem uses the open interval $(n,2n)$ for the **left index of a change**. The digit at $2n$ belongs to the block. In Lean `wordAt 10 1 (Real.exp 1) i` is $d_{i+1}$, so the witness satisfies $n\le i$ and $i+1<2n$. The lower endpoint $n=2$ has the pair $(8,2)$ at places 3 and 4. At $n=1$ the block has one digit.

For the count, let $T_{10}(N)=\#\{1\le j<N:d_j\ne d_{j+1}\}$. The first three digits $7,1,8$ give two changes. For each $m\ge0$ the window at $n=2^m+1$ supplies one change with zero-based index in $[2^m+1,2^{m+1}]$. These ranges are disjoint and miss the first two changes. For $m<\lfloor\log_2(N-2)\rfloor$, the entire range is among the first $N-1$ comparison indices. This proves the stated count. The fourth digit is 2, giving $T_{10}(3)=2$ and $T_{10}(4)=3$. [Lean count and sharp cases](../../NormalityChecker/Phase65DecimalEulerEffective.lean#L740)

| Decimal Padé floor | Evidence and range |
|---|---|
| $C(9\cdot10^n)>418/5$ | `Kernel-verified` for every $n\ge4{,}602$, which also yields the non-strict floor on that range. [Declaration](../../NormalityChecker/Phase65DecimalEulerEffective.lean#L378) |
| $C(9\cdot10^n)>418/5$ | `Paper proof` for $n\ge449$ and `Finite certificate` for $2\le n\le448$. The same threshold fails at $n=0,1$. [Signed transfer and finite enclosure](w2-ex-e1e2-astra.md#6-reverse-transfer-to-the-decimal-floor) · [Internal review](r2-ex-e1e2-review-neon.md#24-hostile-check-on-reverse-transfer-c9-cdot-10n--4185-for-every-n-ge-2-6) |

The formal tail uses the sharp chord bound for the signed lattice error and the Phase 64 decimal coordinate exclusion $|ah|\ge257$. At $U=81$, $J=1{,}104$, the chord profile bounds the lattice error strictly below $95/2$. The scale comparison $Q_{1105}\le4419^{1105}\le9\cdot10^{4028}$ holds throughout $n\ge4{,}028$. For $U=418/5$, $J=1{,}244$ gives the corresponding $n\ge4{,}602$ floor. The Wave II signed proof uses the last scale $Q_k\le4q$, gets the positive first coordinate directly, and closes the $185\le k<260$ range with the existing sieve rows and their actual local hypotheses. The finite part bounds $qe$ in a nearest-integer cell by rational enclosures. [Formal tail and floor](../../NormalityChecker/Phase65DecimalEulerEffective.lean#L315) · [Wave III transcript](w3-lean-decimal-effective-sol.md) · [Wave III internal audit](r3-lean-decimal-effective-review-neon.md)

## 3. Comparison with published work

The results in this section are `External input` for comparison.

- C. S. Davis, *Rational approximations to e*, J. Austral. Math. Soc. A **25** (1978), 497–502, Theorem 1, proves $C(q)\gg\log\log q/\log q$ for unrestricted $q$. The matching upper estimate on infinitely many denominators gives $\liminf_{q\to\infty} C(q)\log q/\log\log q=1/2$. Applied to §1, this gives the all-start ceiling $L_e(i,j)<j+\log_b j-\log_b\log j+O_b(1)$ as $j\to\infty$. The lower bound for the product tends to zero and the positive floors here concern restricted denominators. [Davis, Theorem 1 and proof](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/0A59D34AF70DE5ED9A5F3FB1E3703976/S1446788700021480a.pdf/rational-approximations-to-e.pdf#page=2)
- V. Paşol and A. Zaharescu, *Sondow’s conjecture, convergents to e, and p-adic analytic functions*, Math. Z. **292** (2019), 499–511, §§2 and 4.2–4.3, give the interpolation precedent for these convergent denominators at odd primes, including a Strassmann argument. In their indexing $Q_k=q_{3k-1}$ for $k\ge1$. Appendix B3 needs coefficient bounds uniform in the signed pair, a count over the pair heights, and coverage at 2. [Journal record](https://doi.org/10.1007/s00209-019-02303-y) · [Phase 65 comparison](w1-e2-euler-lags-astra.md#4-literature-and-priority-audit)
- B. Adamczewski, Theorem 1 and Corollary 2, proves $p(k)-k\to\infty$ in every base for irrationality exponent 2, including $e$. Here $p(k)$ counts distinct length-$k$ factors of the entire digit word. The arXiv copy is dated 2012 and the journal publication is Math. Ann. **346** (2010), 107–116. [arXiv:1205.0961v1](https://arxiv.org/pdf/1205.0961v1#page=3) · [Journal article](https://doi.org/10.1007/s00208-009-0391-z)
- Y. Bugeaud and D. H. Kim give $\liminf p(k)/k\ge9/8$ and $\limsup p(k)/k\ge8/7$ for $e$ in their 2017 paper. Theorem 1.4 of the 2026 paper gives $8/7$ and $(1+\sqrt2)/2$, respectively, at irrationality exponent 2. Their 2019 first-return invariant is $r(k)=k+\min\{j:\exists\,i<j,\ L_e(i,j)\ge k\}$, so Theorem 4.2 gives $\liminf r(k)/k\ge2$ for $e$. The exclusions here bound individual pairs under the stated start and lag conditions. [2017, Theorems 1.4–1.5](https://arxiv.org/pdf/1510.00282v1#page=4) · [2019, Theorem 4.2](https://arxiv.org/pdf/1510.00279v3#page=9) · [Math. Scand. 132 (2026), 319–333](https://doi.org/10.2140/mscand.2026.132.319) · [arXiv:2510.02059v2, Theorem 1.4](https://arxiv.org/pdf/2510.02059v2#page=3)

Historical priority remains `Open` pending a full MathSciNet and zbMATH search, examination of the closest primary texts and their citation chains, and independent human referee review. [Prior internal literature audit](w1-e2-euler-lags-astra.md#4-literature-and-priority-audit)

## 4. Appendix B1–B2 arithmetic

The adjacent Padé denominators $Q_k$ and numerators $E_k$ have $Q_0=Q_1=E_0=1$, $E_1=3$, and each row obeys $V_{k+1}=(4k+2)V_k+V_{k-1}$ for $k\ge1$. Write $R_k=Q_ke-E_k$ and $K(q)=\max\{k:Q_k\le4q\}$. The determinant is $E_{k+1}Q_k-E_kQ_{k+1}=2(-1)^k$. If the nearest fraction coincides with $E_t/Q_t$, write $q=gQ_t$. The Padé error gives $C(q)\ge g^2/(4t+3)$ for $t\ge1$. Off coincidences, the half-integer reduction for $C(q)\le U$, $q\ge7$, $U\ge1$, $J\ge1$ and $Q_{J+1}\le q$ takes $J+1\le k\le K(q)$ and nonzero integers $a,h$ of equal parity with
```math
2q=aQ_k+hQ_{k-1},\qquad 2P(q)=aE_k+hE_{k-1},\qquad
\left|q(qe-P(q))-(-1)^{k-1}\frac{ah}{2}\right|<\frac{64U^2}{k}.
```
The branch assumes that $P(q)/q$ differs from $E_t/Q_t$ for all $t\ge J$. With $u=q/Q_k$ and $s=(-1)^{k-1}$ the exact identity is $q(qe-P(q))=suh+u^2Q_kR_k$, whose absolute value is $C(q)$. Substituting $u=(a+hQ_{k-1}/Q_k)/2$ isolates the signed half-integer. The determinant, Padé estimates and half-integer lemma are `Kernel-verified` inputs. [Lean determinant and error bounds](../../NormalityChecker/ClassicalDigitObstructions.lean#L36) · [Lean half-integer lemma](../../NormalityChecker/ComplementaryRadixBounds.lean#L1592) · [Signed derivation](w1-e2-euler-lags-astra.md#11-common-arithmetic-inputs)

**B1, `Paper proof`.** With $B=9$, or $B=17$ when $3\mid q$, set $A_9=16$ and $A_{17}=32$. For $q\ge7$, $J\ge4$ and $Q_{J+1}\le q$, the strict cut $2^{v_2(q)}>A_B(K(q)+1)$ gives $C(q)>B/2-16B^2/(J+1)$. The small-product sieve reduces to diagonal and signed seven forms. The GF-469 exact 2-adic valuations give linear bounds in $k+1$ for those forms. In particular, of $k-1,k+1$ at odd $k$, one is exactly 2 modulo 4, so their product has 2-part at most $2(k+1)$. For even $b$ this lowers the sufficient asymptotic coefficient in $i\,v_2(b)$ from $2+\varepsilon$ to $1+\varepsilon$ times $\log_2 j$, with the more precise threshold $\log_2 j-\log_2\log_2 j+O_b(1)$. The constants 16 and 32 and strictness of the cut are sharp for this general-denominator floor. The sharpness families approach products 2 and 8 on the boundary, with no assertion that their denominators are radix differences. [GF-469](../../docs/registry/GF.toml#L6854) · [Exact 2-parts, sieve and sharpness](w1-e2-euler-lags-astra.md#13-exact-2-parts-and-a-stronger-finite-theorem)

**The 5-adic input, `Paper proof`.** On each residue class modulo 5 the ratio $\rho_k=Q_k/Q_{k-1}$ preserves 5-adic distances. Comparing with the signed anchors $0,\pm1,\pm2$ gives valuations of $Q_k+Q_{k-1}$, $Q_k-Q_{k-1}$, $Q_k-7Q_{k-1}$ and $7Q_k-Q_{k-1}$ equal respectively to $v_5(k)$, $v_5(k^2-1)$, $v_5(k-2)$ and $v_5(k+2)$ for $k\ge2$, with $v_5(0)=+\infty$. The proof propagates the signed cross-determinant seed through its recurrence modulo 5. [B2 §2.4](w1-e2-euler-lags-astra.md#24-why-the-observed-5-adic-identities-hold) · [Internal B1–B3 audit](r1-e2-euler-lags-review-neon.md)

## 5. Scope of the exact checks

- **Decimal witnesses, `Kernel-verified`.** The left digit positions are $3,5,9,17,33,65,128,255,509,1017,2033,4065$. A pair starting at position $p$ covers $\lceil(p+1)/2\rceil\le n\le p-1$. Together they cover $2\le n\le4{,}064$ and overlap the $J=1{,}104$ chord tail in the 37 indices $4{,}028\le n\le4{,}064$. The last pair starts at digit 4,065 and reads digit 4,066 as well. The extra kernel pair at position 1 supports the prefix count. Lean proves the Taylor enclosure and the extraction of both digits and checks the concrete certificate booleans with `decide +kernel`. [Witnesses and window join](../../NormalityChecker/Phase65DecimalEulerEffective.lean#L608) · [Recorded witness audit](r3-lean-decimal-effective-review-neon.md#45-finite-decimal-digit-witnesses-and-tail-overlap)
- **Variable-lag census, `Finite certificate`.** The table counts all pairs with $0\le i<j\le65{,}536$, $j>c$ and $L_e(i,j)\ge j-c$, including starts below the arithmetic cut. Each entry is $(i,j,L_e(i,j))$. For $j\le c$ the comparison is vacuous. The binary $c=3$ census shows both parities. [Exact census](w2-ex-e1e2-astra.md#11-all-literal-exceptions-through-65536) · [Replay source](../../scripts/phase65_w2_ex_e1e2_astra.py) · [Internal replay](r2-ex-e1e2-review-neon.md)

| Base | Deficit $c$ | Complete list |
|---:|---:|---|
| 2 | 0 | $(0,3,4)$ |
| 2 | 1 | $(0,2,1)$, $(0,3,4)$, $(1,4,3)$, $(5,6,5)$ |
| 2 | 2 | $(0,3,4)$, $(2,3,1)$, $(1,4,3)$, $(5,6,5)$ |
| 2 | 3 | $(1,4,3)$, $(2,5,2)$, $(5,6,5)$, $(5,7,4)$, $(6,7,4)$. Only $(5,7,4)$ has even lag. |
| 4 | 0, 1 | None |
| 6 | 0, 1 | None |
| 10 | 0 | None |
| 10 | 1 | $(1,5,4)$ |

## 6. Exclusions at a variable lag

**B2 and Wave II, `Paper proof` with the `Finite certificate` in §5.** For each row, $L_e(i,j)<j-c$ when $j>c$ and either start test holds, subject to the finite exceptions and the decimal $c=1$ rule below. Set $H=H_b(j)=\max\{k:Q_k<4b^j\}$. One may use $K(q)$ in place of $H$ in the sharper column. [All-index theorem and tests](w2-ex-e1e2-astra.md#1-the-conclusions-and-their-limits)

| Base | $c$ | Sharper sufficient test | Simpler sufficient test |
|---:|---:|---|---|
| 2 | 0 | $2^i>8(H+1)$ | $3\cdot2^i\ge2j$ |
| 2 | 1, 2 | $2^i>16(H+1)$ | $3\cdot2^i\ge4j$ |
| 2 | 3, even $r$ | $2^i>32(H+1)$ | $3\cdot2^i\ge8j$ |
| 4 | 0 | $4^i>8(H+1)$ | $3\cdot4^i\ge4j$ |
| 4 | 1 | $4^i>16(H+1)$ | $3\cdot4^i\ge8j$ |
| 6 | 0 | $2\cdot3^i>H+1$ | $10\cdot3^i\ge j$ |
| 6 | 1 | $5\cdot2^i>2(H+2)$ | $25\cdot2^i\ge2j$ |
| 10 | 0 | $2\cdot5^i>H+1$ | $8\cdot5^i\ge j$ |
| 10 | 1 | $2\cdot5^i>H+1$, with the rule below | $8\cdot5^i\ge j$, with the rule below |

For decimal $c=1$ above the cutoff and $j>65{,}536$, retain a candidate only when $r>1$ and the following necessary conditions hold. With $D=\mathrm{lcm}(1,\ldots,64)=1182266884102822267511361600$, one needs $(r,i)\equiv(1,0)$ or $(-1,1)$ modulo $(D,D/2)$, and even $K=K(q)$ with $2q$ equal to $Q_K+17Q_{K-1}$ or $17Q_K+Q_{K-1}$. The congruence rule follows from the 24-lift `Finite certificate`. It gives at most one extra start above the sharper cutoff for a fixed $j$. This candidate must also pass the rational test below. The removal of the extra decimal strip exception in general is `Open`. [Decimal residues, candidate formula and spacing](w2-ex-e1e2-astra.md#4-the-extra-decimal-row-and-its-sparse-exceptions)

At $j>65{,}536$ take the starts below the sharper cutoff and, for decimal $c=1$, the possible extra start. Choose the first $t$ with $Q_t\ge2b^j$ and let $z$ be the least nonnegative residue of $qE_t$ modulo $Q_t$. Retain only starts with $b^{j-c}\min(z,Q_t-z)<2Q_t$. The Padé error makes this necessary for a match. If two starts survive, integer combinations of their denominators give $y$ with $0<y<b^j$ and $C(y)<1/j$, contradicting the bound $C(y)\ge1/(4H+8)>1/j$. Thus for each row and each $j>65{,}536$ at most one candidate survives. The strip survivors share a lag in each interval $T<j\le5T/4$, and at a fixed lag only $O(\log X)$ starts are below the cutoff for $j\le X$. The geometric cover gives $O((\log X)^2)$ possible pairs per row through $X$ and $O(\log X)$ distinct lags. Above-cutoff decimal candidates add at most $O(\log\log X)$ pairs by Padé index spacing. These bounds count candidates and hence bound actual matches. [Isolation and count proof](w2-ex-e1e2-astra.md#5-an-explicit-test-inside-the-strip)

The `Kernel-verified` digit conclusion used here is the decimal constant-run result for $r=1$ and $i\ge2$ from §2. The variable-lag exclusions and candidate counts use signed Padé lemmas from Lean together with the paper deductions and exact finite checks identified above.

## Appendix B3. Uniform sparsity for many multipliers

**`Paper proof`.** Fix $\ell\in\{2,3,5\}$, $0<\alpha\le1$, $\theta>0$ and put $H_q=\log_2q$. Let $\log^*X$ count the base-two logarithms needed to reach a value at most 1. There is an effective $C_0=C_0(\ell,\alpha,\theta)$ such that for $U,X\ge1$ the number of positive integers $q$ satisfying
```math
C_0 U\log_2(2U)\le H_q\le X,\qquad
v_\ell(q)\ge\theta H_q^\alpha,\qquad C(q)\le U
```
is $O_{\ell,\alpha,\theta}\bigl(U\log(2U)(1+\log^*X)\bigr)$. The lower height cut belongs to the uniform statement. The denominators are counted with their multipliers. [Precise theorem and constants](w1-e2-euler-lags-astra.md#3-b3-all-denominators-at-once)

For the proof, reduction of the nearest fraction gives $g^2<64UH_q$ for $g=\gcd(P(q),q)$ in this height range. The $Q_k$ are units at $2,3,5$, so a coincidence would force too large an $\ell$-part in $g$. The signed lattice reduction gives $k\ge64U$, $k\le H_q+3$ and $0<|ah|<4U$. There are $O(U\log(2U))$ signed pairs. For nonnegative integers $z$, the signed Bessel sum
```math
S(z)=\sum_{n\ge0}\frac{(-1)^n}{n!}\prod_{u=1-n}^{n}(z+u)=(-1)^zQ_z
```
terminates at $n=z$. On each class modulo $\ell^2$, after dividing out the common $\ell$-part of the coordinates, the combination of $S(k)$ and $S(k-1)$ interpolates to a restricted $\ell$-adic series. The determinant of its two endpoint evaluations bounds its least coefficient valuation. The factorial valuation bound controls the last coefficient of that valuation uniformly over the pair. Divided differences force two of a bounded number of consecutive qualifying indices to be $\ell$-adically close, hence far apart in their integer size. In a bounded number of sublists the heights satisfy $H'\ge2^{c_*H^\alpha}$, and two steps give $H''\ge2^H$. The number of heights in each sublist is $O(1+\log^*X)$. Counting reduced fractions at other primes has its own coincidence analysis. [Interpolation and spacing](w1-e2-euler-lags-astra.md#33-uniform-coefficient-bounds-on-each-class)

**All-lag near-doubling payoff.** If $\gcd(b,30)>1$, choose a shared prime $\ell$. For $i\ge j^\alpha$ the $\ell$-part of $q=b^i(b^{j-i}-1)$ has valuation $i\,v_\ell(b)$, and the denominator determines $(i,j)$. For $j\le X$ above the cut $1+C_0U\log_2(2U)/\log_2 b$, §1 and B3 give $O_{b,\alpha}\bigl(U\log(2U)(1+\log^*X)\bigr)$ pairs with $L_e(i,j)\ge j-\log_b U$. At a fixed deficit $d_0\ge0$ the finite initial range is absorbed and there are $O_{b,\alpha,d_0}(1+\log^*X)$ such pairs through $X$ with $L_e(i,j)\ge j-d_0$. The variable-$U$ initial range can cost $O_{b,\alpha}((U\log(2U))^2)$. The condition $i\ge j^\alpha$ is substantive for $0<\alpha<1$ and empty at $\alpha=1$. [All-lag application](w1-e2-euler-lags-astra.md#36-payoff-for-pairs-over-all-lags)

**Second-endpoint extension, `Paper proof`.** Fix $0<\alpha<1$ and $K\ge0$. For the distinct $j\le X$ admitting an integer $j^\alpha\le i<j$ with $L_e(i,j)\ge j-K$, W2-Ex-E2E3 gives $O_{b,\alpha}(b^K(K+1)(1+\log^*X))$ if $b$ has a prime factor dividing no $Q_t$, and the same bound plus $O_{b,\alpha}(\log X)$ in every base. At $K=(1-\varepsilon)\log_b X$ with $0<\varepsilon<1$, the latter bound is $o(X)$. Early endpoints cost at most the height cutoff itself. For a coincident denominator $q=gQ_t$ with $1\le g\le G$, the inequality $b^{j-1}\le q<b^j$ limits the number of second endpoints at this $t$ to $\lfloor\log_b G\rfloor+2$. The late coincident indices have tower spacing on finitely many lists, giving the additional logarithmic cost. This extension counts distinct second endpoints and does not require a fixed lag. [W2-Ex-E2E3, Theorem 1.2 and Corollary 1.3](w2-ex-e2e3-neon.md#L75)

**GF-550 §4 correction.** For a fixed multiplier $s$ and $q_n=sb^n$, a repeated fraction from shift $n_0$ costs $b^{2(n-n_0)}C(q_{n_0})$. At fixed $U$ the repeat length is $O_{b,s,U}(\log(2+n_0))$. Summing over the exponentially spaced first hits gives the unrestricted $O_{b,s,U}(\log(2+X))$ count through shift $X$ for general bases prime to 30. The uniform $O_{b,s}\bigl(U\log(2U)(1+\log^*X)\bigr)$ bound holds for primitive shifts $b\nmid P(q_n)$ in every base (with $n=0$ addable at cost one), and for all shifts when $\gcd(b,30)>1$. The fixed-multiplier result and B3 have different counting domains. [Phase 64 §4](../phase64/w1-e2-euler-allbases-astra.md#L95) · [Correction and scope](w1-e2-euler-lags-astra.md#6-wave-iv-record-correction)

## Open questions and separate follow-up

**`Open`.** OB-15 includes the unresolved superlogarithmic binary transition target $T_2(N)/\log N\to\infty$. OB-16 still asks for recurrence of each prescribed ternary digit beyond what is known. The restricted exponent $\mu_*(e;b)<2$ for some base is open. For consecutive literal changes at $t_j,t_{j+1}$, this asks for a strict upper bound below 1 on $\limsup (t_{j+1}-t_j)/t_j$. The E3a exact identities and opposite examples for general digit streams distinguish that target from superlogarithmic transitions. [Occurrence benchmarks](../../docs/benchmarks/occurrence-benchmarks.toml#L306) · [Literal-change analysis](w1-e3a-euler-literal-opus.md)

**E3b follow-up, `Paper proof`.** In base 2 or 3 let $t(n)$ be the first shift $j\ge n$ at which $\|(b-1)b^j e\|\ge1/(b+1)$, and set $d=2n-t(n)$. For sufficiently large $n$, after a near doubling the wait from every restart $t(n)+m$ with $\max(d,m)\le c_b n^{1/80}(\log n)^{79/80}$ is $O_b(\log n+d+m)$. The growing-strip theorem has uncomputed constants. Its separate effective cubic-range bound assumes $k\ge4096$ and $1024b^{\max(d,m)}\le(4k)^3$ at the balanced Padé index, and bounds the wait by $78\log_b(4k)$ using a `Finite certificate`. This controls reduced greedy waits after a near doubling. The positive share of literal-to-greedy matches needed for the transition application is `Open`. [Greedy restart theorem and limits](w1-e3b-euler-greedy-astra.md) · [Wave II transfer analysis](w2-ex-e2e3-neon.md)

The evidence vocabulary is `Kernel-verified`, `Lean-supported paper proof`, `Paper proof`, `Finite certificate`, `Conditional`, `External input` and `Open`. The cited Phase 64 conditional discrepancy applications retain their `Conditional` label. The results here concern repetitions, adjacent changes and denominator products. Digit frequencies, normality and the other open distribution statuses for BC-16 remain `Open`. All finite digit statistics are finite measurements. [BC-16](../../docs/benchmarks/classical-constants.toml#L397)
