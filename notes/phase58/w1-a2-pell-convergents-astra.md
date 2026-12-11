# Pell convergents and early ternary visits

**Paper proof using External input.** For the convergents $p_n/Q_n$ of either $\sqrt5$ or $\sqrt2$, let $R_n=Q_n/3^{v_3(Q_n)}$. For every fixed $C>0$,
$$
 \max_{1\le t\le Cn}\log\gcd(Q_n,3^t-1)=o(n),
 \qquad \frac{\operatorname{ord}_{R_n}(3)}{\log Q_n}\longrightarrow\infty .
$$
The order is taken for $R_n>1$, which holds eventually. This excludes every subsequence on which a complete period, even modulo a divisor of size $Q_n^\delta$ for fixed $\delta>0$, fits into the convergent accuracy window. The first missing step for digit recurrence is a visit by the **specified Pell numerator** in an incomplete orbit, with the cut tending to infinity. A separate positive transfer gives a Wave II target. At $m\ge12$, a square residue of $\sqrt5$ in $[0,1/20000]$ forces **all three trits in both $\sqrt5$ and $\varphi$** within 6 and 13 places, respectively. For the square residue of $\sqrt2$, $[0,1/350]$ works for **both $\sqrt2$ and $\sqrt8$** within 6 and 3 places. Section 3 gives the sharp cut-independent radii for these lengths.

**Best prior bound.** At $m\ge4$, the square residue of $\sqrt5$ in $[4/81,1/2]$ forces a 1 in the next two trits (**Kernel-verified**). At $m\ge12$, $[0,1/20000]$ forces a 1 in the next six (**Paper proof**). The doubled words `102` and `120` and the eightfold word `111` force all three original digits in bounded aligned windows (**Kernel-verified**). The sharp continuous-tail thresholds and the extension to all actual cuts in §3 are **Paper proof** with a **Finite certificate**. The infinitude of hits in the Pell windows remains **Open**. [Phase 57 square-residue theorem](../../NormalityChecker/Phase57TernaryCarry.lean#L624) · [Phase 57 small residues, §2](../phase57/w1-a2-ternary-square-astra.md#2-two-forbidden-residue-intervals-at-arbitrary-cuts) · [Doubled words](../../NormalityChecker/Phase57TernaryCarry.lean#L81) · [Eightfold word](../../NormalityChecker/Phase57TernaryCarry.lean#L489)

## 1. The exact rational phase

Write $d=5$ or $2$, $x=\sqrt d$, $a=\lfloor x\rfloor$, $\alpha=a+x$, and $\alpha^n=p_n+Q_n x$ for $n\ge1$. Index $n=1$ is the integer convergent $a/1$. Since $x-a=1/(a+x)$, the continued fraction is $[a;\overline{2a}]$. Its numerator and denominator satisfy the recurrence $U_{n+2}=2aU_{n+1}+U_n$, with initial pairs $(1,0),(a,1)$. Conjugation gives
$$
 p_n^2-dQ_n^2=(-1)^n,\qquad
 Q_n=\frac{\alpha^n-(-1)^n\alpha^{-n}}{2x},\qquad
 \frac{p_n}{Q_n}-x=\frac{(-1)^n}{Q_n(p_n+xQ_n)} .
$$
In particular $p_n,Q_n$ are coprime. If $0<\epsilon<2$ and $h=3^m\le Q_n^{2-\epsilon}$, the circular distance between $u_m=\{hx\}$ and $v_{n,m}=\{hp_n/Q_n\}$ is at most $h/[Q_n(p_n+xQ_n)]\le Q_n^{-\epsilon}/(a+x)$, since every convergent here is at least $a$. More directly, the signed displacement before reduction is $-(-1)^nh/[Q_n(p_n+xQ_n)]$. For $y=(A x+B)/c$, multiply the displacement by $A/c$ and compute the rational phase modulo $cQ_n$ with numerator $A p_n+BQ_n$. We use $(A,B,c)=(1,0,1),(1,1,2),(2,0,1)$ for $x,\varphi$ (field $d=5$), and $\sqrt8$ (field $d=2$), respectively. The modulus $2Q_n$ in the golden-ratio formula retains the prefix parity.

Write $\langle z\rangle_q$ for the least nonnegative residue, $v=v_3(Q_n)$, and $g=\min(v,m)$. The exact answer before and after saturation is
$$
 \langle3^m p_n\rangle_{Q_n}
 =3^g\langle 3^{m-g}p_n\rangle_{Q_n/3^g}.
$$
From cut $v$ onward the seed is $p_n\bmod R_n$, with exponent $m-v$.

**Paper proof.** If $4\nmid n$, then $v=0$. If $4\mid n$, then $v=v_3(n)+2$ for $d=5$ and $v=v_3(n)+1$ for $d=2$. More generally the part of $Q_n$ supported on any fixed finite set $S_0$ of rational primes is $O_{S_0,d}(n)$. To see this, work in $(\mathbb Z/\ell)[X]/(X^2-d)$. The image of $\alpha$ is a unit by its norm. In the quotient of the unit group by the nonzero scalars its order $r$ satisfies $\ell\mid Q_n$ exactly when $r\mid n$. If $\ell\mid Q_k$, expansion of $(p_k+Q_k x)^s$ gives $Q_{ks}/Q_k\equiv s p_k^{s-1}\pmod\ell$. For $s=\ell$, the same congruence holds modulo $\ell^2$, since terms with odd power at least three of $Q_k$ retain $Q_k^2$ after division. Thus $v_\ell(Q_{rs})=v_\ell(Q_r)+v_\ell(s)$, including $\ell=2$. Multiplying these bounds over $S_0$ gives the claim. For $\ell=3$, $Q_1,Q_2,Q_3$ are nonzero modulo 3 and $Q_4=72,12$ in the respective fields. In particular $\log R_n=n\log\alpha+O(\log n)$.

## 2. How much of a Pell modulus can have a short period?

**External input.** Corvaja and Zannier, *A lower bound for the height of a rational function at S-unit points*, arXiv:math/0311030v2 (22 April 2004), Proposition 2, inequality (2.8), pp. 7–13, checked 10 December 2026. With absolute Weil-height normalization, for fixed $K,S$ and $\eta>0$, all but finitely many pairs of multiplicatively independent $S$-units $U,V$ satisfy
$$
 -\sum_{\nu}\min(0,\log\max(|U-1|_\nu,|V-1|_\nu))
 \le \eta\max(h(U),h(V)).
$$
Here $K$ is a number field and $S$ a finite set of places containing its archimedean ones. The source proves the exceptional pairs lie, apart from a finite set, on subgroups $U^i=V^j$. The Pell specialization below is a corollary. [Corvaja–Zannier, Proposition 2](https://arxiv.org/pdf/math/0311030v2#page=7)

**Paper proof.** Take $K=\mathbb Q(x)$, $S$ the archimedean places and those above 3, $U=\alpha^{4n}$, $V=3^t$. Their norms are 1 and $3^{2t}$, so any dependence forces the exponent of $V$ to vanish, and then $U>1$ forces the other exponent to vanish. Also $\alpha^{2n}-(-1)^n=2xQ_n\alpha^n$, so $U-1\in Q_n\mathcal O_K$. The integer $G=\gcd(Q_n,3^t-1)$ divides both $U-1$ and $V-1$ in $\mathcal O_K$. At the finite places over primes dividing $G$, the left side contributes at least $\log G$ in total by the product formula for the rational integer $G$. Every other contribution is nonnegative. The heights are $2n\log\alpha$ and $t\log3$. For $1\le t\le Cn$ they are $O_C(n)$, uniformly. Distinct index pairs give distinct $S$-unit pairs, so the finite exceptions disappear as $n\to\infty$. Sending $\eta$ to zero proves the gcd assertion.

For fixed $\delta>0$, every $D_n\mid R_n$ with $D_n\ge Q_n^\delta$ has $\operatorname{ord}_{D_n}(3)/n\to\infty$ along those indices. Otherwise $D_n\mid3^t-1$ for some $1\le t\le Cn$, contradicting the gcd bound. This applies to prime and composite divisors and to every progression of indices. It allows small short-period divisors, and also allows many such divisors whose orders have a large least common multiple.

Two arithmetic consequences will be useful when comparing phases. For $0\le i<j\le Cn$, the reduced denominator of $(3^j-3^i)p_n/Q_n$ is $Q_n^{1-o(1)}$, uniformly, by the gcd bound and $3^v=O(n)$. Also every common divisor of $R_n$ and $3^i p_n\pm3^j$ divides $3^{4(j-i)}-1$, since $p_n^4\equiv1\bmod Q_n$ and 3 is a unit modulo $R_n$. This second gcd is likewise $Q_n^{o(1)}$. These conclusions control exact modular coincidences. The arc test still requires an inequality on the least residue.

## 3. Inverse branches, margins and cutoffs

For each $y$, put $P_m=\lfloor3^my\rfloor,\ u=\{3^my\}$, and $r=(P_m^2\bmod3^m)/3^m$. If $y$ solves $y^2+By+C=0$, put $D=2y+B$. Then $D^2=20,5,8,32$ for $\sqrt5,\varphi,\sqrt2,\sqrt8$ in that order. Expansion gives $r=\{-w_m(u)\}$, where $w_m(u)=Du-u^2/3^m$ is strictly increasing on $[0,1]$. For a closed target $[b,c]\subset[0,1)$ its entire preimage on $0<u<1$ consists of the branches
$$
       j-c\le w_m(u)\le j-b,\qquad
       0<w_m(u)<D-3^{-m},\qquad 1\le j\le\lceil D\rceil .
$$
Inverting any clipped branch endpoint $s$ gives $2s/(D+\sqrt{D^2-4s/3^m})$. When $b=0$, the point $w_m(u)=j$ belongs to the branch. The endpoint $u=0$ would give an additional zero for a rational tail. Actual irrational tails have $0<u<1$. For every row below $j=\lceil D\rceil$ is empty even in the limit. The other branches are indexed in increasing order from 1 to $\lfloor D\rfloor$.

For fixed $g=(c-b)/4$, use the compact interval
$$
 J_j=\left[\frac{j-c+g}{D},\frac{j-b-g}{D}\right].
$$
A rational hit in $J_j$ allows a circular error of $g/(2D)$. Its enlarged interval lies strictly inside $(0,1)$. The lower endpoint of that enlargement satisfies $w_m>j-c$ exactly when
$$
       3^m>\frac{2(j-c+g/2)^2}{D^2g}.
$$
The upper endpoint always satisfies $w_m<j-b$. Thus the following are the exact first cuts for **strict containment of the enlarged interval**, with one entry per branch. The separate uniform forcing cutoff refers to all irrational tails, including tails outside these compact intervals.

- $\sqrt5,\ [4/81,1/2]$. Enlarged-interval cutoffs $0,1,2,3$. Two-trit forcing starts uniformly at 4.
- $\sqrt5,\ [0,1/20000]$. Cutoffs $9,10,11,11$. Six-trit forcing starts uniformly at **4**.
- $\varphi,\ [0,3/1000]$. Cutoffs $6,7$. Five-trit forcing starts uniformly at 5.
- $\sqrt2,\ [0,9/1000]$. Cutoffs $5,6$. Three-trit forcing starts uniformly at 2.
- $\sqrt8,\ [0,19/1000]$. Cutoffs $3,4,5,5,6$. Three-trit forcing starts uniformly at 4.

**Paper proof with Finite certificate.** For a word of length $L$ consisting of 0s and 2s, put $l=z/3^L,\ t=(z+1)/3^L$, where $z$ is its ternary value. The branch meets the open cylinder precisely if $w_m(l)<j-b$ and $w_m(t)>j-c$. All comparisons reduce to squaring nonnegative rationals. At $m\ge12$, $(Dl-l^2/3^{12},Dt)$ encloses the image for every $m$. The verifier excludes every branch on every outer cylinder. It also checks every integer $m$ from the stated uniform cutoff through 11. At one cut earlier, the respective intersecting $(z,j)$ are $(8,4),(656,4),(218,2),(20,2),(24,5)$. Strict overlap and $b<c$ give an irrational counterexample to any smaller *uniform* cutoff. For the finitely many earlier actual cuts, the verifier evaluates both the square residue and the word by integer square roots. The target is met only at $m=(2,3),(0,1),(0),(0),(0)$, respectively, and each of those words contains 1. Consequently **all five implications hold for the actual numbers at every cut $m\ge0$**.

For the rational interval $J=[1/8,1/6]$ in the question, an error of $1/128$ suffices at every $m\ge0$. With $l=1/8-1/128,\ t=1/6+1/128$, squaring yields $Dl-l^2>1/2,\ Dt<1-4/81$ for $D^2=20$. Moreover $[l,t]\subset(1/9,2/9)$, so the aligned word is `01`. Here a rational visit certifies the second digit directly as well as through the residue test.

For $c=2,w=11,15$ or $c=8,w=13$, the companion word at a cut is specified by $\lfloor27\{cu\}\rfloor=w$. Its exact branches have left endpoints $(27k+w)/(27c)$, width $1/(27c)$, and $0\le k<c$, with right endpoints excluded. Trim $1/(108c)$ from each end for compact cores and allow an error $1/(216c)$. These cores work already at $m=0$ and apply to all four roots. The doubled words `102` and `120` force all digits within three places, and `111` in the eightfold number forces them within five. The verifier also enumerates the original word cylinders intersecting each branch.

### A single small residue forces the full alphabet in two numbers

**Paper proof with Finite certificate.** Let $r_m(y)$ denote the square residue of the indicated root, and $m\ge12$. Define
$$
 T_5=356482/3^{13},\qquad \Delta_5=1-\sqrt{20}\,T_5,\qquad
 T_2=257/729,\qquad \Delta_2=1-\sqrt8\,T_2 .
$$
If $r_m(\sqrt5)\le\Delta_5$, the next 6 trits of $\sqrt5$ and the next 13 of $\varphi$ each contain all three digits. If $r_m(\sqrt2)\le\Delta_2$, the next 6 trits of $\sqrt2$ and the next 3 of $\sqrt8$ each contain all three. In particular $\Delta_5>1/20000$ and $\Delta_2>1/350$, by squaring. In either field, eventual absence of **any** digit in **either** member of the pair implies $r_m>\Delta_d$ for every sufficiently large $m$.

For the proof take $D=\sqrt{20}$ or $\sqrt8$ and $T=T_d$. Each possible branch $1\le j\le\lfloor D\rfloor$ obeys
$$
              T+\frac{j-1}{D}\ \le u\ <\frac{j+3^{-12}}{D}.
$$
Indeed $j-\Delta_d\le Du-u^2/3^m\le j$. The first member of either pair has tail $u$. In field 5 the other tail is $(u+b)/2$, where $b=(P_m+1)\bmod2$ because $3^m$ is odd. In field 2 it is $\{2u\}$. For each of these maps $(a u+b)/c$ and its stated length $L$, enumerate the integers between the floors of $3^L(a l+b)/c$ and $3^L(a t+b)/c$. Here $l=T+(j-1)/D_+$, $t=(j+3^{-12})/D_-$, and $D_\pm$ are the adjacent multiples of $10^{-15}$ bracketing $D$, obtained by integer square root. The last $L$ ternary places of every enumerated integer contain 0, 1 and 2. This also handles the integer carry in $2u$. The verifier exhausts all lifts and branches.

The radii are sharp for a test uniform over irrational tails and both permitted parity lifts, for these fixed word lengths and arbitrarily large $m$. On branch $j=1$ in field 5, the lower lift of $T_5$ lands on $178241/3^{13}$. The immediately preceding 13-trit word is **0100001111111** and lacks 2. In field 2 the word immediately before $T_2=257/729$ is **100111**, also missing 2. For any proposed radius greater than $\Delta_d$, fix an irrational $u<T_d$ sufficiently close that this defective word persists and $1-Du$ is smaller than the proposed radius. Then $0<1-Du+u^2/3^m$ is its residue in that radius at every sufficiently large $m$. Sharpness concerns the transfer based on unrestricted tails. The occurrence of such counterexample tails on a specific quadratic orbit is a separate question.

## 4. The surviving incomplete-orbit problem

**Paper proof.** At $n=2k$, the seed is specified by two opposite signs. With $\sigma=(-1)^k$,
$$
 Q_{2k}=2p_kQ_k,\qquad
 p_{2k}=2p_k^2-\sigma=2dQ_k^2+\sigma,\qquad
 p_{2k}\equiv-\sigma\pmod{2p_k},\quad p_{2k}\equiv\sigma\pmod{2Q_k}.
$$
The two moduli have gcd 2, their least common multiple is $Q_{2k}$, and their residues agree modulo 2. This determines the actual seed. Equivalently the least residue of $3^mp_{2k}$ modulo $Q_{2k}$ is the reduction of $2p_k\langle3^mp_k\rangle_{Q_k}-\sigma3^m$. Multiplying the two congruences by $3^{m-v}$ and reducing the reconstructed integer modulo $R_{2k}$ yields the post-saturation phase. For odd $n$ the actual seed is the specified square root of $-1\bmod R_n$.

**A small exceptional set with a specified test point.** Let $R=R_n>1$. Choose a block $m=v+i,\ldots,v+i+H-1$ in the accuracy window, $i\ge0,\ H\ge1$, and set $b=\min(\lfloor H/4\rfloor,\lfloor\log_{81} R\rfloor)$. Among all unit seeds modulo $R$, at most
$$
                  2R(79/81)^b
$$
miss $J=[1/8,1/6]$ throughout this block. Indeed $[11/81,13/81)\subset J$ contains two complete four-trit cylinders. At the $b$ disjoint four-trit blocks starting at $i,i+4,\ldots,i+4b-4$, an avoiding numerator has at most $79^b$ possible prefixes. Each corresponding interval contains at most $\lceil R/81^b\rceil\le2R/81^b$ grid points. Multiplication by $3^i$ permutes the units. For $H$ a positive constant times $\log R$, the number of exceptions is $O(R^{1-\delta})$ for some $\delta>0$.

**Smallest useful success.** It would suffice to show that for infinitely many $n=2k$ the signed CRT seed above lies outside this exceptional set of actual avoiders on any such blocks with $v+i\to\infty$, for $d=5$. It is also enough to exclude the seed from the explicit cover of $79^b$ cylinders. A single visit then forces a middle trit at $m+2$. For each of the four numbers, hits in its small-residue cores force a middle trit in its own bounded window. Unbounded visits in the companion cores force the full alphabet for that number. Middle-digit recurrence in $\sqrt5$ alone would give both outer digits recurrent in $\varphi$ by Phase 56. Middle-digit recurrence in $\sqrt8$ has the same implication for $\sqrt2$. [Phase 56 equivalences](../../NormalityChecker/Phase56ClassicalRecurrence.lean#L213)

**Conditional Fourier test for the same seed.** For an admissible finite collection of actual pairs, with probability weights and minimal cut tending to infinity along successive collections, write $z=v_{n,m}$, $c_0=7/48,\ K=1152$. One sufficient scalar inequality, on arbitrarily late collections, is
$$
 1+2\Re\sum_{h=1}^{K-1}(1-h/K)e^{-2\pi i h c_0}\,
                   \mathbb E\,e^{2\pi i h z}>1/2 .
$$
The left side is the mean Fejér kernel $K^{-1}|\sum_{j=0}^{K-1}e^{2\pi i j(z-c_0)}|^2$. Outside $J$ its value is at most $1/[K(2/48)^2]=1/2$, by $\sin(\pi t)\ge2t$ on $[0,1/2]$. Thus the inequality forces one visit. At fixed $m$, however, averaging across admissible convergent indices gives $|\mathbb E e^{2\pi i h z}-e^{2\pi i h u_m}|\le 2\pi |h|\max Q_n^{-\epsilon}$. Every infinite subsequence of convergents even has the same set of limiting phases with $m\to\infty$ in the window as the actual irrational orbit: one inclusion follows from this approximation, and for the reverse inclusion choose arbitrarily large indices on that subsequence for each cut of a converging orbit subsequence. An average over $n$ needs information about the moving cuts.

Bourgain–Konyagin's Theorem 2.1 controls sums over entire multiplicative subgroups of a prime field of cardinality at least $p^\delta$. Vandehey's Theorem 1.4 for incomplete Korobov sums assumes fixed finite prime support and starts at a length growing faster than $\log R$. The fixed-prime-support bound in §1 and the order bound in §2 explain why neither theorem supplies the scalar inequality for these moduli and cuts. [Bourgain–Konyagin, Theorem 2.1](https://www.numdam.org/item/10.1016/S1631-073X%2803%2900281-4/) · [Vandehey, Theorem 1.4](https://arxiv.org/pdf/1606.07911#page=3)

**Falsifying controls.** For every even $n$, substituting the unit seed 1 preserves the norm congruence $p^2\equiv1\bmod R_n$, the multiplicative period, and the reduced denominators of pairwise phase differences. On any post-saturation exponents $0\le j\le(1-\rho)\log_3R_n$ with fixed $0<\rho<1$ its phases are $\le R_n^{-\rho}<1/8$ eventually. Thus even growing blocks with these arithmetic properties can miss $J$. There is also a control with the genuine seed. For $\sqrt5,\ n=6$, the convergent is $2889/1292$. Its 144-step period visits $J$ at exactly $m=16,113,115,122$. The largest cut even at $\epsilon=0$ is 13. At the same modulus 248 of the 576 units visit $J$ by cut 13, while the Pell numerator misses. A count over alternative seeds does not establish the required quantifier.

## 5. Reproducible finite evidence

**Finite certificate.** At $\epsilon=1/2$ the verifier tests $3^{2m}\le Q_n^3$ without logarithms. For the narrow $\sqrt5$ target the actual triples $(n,m,\text{next word})$ are $(16500,32415,110002)$, $(34000,66087,200010)$, and $(27000,52432,220011)$, in wrap branches $2,3,4$. Each rational phase lies in its compact $J_j$. Direct radical prefixes independently verify the residue and word. For the broad rational core, $(128,41)$ gives `01`. The script checks narrow hits in every listed branch of $\varphi,\sqrt2,\sqrt8$ and hits for each of the three companion words for each of the four numbers. The two joint $\sqrt2,\sqrt8$ tests have compact rational-radius witnesses on both branches at $n=m=128,1286$, respectively. These are selected witnesses. The threshold enumerations in §3 are exhaustive.

The script also checks both Pell recurrences, the exact norm, denominator valuation, saturated and unsaturated phases, unit congruence, and doubled-seed CRT for $1\le n\le256$ in both fields. Its AST guard rejects true division, assertions, and inexact numerical types/literals. Local runs used Windows x86-64, CPython 3.13.13. Hail independently replayed the same source bytes on Linux x86-64, CPython 3.14.4. The two commands on each host returned exit 0, empty stderr, and identical 1,683-byte ASCII stdout with LF line endings. [Verifier](../../scripts/phase58_w1_a2_pell_astra.py)

```sh
python -I -B scripts/phase58_w1_a2_pell_astra.py
python -I -B -O scripts/phase58_w1_a2_pell_astra.py
```

- Script SHA-256 `d36572f997e06454b3ca5443e31c5880554ade56be4334652c88c3d7cb9f8508`
- Stdout SHA-256 `1d2d2ba1e4e7883337e726efa45d2746e69eb3dc24ffc9000ee2ae671a636eda`

Self-review against repository base `cfe6a7ed4c0e967e710e0cd3be28db5c11006695`. The asymptotic order bound uses the external gcd estimate. The finite run checks the Pell identities. The primary recurrence verdict is **incomplete, with the smallest missing implication in §4**. Cross-model review is not independent human peer review.
