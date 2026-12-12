# Sieves repel adjacent bits: a simply normal binary number with adjacent-bit contrast 3 − 8τ

**Phase 52 · Wave I · lane W1-W1 · Campaign VII (Protected Wildcard #1) · Sonnet 5.5 · 2026-12-05 (repaired after cross-provider review [`R1-W1-Sol`](r1-w1-wildcard-review-sol.md)).** Owned files: this note and [`scripts/phase52_w1_wildcard_sonnet.py`](../../scripts/phase52_w1_wildcard_sonnet.py). Replay: `python -I -B scripts/phase52_w1_wildcard_sonnet.py` and the same with `-O`. About 11 s, exit 0, last two lines `ALL CHECKS PASSED: 5151` and `RECEIPT sha256(stdout-before-receipt)=90fcce196601098cdc779fbe3b45bcdb1cee7bd9898d6a5d555e8eb48d16c8ff lines=81`.

| Artifact | SHA-256 |
| --- | --- |
| `scripts/phase52_w1_wildcard_sonnet.py` | `dfa005a545404226a32102b6442e8b91596da8712b80d18cbe2781fa8f983ced` |
| stdout before receipt (81 ASCII LF lines) | `90fcce196601098cdc779fbe3b45bcdb1cee7bd9898d6a5d555e8eb48d16c8ff` |

Stdout is byte-identical under `python -I -B` and `python -I -B -O`. It is written as bytes, so line endings do not depend on the platform. The script uses `int` and `fractions.Fraction` only: no float or complex literal, no `assert`, no true division. An embedded AST audit enforces this and limits imports to `ast`, `hashlib`, `sys`, `fractions`. Every check goes through `require`, which raises under `-O`. The 5,151 checks are not logically independent.

## Opening block

**(a) Desired conclusion.** An explicit infinite binary expansion that is provably *simply normal* (digit 1 has limiting frequency exactly 1/2, with an explicit error bound) while its adjacent-bit contrast $\lim \frac1N\sum_{n\le N}(-1)^{d_n+d_{n+1}}$ exists and is provably nonzero, with an exact value. Order-2 uniformity is then excluded even though the single-bit frequency is settled, which is the reverse of the situation for the classical constants (single-bit frequency open, order two unreachable).

**(b) Strongest established input.** The Chinese remainder theorem and elementary inclusion–exclusion, in the form of Mirsky's pattern theorem for squarefree integers (1940s) and its extension to $\mathcal B$-free sets: the indicator of a set of integers divisible by none of a pairwise coprime family $\mathcal B$ with $\sum 1/b<\infty$ has all word frequencies, given by explicit Euler products. Classical, not claimed as new; §2 reproves the version used.

**(c) First missing implication.** "Local conditions at different moduli are exactly independent, and the density is exactly 1/2" does **not** imply "adjacent positions are independent". Each modulus $b$ imposes a hard-core exclusion: $b$ cannot divide both $n$ and $n+1$. Hence $P(n,n+1\text{ both sieved in})=\prod(1-2/b)$ and not $\prod(1-1/b)^2$. The gap is the factor $\prod(1-(b-1)^{-2})<1$ and cannot be closed.

**(d) Proposed new arithmetic input.** Take the *digit sequence itself* to be the indicator of a CRT-product sieve, instead of a Lambert series, product or carry model. Choose the sieve $\mathcal B=\{F_j=2^{2^j}+1\}$. Its density telescopes to exactly 1/2, because $\prod_{j<k}F_j=2^{2^k}-1$ and $\prod_{j<k}(F_j-1)=2^{2^k-1}$. Its adjacent-pair statistic is $\prod(F_j-2)/F_j=\tfrac12\prod_{j\ge0}(1-2^{-2^j})=1-2\tau_{\rm TM}$, the Thue–Morse constant $\tau_{\rm TM}=0.41245403364\ldots$ appearing through $F_j-2=\prod_{i<j}F_i$ and the Thue–Morse product $\prod(1-y^{2^j})=\sum(-1)^{t(n)}y^n$.

**(e) Smaller result worth keeping.** Theorem 2: *no* binary sieve-indicator number of a nonempty pairwise coprime family is 2-normal. For density 1/2 the contrast equals $\prod_b(1-(b-1)^{-2})-1\in[-1,0)$ (strictly in $(-1,0)$ whenever $2\notin\mathcal B$, and $-1$ for $\mathcal B=\{2\}$). It can be made arbitrarily small by pushing the smallest sieve element up (Theorem 4), but is never 0. The same barrier holds for independent-sign sieves (Proposition 2.4).

**(f) Closest previous attempt and its exact countermodel.** The closest registered results are GF-03 and GF-04, where $E_2=\prod(1-2^{-k})$ is simply normal (with explicit all-prefix normalized error $O(N^{-1/2})$) while 00 has frequency 1/2, and $E_2/3$ has $D_N\to1/2$. They separate simple from order-2 normality through a carry mechanism: $E_2$ lies in $K_2$ and $E_2/3$ has $D_N\to1/2$. The Fermat sieve improves the simple-normality error rate to $O((\log N)/N)$ by a CRT-independent construction rather than carries. The heuristic that this lane refutes is "CRT independence of the local conditions, plus an exact density of 1/2, gives order-2 normality". The exact countermodel is the Fermat-free number $\xi_F$ of §3: $\#\{n\le N:d_n=1\}=N/2+O(\log N)$ and the local conditions are exactly independent, yet the contrast is $3-8\tau_{\rm TM}=-0.29963\ldots$ and $D_\infty\approx0.2710$.

## Evidence summary

| Item | Statement | Label |
| --- | --- | --- |
| Lemma 1, Theorem 1 | Word-frequency formula and positivity criterion for every pairwise coprime sieve $\mathcal B$ with $\sum1/b<\infty$ | **Paper proof** (classical in substance: Mirsky 1940s; reproved) + **Finite certificate** S4 |
| Theorem 2, Prop. 2.4 | Universal adjacent repulsion: $p_{11}=P_1^2\prod(1-(b-1)^{-2})$, no sieve number is 2-normal, same for sign sieves | **Paper proof** + **Finite certificate** S6 |
| Theorem 3(a)–(c) | Fermat sieve: density exactly 1/2, error $\le2^J<2\log_2N$; $\kappa=1-2\tau_{\rm TM}$; $\Gamma=3-8\tau_{\rm TM}=-0.2996322691\ldots$ | **Paper proof** + **Finite certificate** S1–S3 (30-digit enclosures, all $N\le2^{20}$) |
| Theorem 3(d)–(g), (i) | Block laws, lag law, language, effective pair rate, $D_\infty\in[0.270952,0.270983]$ | **Paper proof** + **Finite certificate** S2, S4, S5, S7 |
| Theorem 3(h) | $\kappa$ and $\Gamma$ are transcendental | **External input** (Mahler 1929 for the Thue–Morse constant; primary text not re-read in this lane) |
| Theorem 4 | For every $m\ge3$ a simply normal sieve with $\min\mathcal B\ge m$ and $-1/(m-2)<\Gamma<0$; defect inf $=0$, never attained | **Paper proof** + **Finite certificate** S9 (prefixes only) |
| §5 | Squarefree sieve: $P_1=6/\pi^2$, $p_{11}=\prod(1-2/p^2)=0.3226\ldots$, $\Gamma=-0.1412\ldots$ | **Paper proof** + **External input** ($\zeta(2)=\pi^2/6$) + **Finite certificate** S8 (enclosures to $2\cdot10^{-6}$) |
| Finite digit counts (S2, S4, S7, S8) | Agreement of observed frequencies over $2^{20}-16$ sampled starts with the laws within $2\cdot10^{-6}$ (S4 threshold $0.003$) | **Finite certificate**; finite measurements only, no asymptotic evidence |
| Normality or discrepancy of any `BC-*` or `BF-*` constant | Not addressed | **Open** |

**Benchmark and registry impact: none.** $\xi_F$ is not on the 50-constant roster and no roster status changes. No Lean was written. Nothing is Kernel-verified. Cross-provider review (`R1-W1-Sol`, verdict Revise) was completed and all Major/Minor/Nit findings have been repaired. Cross-provider AI review is not independent human peer review. No systematic external literature search was run beyond the references checked in `R1-W1-Sol`, so priority is provisional.

## 1. Setting and duplication audit

Let $\mathcal B=(b_1,b_2,\dots)$ be pairwise coprime integers $\ge2$ with $\sum1/b_i<\infty$. Put $S_{\mathcal B}=\{n\ge1:b_i\nmid n\ \forall i\}$ and $\xi_{\mathcal B}=\sum_{n\in S_{\mathcal B}}2^{-n}$. Its binary digits are $d_n=[n\in S_{\mathcal B}]$ whenever $\mathcal B\ne\emptyset$, because there are infinitely many zeros. For a finite $A\subset\mathbb Z_{\ge0}$ and a modulus $b$ let $\rho_b(A)$ be the number of distinct residues mod $b$ of the elements of $A$, and put $\kappa_{\mathcal B}(A)=\prod_i(1-\rho_{b_i}(A)/b_i)$. A word $w\in\{0,1\}^L$ has ones at $O\subseteq\{1,\dots,L\}$ and zeros at $Z$; it occurs at position $n$ when $d_{n+1}\cdots d_{n+L}=w$.

**Fermat sieve.** $F_j=2^{2^j}+1$, $j\ge0$ (3, 5, 17, 257, 65537, $F_5$ composite, …). The Fermat numbers are pairwise coprime and $\sum1/F_j<\infty$. Write $\xi_F=\xi_{\{F_j\}}$, "the Fermat-free number".

**Duplication audit** (keyword scan, no external search). `docs/results.md` has no "Mirsky" or "Sarnak" and no result on the binary indicator of a sieved set. The only $\mathcal B$-free hit is GF-201, an elementary $\mathrm{Dim_{FS}}=0$ reproof with no novelty claimed. The Fermat-number results GF-280, GF-298 and GF-460 concern Lambert and reciprocal series and Fermat-order denominators, not sieve indicators. The Phase 51 wildcards (Pisot gap absorption, Cahen in Sylvester radices) are disjoint. GF-03 and GF-04 are the nearest order-2 statements and use a different mechanism (see (f)).

## 2. The sieve calculus

**Lemma 1 (local density; Paper proof).** For any finite $A\subset\mathbb Z_{\ge0}$ (counting $n\ge 0$ with $n+a\ge 1$ for all $a\in A$; the empty set $A=\emptyset$ has density $\kappa_{\mathcal B}(\emptyset)=1$ trivially),
$$\lim_{N\to\infty}\tfrac1N\#\{0\le n<N:\ n+a\in S_{\mathcal B}\ \forall a\in A\}=\kappa_{\mathcal B}(A).$$

*Proof.* The case $A=\emptyset$ is trivial. For $A\ne\emptyset$, fix $J$ and put $M_J=b_1\cdots b_J$. The set $E_J=\{n:\ b_i\nmid n+a\ \forall a\in A,\ i\le J\}$ is periodic mod $M_J$. By the Chinese remainder theorem, $n\bmod b_i$ ($i\le J$) are independent and uniform, and $b_i$ kills exactly $\rho_{b_i}(A)$ classes. So $E_J$ has density $\prod_{i\le J}(1-\rho_{b_i}(A)/b_i)$ (zero if some $\rho=b_i$). The true set differs from $E_J$ only at $n$ where some $b_i$, $i>J$, divides some $n+a$. Those $n<N$ number at most $|A|\bigl(N\tau_J+\#\{i:b_i\le N+\max A\}\bigr)$ with $\tau_J=\sum_{i>J}1/b_i$. Since $\#\{i:b_i\le X\}\le J+X\tau_J$, the density error is $\le2|A|\tau_J+o(1)$. Let $N\to\infty$ and then $J\to\infty$. ∎

**Theorem 1 (word law and language; Paper proof, Finite certificate S4).** Every $w$ has a limiting frequency
$$f(w)=\sum_{T\subseteq Z}(-1)^{|T|}\ \kappa_{\mathcal B}(O\cup T).$$
If $\mathcal B$ is infinite, then $f(w)>0$ iff $\rho_{b_i}(O)<b_i$ for every $i$ (the ones miss a residue class mod every $b_i$). Otherwise $f(w)=0$.

*Proof.* $\prod_{z\in Z}(1-s(z))=\sum_T(-1)^{|T|}\prod_{z\in T}s(z)$ for the indicator $s$, then Lemma 1. If $\rho_{b_i}(O)=b_i$ then every $n$ has some $n+o$ divisible by $b_i$, so $f=0$. Conversely, suppose every $\rho_{b_i}(O)<b_i$. Choose $I$ with $b_i>L$ for $i>I$. For each $i\le I$ pick $r_i$ with $r_i+o\not\equiv0\pmod{b_i}$ for all $o\in O$. Give each zero $z$ a distinct index $i_z>I$ and the class $n\equiv-z\pmod{b_{i_z}}$ (it avoids all $o\in O$, as $|z-o|<L<b_{i_z}$). Applying the same finite-CRT plus summable-tail estimate as Lemma 1 on the resulting restricted arithmetic progression, all remaining indices $i>I$ avoid the $|O|$ classes and yield a subset of realizations of $w$ of positive density $\prod_{i\le I\text{ or used}}b_i^{-1}\cdot\prod_{\rm rest}(1-|O|/b_i)>0$. ∎

*Certificate.* S4 compares the formula with the exact period counts of the truncated Fermat sieves $J=2,3,4$ (periods 15, 255, 65535) for all 256 words of length 8 (64 of length 6 for $J=4$): equal as exact fractions. For the infinite sieve it encloses all $2^{16}$ word frequencies of length 16 at precision $2^{-1000}$, checks they sum to 1, that the positive-frequency words are exactly those whose ones miss a class mod 3 and mod 5, and that every other frequency is exactly 0.

**Theorem 2 (universal adjacent repulsion; Paper proof, Finite certificate S6).** Let $\mathcal B\ne\emptyset$ be nonempty, $P_1=\prod(1-1/b)$, $p_{11}=\prod(1-2/b)$ (zero if $2\in\mathcal B$) and $\Gamma(\mathcal B)=\lim\frac1N\sum_n(-1)^{d_n+d_{n+1}}$.

1. $p_{11}=P_1^2\prod_b\bigl(1-(b-1)^{-2}\bigr)<P_1^2$, because $(1-\frac1b)^2-(1-\frac2b)=\frac1{b^2}$ and $\frac{1-2/b}{(1-1/b)^2}=1-\frac1{(b-1)^2}$.
2. $\Gamma=1-4P_1+4p_{11}<(1-2P_1)^2$.
3. Hence **$\xi_{\mathcal B}$ is not 2-normal for any nonempty $\mathcal B$**. If it is simply normal ($P_1=\tfrac12$, equivalently $\prod(1-\frac1b)=\frac12$) then
$$\Gamma(\mathcal B)=\prod_{b\in\mathcal B}\Bigl(1-\frac1{(b-1)^2}\Bigr)-1\in[-1,0)$$
(strictly in $(-1,0)$ whenever $2\notin\mathcal B$, and $\Gamma=-1$ when $\mathcal B=\{2\}$).
4. For $k\ge2$, $f(1^k)=\prod(1-\min(k,b)/b)<P_1^k$, so every $k$-fold repulsion is strict (by strict Bernoulli when $k<b$, and a zero factor when $k\ge b$).

*Proof.* Stationarity of limiting frequencies gives $f(10)=f(01)=P_1-p_{11}$ and $f(00)=1-2P_1+p_{11}$, hence $\Gamma=f(00)+f(11)-f(01)-f(10)=1-4P_1+4p_{11}$. The rest is the displayed identity and $P_1>0$. For (4), Bernoulli's inequality $1-k/b\le(1-1/b)^k$. ∎

**Corollary 2.3 (lag law; Paper proof).** For a lag $h\ge1$, $P(d_n=d_{n+h}=1)=\prod_{b\nmid h}(1-\frac2b)\prod_{b\mid h}(1-\frac1b)$. Adjacent positions ($h=1$) are always negatively correlated, since no $b\ge2$ divides 1; a lag divisible by $b$ turns that factor positive.

**Proposition 2.4 (the barrier is not an artifact of 0/1 sieves; Paper proof, Finite certificate S6).** Let $e(n)=\prod_{b\in\mathcal B}(1-2[b\mid n])$ and $d_n=(1-e(n))/2$ (digit = parity of the number of sieve divisors, a model of independent local signs). By the same Chinese remainder argument $\mathbb E\,e=\prod(1-\frac2b)$ and $\mathbb E\,e(n)e(n+1)=\prod(1-\frac4b)$. Simple normality needs $\mathbb E\,e=0$, i.e. $2\in\mathcal B$. 2-normality additionally needs $\mathbb E\,e(n)e(n+1)=0$, i.e. $4\in\mathcal B$. But 2 and 4 are not coprime, so **no independent-sign sieve is 2-normal**. (S6 checks both product formulas exactly on seven test families.)

## 3. The Fermat telescoping

**Lemma 3.1 (Paper proof, Finite certificate S1).** (i) $\prod_{j<k}F_j=2^{2^k}-1$ and $F_j-2=\prod_{i<j}F_i$. (ii) $\prod_{j<k}(1-1/F_j)=2^{2^k-1}/(2^{2^k}-1)=\frac12+\frac1{2(2^{2^k}-1)}$, hence $P_1=\prod_{j\ge0}(1-1/F_j)=\tfrac12$ exactly. (iii) $F_{j+1}\ge2F_j$ for $j\ge1$, so $\sum_{j\ge K}1/F_j\le2/F_K$ for $K\ge1$. (iv) The $F_j$ are pairwise coprime.

*Proof.* (i) $F_j-2=2^{2^j}-1=\prod_{i<j}F_i$ by the factorization $x^{2^j}-1=(x-1)\prod_{i<j}(x^{2^i}+1)$ at $x=2$. (ii) is (i) and $\prod(F_j-1)=2^{\sum2^j}$. (iii) $F_{j+1}=(F_j-1)^2+1\ge2F_j$ for $F_j\ge5$. (iv) For $i<j$, $F_j-2=\prod_{l<j}F_l\equiv0\pmod{F_i}$, so $F_j\equiv2\pmod{F_i}$ and $\gcd(F_i,F_j)\mid2$; as $F_i$ is odd the gcd is 1. ∎

**Theorem 3 (the Fermat-free number $\xi_F$).** Let $\tau_{\rm TM}=\sum_{n\ge0}t(n)2^{-n-1}=0.412454033640107597783361368258\ldots$ be the Thue–Morse constant ($t(n)$ = parity of the binary digit sum) and $\kappa=\prod_{j\ge0}\frac{F_j-2}{F_j}$.

**(a) Exact simple normality with logarithmic error (Paper proof; Finite certificate S2).** $\xi_F$ is simply normal in base 2. For every $N\ge1$, with $J$ least such that $F_J>N$,
$$\Bigl|\#\{n\le N:d_n=1\}-\tfrac N2\Bigr|\le2^J,\qquad 2^J<2\log_2N\ (N\ge3).$$
*Proof.* For $N=1,2$ ($J=0$), the count bound $\le 1$ is immediate. For $N\ge 3$ ($J\ge 1$), only $F_0,\dots,F_{J-1}$ can divide an integer $\le N$, so the count is $\sum_{S\subseteq\{0..J-1\}}(-1)^{|S|}\lfloor N/\prod_SF\rfloor=N\prod_{j<J}(1-\frac1{F_j})-\sum_{S\ne\emptyset}(-1)^{|S|}\{N/\prod_SF\}$. The second sum is $<2^J-1$ in absolute value. By Lemma 3.1(ii), $N\prod_{j<J}(1-1/F_j)-N/2=N/(2(2^{2^J}-1))\le1$ because $2^{2^J}\ge N$. Minimality of $J$ gives $2^{J-1}<\log_2N$. ∎ (S2 checks the bound for **every** $N\le2^{20}$; the observed maximum of $|2\#\{d_n=1\}-N|$ is 6.)

**(b) The adjacent-pair constant (Paper proof; Finite certificate S3).**
$$\kappa=\tfrac12\prod_{j\ge0}(1-2^{-2^j})=1-2\tau_{\rm TM}=0.175091932719784804433277263483\ldots$$
*Proof.* $\frac{F_j-2}{F_j}=\frac{1-y^{2^j}}{1+y^{2^j}}$ at $y=\frac12$. The polynomial identities $\prod_{j<k}(1+y^{2^j})=\sum_{n<2^k}y^n$ and $\prod_{j<k}(1-y^{2^j})=\sum_{n<2^k}(-1)^{t(n)}y^n$ (S3 checks both for $k\le8$) give $\prod_{j<k}\frac{F_j-2}{F_j}=(1-y)\sum_{n<2^k}(-1)^{t(n)}y^n/(1-y^{2^k})$ exactly (S3 checks this for $k\le10$). Let $k\to\infty$: $\kappa=\frac12\sum_{n\ge0}(-1)^{t(n)}2^{-n}=\frac12(2-4\tau_{\rm TM})$. ∎

**(c) Order-2 contrast (Paper proof).** By Theorem 1, $f(11)=\kappa_{\{F_j\}}(\{1,2\})=\prod(1-2/F_j)=\kappa$, using $\rho_{F_j}(\{1,2\})=2$ for all $j$. So
$$f(00)=f(11)=\kappa,\quad f(01)=f(10)=\tfrac12-\kappa,\quad \Gamma=4\kappa-1=3-8\tau_{\rm TM}=\prod_{j\ge1}(1-2^{-2^j})-1=-0.299632269120860782266890946067\ldots$$
$\xi_F$ is simply normal in base 2, **not 2-normal**, and the contrast has the exact value above. The base-4 digit 3 has frequency $\kappa\ne\frac14$ (the parity of $n$ is independent of the odd moduli), so $\xi_F$ is not simply normal in base 4.

**(d) Block laws (Paper proof; Finite certificate S4).** Closed forms in $\mathbb Q+\mathbb Q\kappa$ for all words of length $\le3$: $f(111)=0$ (3 divides one of any three consecutive integers), $f(110)=f(101)=f(011)=\kappa$, $f(100)=f(010)=f(001)=\frac12-2\kappa=0.149816134560\ldots$, $f(000)=3\kappa-\frac12=0.025275798159\ldots$. Words of length 4 involve the further constant $\prod_{j\ge2}(1-3/F_j)=(15/16)H(1/16)$ where $H(z)=\prod_{j\ge0}(1-2z^{2^j})$ satisfies $H(z)=(1-2z)H(z^2)$, which is therefore itself a transcendental Mahler value (per `R1-W1-Sol`, citing Adamczewski's Mahler method; algebraic independence of $\kappa$ and $H(1/16)$ remains Open).

**(e) Lag law (Paper proof; Finite certificate S5).** $P(d_n=d_{n+h}=1)=\kappa\prod_{F_j\mid h}\frac{F_j-1}{F_j-2}$. The all-ones (and by symmetry all-zeros) two-point frequencies at all lags lie in $\mathbb Q\kappa$, while the mixed-pair frequencies $1/2-P(h)$ and contrasts $4P(h)-1$ lie in $\mathbb Q+\mathbb Q\kappa$. $P(h)$ exceeds $\frac14$ **iff $3\mid h$**: for $3\nmid h$, $\kappa\prod_{j\in D}\frac{F_j-1}{F_j-2}=\frac13\prod_{j\in D}(1-\frac1{F_j})\prod_{j\ge1,j\notin D}(1-\frac2{F_j})<\frac13\prod_{j\ge1}(1-\frac1{F_j})=\frac14$ (using Lemma 3.1(ii)), with supremum $1/4$ over $3\nmid h$ not attained, while for $3\mid h$ the factor 2 gives $\ge2\kappa\approx 0.35018>1/4$. S5 certifies this for all $h\le200$ and for every $D\subseteq\{1,\dots,7\}$.

**(f) Language (Paper proof; Finite certificate S4).** $\xi_F$ is **not disjunctive**: 111 never occurs. A word occurs iff its ones miss a residue class mod every $F_j$; for $L\le16$ only $F_0=3$ and $F_1=5$ matter. Admissible words by length $L=1,\dots,16$: 2, 4, 7, 13, 23, 37, 65, 106, 163, 268, 428, 640, 1029, 1566, 2251, 3621. Every admissible word has positive frequency. $\xi_F$ is irrational: it has arbitrarily long zero runs ($f(0^L)>0$ for all $L$) and infinitely many ones.

**(g) Effective pair rate and contrast (Paper proof; Finite certificate S2).** Let $J'$ be least with $F_{J'}>N+1$. Then
$$\bigl|\#\{n\le N:d_nd_{n+1}=1\}-N\kappa\bigr|<3^{J'}+3,\qquad \Bigl|\sum_{n\le N}(-1)^{d_n+d_{n+1}}-N\Gamma\Bigr|<4\cdot2^J+4(3^{J'}+3)+2.$$
*Proof.* For $J'=0$ ($N=1$) the bound is immediate. For $J'\ge1$, $d_nd_{n+1}=\prod_{j<J'}(1-[F_j|n])(1-[F_j|n+1])$ for $1\le n\le N$. Expanding gives terms indexed by pairs $(S,S')$; a term is nonzero only if $S\cap S'=\emptyset$ (a Fermat number cannot divide two consecutive integers). The empty assignment $(S,S')=(\emptyset,\emptyset)$ is counted exactly; the other $3^{J'}-1$ assignments each contribute error $<1$, so total rounding error is $<3^{J'}-1$, and the main term is $N\prod_{j<J'}(1-2/F_j)$. Finally $0\le\kappa_{J'}-\kappa\le4\kappa_{J'}/F_{J'}<4/(N+1)$ by Lemma 3.1(iii), giving total error $<3^{J'}+3$. The contrast bound follows from $(-1)^{d_n+d_{n+1}}=1-2(d_n+d_{n+1})+4d_nd_{n+1}$ and (a). ∎ S2 verifies the strong endpoint pair bound for every $N\le2^{20}$ and the exact identity $C_N=N-4\#_1+2d_1-2d_{N+1}+4\#_{11}$ and contrast bound at six values of $N$ (e.g. $C_N/N=-0.299632$ at $N=2^{20}$).

**(h) Transcendence (External input).** $\tau_{\rm TM}$ is transcendental (Mahler 1929; also Dekking 1977), hence $\kappa=1-2\tau_{\rm TM}$ and $\Gamma=3-8\tau_{\rm TM}$ are transcendental. (Whether $\xi_F$ itself is transcendental is Open; no claim.)

**(i) Exact asymptotic interval discrepancy (Paper proof; Finite certificate S7).** Since every word has a limiting frequency, $D_N(\xi_F;2)$ converges. Proof: let $D^{(L)}$ be the maximum of $|\nu(I)-|I||$ over dyadic intervals of level $L$, with $\nu(I)$ the limiting frequency. Then $\liminf D_N\ge D^{(L)}$. Every interval has an outer dyadic cover that is longer by at most $2^{1-L}$ and an inner dyadic subinterval that is shorter by at most $2^{1-L}$, so $\limsup D_N\le D^{(L)}+2^{1-L}$ for each $L$. Hence $D_N\to\sup_LD^{(L)}$. From the level-16 enclosures (S7, outward directed decimals):
$$D^{(16)}\in[0.270952247,\ 0.270952248],\qquad D_\infty(\xi_F;2)\in[0.270952247,\ 0.270982765],$$
with level-16 witness interval $[11426/65536,\,55910/65536)$ of length $0.6788$ and limiting mass $0.9497242$ (`R1-W1-Sol`'s independent level-17 cover sharpens the upper bound to $<0.270967507$; the exact continuous maximizer is not claimed). In particular $\xi_F\notin K_2$ ($D^+<1$) and $D^->0.27$, although $\xi_F$ is simply normal. The largest level-16 cylinder has mass $\le0.0342$. The lower bound already at the interval $[1/4,3/4)$ is $\frac12-2\kappa=(8\tau_{\rm TM}-3)/2=0.1498$.

Finite measurement (not asymptotic evidence): over $2^{20}-16$ sampled starts the observed frequencies of all words of length 4 and 8 agree with the law within $2\cdot10^{-6}$ (maxima $1.532\cdot10^{-6}$ and $1.868\cdot10^{-6}$; S4 threshold $0.003$), and the level-16 witness interval has observed frequency $0.949721$.

## 4. Arbitrarily small defect, never zero

**Theorem 4 (Paper proof; Finite certificate S9 on prefixes).** For every $m\ge3$ there is an infinite set $\mathcal B_m$ of distinct primes $\ge m$ with $\prod_{b\in\mathcal B_m}(1-1/b)=\frac12$ exactly. Consequently $\xi_{\mathcal B_m}$ is simply normal, $-1/(m-2)<\Gamma(\mathcal B_m)<0$, and the sieve numbers that are simply normal have $\inf|\Gamma|=0$, **not attained**.

*Construction.* Put $b_0=m-1$, $e_0=\frac12$ and $b_{k+1}=$ the least prime $>\max(b_k,m-1,1/e_k)$, $e_{k+1}=(e_k-1/b_{k+1})/(1-1/b_{k+1})$. Then $\prod_{i\le k}(1-1/b_i)=\frac12/(1-e_k)$ exactly (S9 checks this identity on every prefix, staying strictly within the deterministic 13-base Miller–Rabin cap $\le 10^{23}$). Since $b_{k+1}>1/e_k$ we have $e_{k+1}>0$ and $e_{k+1}<e_k$. If $e_k\to e_\infty>0$, then $1/e_k\le1/e_\infty$ is bounded while $b_k\to\infty$, so from some point $1/e_k<b_k$ and the $b_k$ are *consecutive* primes. Each step lowers $e$ by at least $(1-e_k)/b_{k+1}\ge1/(2b_{k+1})$ (as $e_k\le\frac12$), and divergence of the prime harmonic series $\sum 1/p=\infty$ (classical input) drives $e$ negative, a contradiction. So $e_k\to0$ and $\prod(1-1/b_i)=\frac12$. Finally $|\Gamma|<\sum_{b\in\mathcal B_m}(b-1)^{-2}<\sum_{k\ge m-1}k^{-2}<\frac1{m-2}$. ∎

The greedy for $m=3$ reproduces $3,5,17,257,65537$ (the Fermat primes) and then continues with $4294967311$, because $F_5$ is composite: $\Gamma\in[-0.29963227,-0.29963226]$. For $m=5,11,31,101,1009$ the outward directed enclosures of $\Gamma$ are $[-0.11073492,-0.11073491]$, $[-0.03295273,-0.03295272]$, $[-0.00866040,-0.00730425]$, $[-0.00288879,-0.00168308]$, $[-0.00059782,-0.00006480]$ (S9, prefix tails bounded by $(b_k-1)^{-1}$).

**Reading.** Every *single* fixed sieve fails 2-normality (Theorem 2), whereas along the greedy family $m\to\infty$ every fixed word frequency of $\xi_{\mathcal B_m}$ converges to its fair Bernoulli value $2^{-L}$ (while the real numbers $\xi_{\mathcal B_m}\to 1$ because their first $m-1$ bits are ones). Thus there is no single CRT-independent sieve reaching 2-normality, and the order-2 defect has no positive floor.

## 5. The squarefree number (a classical instance; Paper proof + External input)

For $\mathcal B=\{p^2\}$ the same theory gives $P_1=\prod_p(1-p^{-2})=1/\zeta(2)=6/\pi^2\in[0.60792522,\,0.60792726]$ (Euler's $\zeta(2)=\pi^2/6$ is **External input**), $p_{11}=\prod_p(1-2p^{-2})\in[0.32263210,\,0.32263426]$, and
$$\Gamma_{\rm sqf}=1-\frac{24}{\pi^2}+4p_{11}\in[-0.141180,\,-0.141162].$$
$P_1^2=0.3696\ldots>p_{11}$, as Theorem 2 predicts. By Theorem 1, a word is admissible iff its ones miss a residue class modulo **every** prime square $p^2$ (for lengths $L\le8$ only $p^2=4$ can be covered, giving $4^4-3^4=175$ of 256 words at length 8 and shortest forbidden word `1111`; at length 15 the word `101110111011101` misses residue 2 mod 4 yet covers all 9 residues mod 9 and is therefore forbidden). The effective rate is $|\#\{n\le N:\mu^2(n)=1\}-6N/\pi^2|\le2\lfloor\sqrt N\rfloor+4$ (S8, strong endpoint check for all $N\le10^6$, from $\#\mathrm{sqf}(N)=\sum_{d\le\sqrt N}\mu(d)\lfloor N/d^2\rfloor$). Level-8 cylinders give $\liminf D_N\ge0.2659$. This number is simply nonnormal and not disjunctive. The squarefree *indicator* digits are not the registry's squarefree Lambert value $E^*(2)$.

## 6. Scope, limits and priority

1. **This is a constructed number, not a roster constant.** Nothing here bears on the normality, discrepancy or occurrence status of any `BC-*`, `BF-*` or `OB-*` item. The contribution is to Objectives 1–4 for an explicit, computable infinite expansion, and a barrier for CRT-independence arguments.
2. **Classical background.** The word law for sieved sets is Mirsky's theorem in substance; the dynamical structure of $\mathcal B$-free systems — zero measure-theoretic entropy for the natural Mirsky measure, positive topological entropy equal to $P_1$ (in base-2 units) for the orbit-closure subshift, and non-Toeplitz behavior for infinite pairwise coprime families — is known (Sarnak; Cellarosi–Sinai; El Abdalaoui–Lemańczyk–de la Rue; Kułaga-Przymus–Lemańczyk–Weiss). Not claimed as new. Claimed (provisionally) as new: the Fermat telescoping density 1/2, the Thue–Morse closed form for the pair law, the universal repulsion identity and defect formula for density-1/2 sieves, the sign-sieve version, the $\le2\log_2N$ rate, the enclosure of $D_\infty$, and the greedy family with arbitrarily small defect. Priority is provisional.
3. **Finite statistics.** S2, S4, S7, S8 compare actual digits with the laws. They check the formulas and implementations; they are finite measurements and not evidence for any limiting claim.
4. **Chowla context (External input; not re-read here).** For the Liouville sign sequence the adjacent-bit contrast is the two-point Chowla correlation, established in logarithmic average by Tao (2016) (with a September 2026 preprint stating the ordinary two-point correlation, not audited here). The sieve barrier shows why a "multiplicative independence" heuristic cannot be taken for granted: independent local factors already repel.
5. **Not claimed.** Transcendence or complexity-based irrationality measures of $\xi_F$; a closed form for $D_\infty$; the exact limit measure's dimension or atomlessness; any statement in a base other than 2 beyond the base-4 remark; any fixed-radix statement about a classical constant.

## 7. Handoff for the synthesis lane

1. **New mechanism.** *CRT-independent sieve digits.* A binary expansion whose digit at $n$ is the indicator of "no modulus $b_i$ divides $n$" has an exact word law (Theorem 1) and a built-in adjacent-bit repulsion (Theorem 2). With the Fermat moduli the marginal telescopes to 1/2 and the adjacent pair law becomes a Thue–Morse–Mahler value.
2. **Exact hypotheses.** $\mathcal B$ pairwise coprime, $\sum1/b<\infty$, nonempty. Simple normality iff $\prod(1-1/b)=\frac12$. Infinite $\mathcal B$ is needed only for the positivity half of Theorem 1.
3. **Targets where it works.** $\xi_F$ and every $\xi_{\mathcal B_m}$ (simply normal, order exactly 1 and $\Gamma<0$); the squarefree number (exact frequency $6/\pi^2$); generalization to $k$-free numbers with $\mathcal B=\{p^k\}$.
4. **Harder application.** A *classical* constant whose binary digits are, or are conjugate to, a sieve indicator. No benchmark constant is known to have such a representation.
5. **First missing hypothesis there.** A CRT-product description of the digits: independence of the residues $n \bmod b_i$ at *different* moduli together with an indicator form of the digit. For $\ln2,\pi,e,\sqrt2$ the digits arise from carries of a rational series, not from a divisibility sieve, so the missing implication is a sieve representation itself, which is exactly what Theorem 2 shows would force order-2 failure.

## 8. Replay

```
python -I -B    scripts/phase52_w1_wildcard_sonnet.py
python -I -B -O scripts/phase52_w1_wildcard_sonnet.py
```

Both exit 0 with identical stdout (receipt hash `90fcce196601098cdc779fbe3b45bcdb1cee7bd9898d6a5d555e8eb48d16c8ff`, 81 pre-receipt lines). Group counts: S0 1, S1 121, S2 14, S3 35, S4 26, S5 449, S6 3,233, S7 6, S8 18, S9 1,248, total 5,151. Nothing outside the two owned files was edited, no Lean build was run, Hail was not used, and no git write command was issued.
