# Ternary doubling, missed norm flags and quadratic prefix extensions

**Paper proof.** Both outer ternary digits recur in an irrational $x$ exactly when the middle digit recurs in $2x$. For $\varphi,\sqrt5,\sqrt2,\sqrt8$, the high norm flags from Phase 55 count the ordinary ones up to a bounded error, using Ridout's theorem. There is also an elementary effective bound of two missed high flags per dyadic interval of starting positions. For $\varphi$, at every depth $n\ge14$ a square residue excludes explicit, symbolically extendible continuations through the cut $2n$. The forbidden continuations can have alternating balanced signs, bounded gaps and an aperiodic tail.

**Open.** OB-02 asks for every prescribed ternary digit of $\sqrt2$. Even one specified recurrent digit would advance it. The analogous named-digit targets here are $\varphi$ and $\sqrt5$, with $\sqrt8=2\sqrt2$ a companion. Irrationality supplies two unspecified recurrent digits in each number. This lane obtains a test for, and genuine restrictions on, a hypothetical avoider. A proof that a named root fires the test infinitely often is still missing. [OB-02](../../docs/benchmarks/occurrence-benchmarks.toml) · [Phase 55 frontier](../../docs/research-frontier.md)

The strongest prior joint input is the exact GF-470 partition of the $N$ positions among the ones of $x,x+1/2,2x$. Phase 52 identifies the three letters by a reflected ternary Gray code and proves that at least two members have infinitely many ones. It gives quantitative lower bounds for pairs, eliminates periodic shadowing as an explanation and leaves aperiodic alternating balanced signs possible when $x$ avoids one. Phase 55 gives a sufficient norm test for $\varphi,\sqrt2$. Its explicit alternating control takes successive gaps $1+(\operatorname{popcount}(k)\bmod 2)$, starting at $k=0$. It passes the earlier prefix congruences with gaps at most two. The arguments below use the actual larger root of a specified polynomial at both cuts. The sole external input is used in the bounded-error refinement in §3. [Phase 52, Theorems G, T and S](../phase52/w1-t-ternary-phi-opus.md) · [Phase 55 control](../phase55/w1-q-allbase-priority-astra.md) · [Phase 55 norm test, §4](../phase55/w2-ex-q-conv-exchange-astra.md)

## 1. Each change of carry selects an outer digit

**Paper proof.** Number fractional positions from one. Put $p_n=\lfloor3^nx\rfloor$, $s_n=\lfloor 2\cdot3^nx\rfloor$, and $c_n=s_n-2p_n=\lfloor2\{3^nx\}\rfloor$. Write $a_n=p_n-3p_{n-1}$, $e_n=s_n-3s_{n-1}$, and let $C_d(N;x)$ count $a_n=d$ for $1\le n\le N$. Subtracting the two floor recurrences gives

$$
e_n=2a_n+c_n-3c_{n-1}.
$$

Here $c_n$ is the incoming bit when multiplying right to left. Read in increasing position, the six possibilities are the following. Each entry is $(c_{n-1},e_n)$.

| $a_n$ | $c_n=0$ | $c_n=1$ |
|---|---|---|
| 0 | (0,0) | (0,1) |
| 1 | (0,2) | (1,0) |
| 2 | (1,1) | (1,2) |

Thus $e_n=1$ precisely at a flip. An upward flip $0\to1$ has $a_n=0$, and a downward flip $1\to0$ has $a_n=2$. If $M=C_1(N;2x)$ and $F_0,F_2$ are the numbers of these two kinds of flips, summation gives

$$
 F_0=\frac{M+c_N-c_0}{2},\qquad F_2=\frac{M+c_0-c_N}{2},\qquad
 \min(C_0(N;x),C_2(N;x))\ge\lfloor M/2\rfloor .
$$

These formulas include $N=0$, arbitrary integer parts of $x$, and a prescribed terminal carry. When $M$ is odd the extra flip selects 0 for $c_0=0$ and 2 for $c_0=1$. When $M$ is even the flip counts coincide. To attain the floor for any $N$, choose a carry path flipping at every position and take the corresponding alternating outer digits. Either prescribed terminal bit is realizable with an irrational tail in its half interval.

Infinitely many ones in $2x$ give infinitely many flips of both kinds. Conversely, if $2x$ has finitely many ones, the carry is eventually constant. Constant carry 0 precludes $a_n=2$, and constant carry 1 precludes $a_n=0$. Consequently

$$
 \{0,1,2\}\text{ all recur in }x
 \quad\Longleftrightarrow\quad
 1\text{ recurs in }x\ \text{and}\ 1\text{ recurs in }2x .
$$

The two witnesses on the right can use different subsequences. In fact $a_n=1$ forces $e_n\ne1$. Since $2\varphi=1+\sqrt5$, recurring ones in $\sqrt5$ are equivalent to recurrence of **both 0 and 2 in $\varphi$**. The same equivalence holds for ones in $\sqrt8$ and the two outer digits in $\sqrt2$. The finite bounds above apply verbatim to the companion counts.

This identifies the digit at every individual companion hit. At the first, third, fifth, and subsequent odd-numbered ones of $\sqrt5$, the digit of $\varphi$ is **2**. At the even-numbered ones it is **0**. For $\sqrt8$ the odd-numbered ones give **0** in $\sqrt2$, and the even-numbered ones give **2**. The initial carries of $\varphi,\sqrt2$ are 1 and 0 respectively.

The Lean declaration search at receipt $\mathtt{12f22054}$ covered carry, doubling, ternary, digit-count, word-count, alternation and partition declarations. The closest results are GF-470's partition, the coprime overlapping-word partition, and the one-prefix sufficient criterion. I found no declaration giving the two oriented flip counts or this full-alphabet equivalence. This is a paper proof. [GF-470 declaration](../../NormalityChecker/GlobalArithmeticBounds.lean#L185) · [Overlapping-word partition](../../NormalityChecker/ClassicalDigitObstructions.lean#L1261) · [Prefix criterion](../../NormalityChecker/ClassicalDigitBounds.lean)

## 2. The normalized norm at four successive nonzero positions

**Paper proof.** For the larger root $x$ of $X^2+BX+C$, put $D=\sqrt{B^2-4C}=2x+B$, $q=3^i$, $A_i=p_i+c_i$, $\tau_i=qx-A_i$, and $b_i=A_i-3A_{i-1}$. Thus $A_i$ is the nearest integer, $b_i\in\{-1,0,1\}$, and $c_i=\mathbf1_{\tau_i<0}$. Irrationality excludes all ties, and implies infinitely many nonzero $b_i$. The exact norms and derivative factors are

| Root | $Q_i=A_i^2+BqA_i+Cq^2$ | $D$ |
|---|---|---|
| $\varphi$ | $A_i^2-qA_i-q^2$ | $\sqrt5$ |
| $\sqrt5$ | $A_i^2-5q^2$ | $2\sqrt5$ |
| $\sqrt2$ | $A_i^2-2q^2$ | $2\sqrt2$ |
| $\sqrt8$ | $A_i^2-8q^2$ | $4\sqrt2$ |

Substitute $A_i=qx-\tau_i$. This gives $Q_i=-\tau_i(qD-\tau_i)$, with a positive second factor. At consecutive nonzero positions $i<j<k<l$, the sign of $\tau_i$ is $b_j$, by $\tau_i=3^{i-j}(b_j+\tau_j)$ and $|\tau_j|<1/2$. Also $a_i=b_i+3c_{i-1}-c_i$. At a zero balanced digit this gives an outer ordinary digit. At a nonzero digit it gives $a_i=1$ exactly when $b_i=b_j$, equivalently $b_iQ_i<0$. This fixes the endpoint that receives the one.

Write $U=3^{j-i}|\tau_i|=1+b_j\tau_j$, $R_i=3^{j-i}|Q_i|/(qD)$, and $\eta_i=1/(2q)$. For each of the four rows,

$$
 \tfrac12<U<\tfrac32,\qquad |R_i-U|=\frac{U|\tau_i|}{qD}
 <\frac{3}{4qD}<\eta_i .
$$

The shared error allowance follows from the four distinct derivative factors. A **high** flag $R_i\ge1+\eta_i$ gives $U>1$, $b_j=b_k$ and $a_j=1$. A **low** flag $R_i\le2/3-\eta_i$ gives $b_j=-b_k$ and $|\tau_j|>1/3$. Since $3^{k-j}|\tau_j|=1+b_k\tau_k<3/2$, this forces $k=j+1$ and $b_k\tau_k>0$. Hence $b_k=b_l$ and $a_k=1$. A position can be charged by at most its two preceding nonzero positions.

## 3. How many actual ones can a high-flag test miss?

**Paper proof.** A miss means that the next endpoint $j$ has $a_j=1$ and the window starting at $i$ fails the high threshold. In this case $U=1+|\tau_j|$, so the strict error estimate gives $|\tau_j|<2\eta_i=3^{-i}$. On the other hand $|\tau_j|>\tfrac12\,3^{j-k}$. Since $k-j$ is an integer,

$$
                       k-j\ \ge\ i .
$$

Of any three missed starts $i_1<i_2<i_3$, the third is at least the second nonzero successor of $i_1$. Thus $i_3\ge k\ge j+i_1>2i_1$. **At most two starts in $[L,2L]$ miss a high flag on an actual one**, for every integer $L\ge1$. This applies in particular to windows with neither flag. If $H(N)$ counts high flags with all four positions at most $N$, partitioning the starts into dyadic intervals yields the effective bound

$$
 0\le C_1(N;x)-H(N)\le3+2(1+\lfloor\log_2N\rfloor),\qquad N\ge1 .
$$

The first and the last two nonzero positions account for the boundary term 3 (and cover prefixes with fewer than four nonzeros).

**Paper proof using Ridout's theorem as external input.** The missed starts are in fact finite for each row in §2. The power-denominator corollary gives $\|3^hx\|>c(x,\epsilon)3^{-\epsilon h}$ for every $h\ge1$. Each $x$ is real algebraic of degree two and the prime set is $\{3\}$. At a nonzero position $i$ the upper bound $|\tau_i|<\tfrac32\,3^{i-j}$ then implies $j-i=o(i)$, and likewise $k-j=o(j)$. Along putative missed starts tending to infinity we would have $j/i\to1$ and $k-j\ge i$, a contradiction. Consequently $H(N)=C_1(N;x)+O_x(1)$, and eventually the high flag is **equivalent** to a one at $j$. The external theorem supplies no explicit last missed start here. The power-denominator form is printed in Bennett and Bugeaud, *Acta Arithmetica* 155 (2012), p. 259, equation (1.2), checked 2026-12-07. [Published equation (1.2)](https://www.impan.pl/shop/en/publication/transaction/download/product/83788#page=1) · [Ridout, *Mathematika* 4 (1957), 125–131](https://doi.org/10.1112/S0025579300001182)

## 4. A forbidden square residue after any sufficiently deep golden-ratio prefix

**Paper proof.** Work with $t=\varphi-1$, so $t^2=1-t$, $B=1,C=-1,D=\sqrt5$. Integer translation preserves all fractional digits, centered tails and norms. At the two cuts write $q=3^n,\ P=\lfloor qt\rfloor,\ u=qt-P,\ M=\lfloor q^2t\rfloor,\ v=q^2t-M,\ V=M-qP$. Then $qu=V+v$. The exact squaring equations are

$$
 \{q^2t^2\}=\{2Pu+u^2\}=1-v,\qquad
 M^2\bmod q^2=(2qPV+V^2)\bmod q^2 .
$$

The first equality uses $(qt)^2=(P+u)^2$, and the second uses $M=qP+V$. In particular the mixed product contributes to the residue. Substitution at the later cut gives $M^2+q^2 M-q^4=-q^2\sqrt5\,v+v^2$.

**The local test.** More generally let $m\ge4,\ h=3^m,\ M=\lfloor ht\rfloor$, and set $r=(M^2\bmod h)/h$. Suppose the actual word at positions $m,m+1$ is $20$. Then $c_{m-1}=1,c_m=0,\ e_m=1,\ b_m=-1,\ A_m=M$, and $v=\tau_m=\{ht\}\in(0,1/3)$. Put $w=\sqrt5\,v-v^2/h\in(0,1)$. The norm identity gives $r=1-w$. If

$$
                  52/100\ \le r\le\ 73/100 ,
$$

then $27/100\le w\le48/100$. In particular $1/9<v<2/9$, by $w\le\sqrt5\,v\le w+1/(9h)$ and $h\ge81$. The actual next trit $a_{m+2}$ is therefore **1**. This is also a Phase 55 norm fire at $m$. If $g=j-m$ is the next balanced gap, then $R_m=3^g w/\sqrt5$. At $g=1$ this is at most $1.44/\sqrt5<2/3-1/(2h)$. At $g\ge2$ it is at least $2.43/\sqrt5>1+1/(2h)$. The inequality $v>1/9$ forces $g\le2$. Both branches thus charge the same named endpoint $m+2$. Eventual omission of one excludes the whole displayed residue interval at every sufficiently late $20$ cut.

**Extendibility at every depth.** Fix *any* genuine prefix through depth $n\ge14$, with numerator $P$. Set $m=2n$. Append any $\{0,2\}$-core of length $n-9$. Reserve the last nine places through $m$ for a word of value $z$, and put 0 at $m+1$. There are two dictionaries of nine-trit words. Each has final letter 2, no $000$ or $222$, and prescribed first letter 0 or 2. **In each dictionary at least two different values of $z$ put the square residue in the forbidden interval.** All these symbolic continuations extend to an irrational one-avoiding tail. The residue excludes all of them as one-avoiding lifts of the actual quadratic. If the core has runs of length at most two, choose the dictionary beginning opposite its last letter. This also preserves the run bound at the junction. After the final $20$ one may continue with alternating runs of lengths one and two prescribed by Thue–Morse parity, beginning a new run with 2. On an outer-only tail a balanced nonzero occurs exactly at each change of ordinary trit, and its sign alternates. Thus these continuations preserve the bounded-gap, alternating, aperiodic control.

To prove the count, let $M_0$ be the numerator with the nine reserved digits set to zero and $h=3^m$. Both $M_0/h$ and $(M_0+z)/h$ lie in $[P/q,(P+1)/q)$ with $q=3^n\ge4782969$, and with $\lambda=1236068/10^6$ direct squaring gives $0<\lambda-2t<10^{-7}$. Writing $Z=19682\ge z$, the circular distance between $(M_0+z)^2/h$ and $M_0^2/h+\lambda z$ is at most

$$
 z\left|2\left(\frac{M_0}{h}-t\right)+\frac{z}{h}\right|+z|\lambda-2t|.
$$

- For every cut $m\ge n+10$ (including $m=2n$ for $n\ge14$), $h\ge3^{24}=282429536481$, so even with the same sign the quadratic term $z^2/h\le Z^2/3^{24}$ keeps the total bound at
$$
 \frac{2Z}{3^{14}}+\frac{Z^2}{3^{24}}+\frac{Z}{10^7}
 =\frac{16338318868509521}{1412147682405000000}\ <\ \frac{1}{80}.
$$
- For the first tree block $m=n+9$ there is no intervening core, so $M_0/h=P/q\le t$ and $2(M_0/h-t)\le0$ has opposite sign to $+z/h>0$; since $z/h<3^{-n}<2/3^n$, $|2(M_0/h-t)+z/h|<2/3^n$, giving the strictly smaller bound $2Z/3^{14}+Z/10^7<1/80$. (Repaired per `R1-TernQ-Grok` M-1; note also per N-1 that the modular congruence $M^2\equiv 2qPV+V^2\pmod{q^2}$ is generic for every base-3 floor sequence, while the golden arithmetic content lives in the mixed-term floor $\lfloor 2Pu+u^2\rfloor=q^2-P^2-M-1$.)

**Finite certificate.** Modulo $10^6$, the residues $1236068z$ have maximum cyclic gaps 75400 for the 28 words starting with 0 and 85144 for the 27 starting with 2. These include the wrap gap. All residues within each dictionary are distinct. A translate of either set meets every arc longer than $18/100$ at least twice, since its largest gap is less than $9/100$. Trimming $1/80$ from each end of the forbidden interval leaves length $21/100-2/80>18/100$. The two interior hits survive the error bound. The calculation uses only the carry at the late $20$ and the genuine early prefix. No assumption on how often that carry occurs is needed for the exclusion.

The argument also works with $h=3^m$ and any $m\ge n+9$ after the same genuine prefix, since the estimate needs only the common depth-$n$ interval. Consider the tree of outer-only extensions after that prefix. Discard a block of ten trits when it ends in $20$ and its square residue at the 2 is in the forbidden arc. After $k$ blocks at most $1020^k$ words survive. Each block has 1024 possibilities and loses at least four distinct nine-trit suffixes followed by 0. For a finite actual avoidance interval, allow one extra trit beyond the final block so the forced $m+2$ lies inside the interval. A bound on the waiting time for the true path would require a further argument.

**Finite certificate.** At $n=14$, exhaustive extension of the genuine golden prefix by all 32 five-trit outer cores excluded at least four and three suffixes per core in the two dictionaries, respectively. The *fixed*, ungrafted Phase 55 Thue–Morse control also separates. Start its nearest integer at 1 and its first balanced sign at $+1$, as in the original verifier. At $n=24,\ m=48$, the trits $a_m a_{m+1}a_{m+2}$ are $200$ and its square residue is

$$
 \frac{45904072658062646954908}{79766443076872509863361}
 \ \in\ [52/100,73/100].
$$

This prefix, including the final zero, violates the golden-root implication for every extension. Over $14\le n\le2047$ the same control has 140 such witnesses. It still satisfies $(Q_j-1)\bmod 3^{g+1}=3^g$ at every tested alternating successor of gap $g$, the earlier one-cut congruence. Integer translation of the control preserves its square residue modulo $3^m$.

## 5. Finite replay and open implication

**Finite certificate.** The entries below give ordinary ones, high flags and low flags. Only complete four-position windows in the indicated prefix are counted. The verifier also prints the number of windows and distinct charged positions.

| Root | 128 trits | 512 trits | 2048 trits | 4096 trits |
|---|---|---|---|---|
| $\varphi$ | 43, 41, 12 | 192, 189, 55 | 667, 665, 216 | 1330, 1328, 451 |
| $\sqrt5$ | 43, 42, 12 | 164, 164, 46 | 688, 686, 220 | 1384, 1382, 443 |
| $\sqrt2$ | 38, 37, 14 | 162, 160, 61 | 682, 679, 243 | 1361, 1359, 461 |
| $\sqrt8$ | 50, 48, 15 | 179, 179, 54 | 692, 692, 236 | 1393, 1393, 451 |

At 512 trits, $\varphi$ reproduces 353 complete windows and 189 distinct charged ones, and $\sqrt2$ reproduces 338 and 160. Through 4096 there were zero missed high flags at interior one-endpoints on all four roots. The golden two-cut mixed-term identity passed at every $n=1,\ldots,2047$. A total of 66 actual $20$ cuts in that range met the residue test. There are $2\cdot3^7=4374$ seven-trit input and terminal-carry pairs. Direct quadratic-free floor readouts using terminal tails $1/4,3/4$ checked every pair. Of these, 2186 had odd flip count and 2312 attained the lower bound. These are finite measurements.

The [standalone checker](../../scripts/phase56_w1_ternary_q_astra.py) takes no data files. Integer square roots give the ordinary and doubled prefixes. Separate polynomial inequalities bracket every ordinary and nearest prefix, and integer squares test each exact norm threshold. The mixed product is also enclosed directly between rational endpoints until its floor is certified. The self-AST check rejects true division, assertions, inexact literals and constructors, and potentially negative exponents. Nine mutations exercise these checks.

~~~
python3 -I -B scripts/phase56_w1_ternary_q_astra.py
python3 -I -B -O scripts/phase56_w1_ternary_q_astra.py
~~~

The source and stdout were byte-identical on Hail (Linux x86-64, CPython 3.14.4) and Windows (CPython 3.13.13). Both modes on both hosts exited 0 with 1062 stdout bytes and zero stderr bytes. Hail ran the exact source via an in-memory file descriptor, taking 2.406 and 2.520 seconds, respectively.

- Script SHA-256 — `2404d03f5732086ce2c3accb065bf0d40273b86a0c8aec16fa901ceedbfbfbb9` (post-`R1-TernQ-Grok` M-1 repair; pre-repair `820f389c97470f2bd742a5b2fbaa4ad610874f4a480531b42cf66b256629407c`)
- Stdout SHA-256 — `82313967f1f10ed83eccf385418e8e631b7cb716365610d6bd98a02dd1a94da4`
- Empty stderr SHA-256 — `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855`

**Open.** For a named root its middle-digit target is now equivalent to infinitely many high flags on its genuine balanced cuts. For OB-02 in full, the exact missing statement is infinitely many high flags for **each** of $\sqrt2$ and $\sqrt8$, on their own subsequences. A high-flag recurrence for $\sqrt8$ alone would identify both outer digits of $\sqrt2$. The golden-prefix exclusion leaves viable branches after each cut. Proving infinitely many visits of the genuine branch to the forbidden arc at actual $20$ cuts would suffice for the golden-ratio target. The proofs and code were self-reviewed against base receipt `12f22054afed354b832fb07b5944111a8ea523c9`, verified math commit `6feb54b15bc84bd15a0b4faca36d0ae255abe6eb`. Cross-model review is not independent human peer review.
