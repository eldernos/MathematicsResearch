# Phase 47 · Wave 2 · Lane W2-A · Stoneham α₃,₅ in base 6: no macroscopic repeated factor in the pre-clearing gap

Let $x=\alpha_{3,5}=\sum_{i\ge1}1/(5^i3^{5^i})$, read in base 6. As in [W1-A2](w1-a2-stoneham-analytic-sonnet.md), at level $k$ put $q=5^k$, $D=q3^q$, $A_1=1$, $A_{k+1}=1+5\cdot3^{4q}A_k$, $P_k=A_k/D$, $s_k=\min\{s:6^s\ge D\}$, $g=g_k=q-s_k$. For a shift $n$ put $e=q-n$ and $S=S_n=2^n/3^e$. The digit *at shift* $n$ is the base-6 digit $a_{n+1}$ of $x$. The pre-clearing gap is $s_k\le n<q$. A *repeat* $(n,d,\ell)$ means $d\ge1$ and $a_{n+i}=a_{n+d+i}$ for $1\le i\le\ell$, i.e. the same word of length $\ell$ starts at shifts $n$ and $n+d$ (the occurrences may overlap). $R_{\max}(k)$ is the largest $\ell$ for which a repeat lies inside the gap.

**Labels.** *Paper proof*: proved here by hand. *External input*: uses a cited theorem that is not re-derived here. Here this is the $p$-adic Subspace Theorem of Schlickewei, in dimensions 3 and 2. *Barrier*: a proved statement that a class of arguments cannot work. *Finite certificate*: exact integer replay in [`scripts/phase47_w2_a_stoneham_opus.py`](../../scripts/phase47_w2_a_stoneham_opus.py) (197 checks; identical output and exit 0 under `python` and `python -O`; no floats, no true division, no asserts; about 65 s). *Open*: not settled. Finite digit statistics are finite measurements only. Cross-model review is not independent human peer review. Literature marked *recalled* was not re-read.

## 0. Summary

1. **No macroscopic repeated factor (Paper proof, External input).** For every $\eta>0$ there is an ineffective $k_0(\eta)$ such that for $k\ge k_0$ there is no repeat $(n,d,\ell)$ with $s_k\le n<q$, $\ell\ge\eta q$ and $n+d\le(5\log_63-\eta)q$. In particular $R_{\max}(k)=o(q)$. No word of length $\ge\eta q$ occurs twice in the gap, or reappears in the following cleared window (Theorem 1.2). This settles the Wave-2 candidate of W1-A2 §3: the threshold "$L\ge2d+\eta q$" of [W1-A2 Theorem 3.1](w1-a2-stoneham-analytic-sonnet.md#3-pushing-the-subspace-route-c) becomes "$L\ge d+\eta q$", which is the strongest form of the statement. The proposed three-term vector works. One degeneracy needs a separate step: the planes $x_2=6^dx_3$ contain every vector with a fixed $d$, so finitely many fixed periods must be removed by the two-dimensional theorem (§1, Step 3).
2. **Same theorem for α₂,₃ in bases 20 and 40 (Paper proof, External input).** The proof is uniform in $(b,c,B)\in\{(3,5,6),(2,3,20),(2,3,40)\}$ (Theorem 3.1).
3. **Corollaries (Paper proof).** The macroscopic repetition exponent tends to 1. The gap has maximal factor complexity at every scale $\theta q$. For any infinite word $\omega$ with linear factor complexity $p_\omega(m)\le Cm$, only finitely many levels have a gap factor of length $\ge\delta q$ that is also a factor of $\omega$ (§2).
4. **The within-gap matched obstruction survives at logarithmic scale (Paper proof, Barrier).** One correction to the brief: the within-gap non-repetition bound $R_{\max}=o(q)$ does **not** rule out the Thue–Morse models of W1-A2 Corollary 4.2. A repeat of digits forces a repeat of the skeleton, but not conversely, and the forced parity layer breaks the skeleton's repeats. At $k=7$ the Thue–Morse skeleton has $R_{\max}=8192$, while the model digits have $R_{\max}=19$ (*Finite certificate*). A de Bruijn skeleton gives matched models ($k\ge2$) that provably satisfy the within-gap bound $R_{\max}\le\lceil\log_2g\rceil+r_0-1=O(\log q)$ (for $r_0=O(k)$) and omit $\{4,5\}$, $\{0,1\}$ or $\{2,3\}$ on the free region $[s_k,q-r_0)$. Thus no level-wise argument using only the matched inputs of W1-A2 Theorem 4.1(a) together with the within-gap non-repetition conclusion $R_{\max}=o(q)$ (or even $R_{\max}\le\lceil\log_2 g\rceil+r_0-1$) proves a positive occurrence rate for every specified digit on the free region or the uniform one-digit gap law there (Theorem 4.1). Note that matching the *full* cross-clearance repeat exclusion of Theorem 1.2 is strictly stronger and remains open for matched models (as R3a showed, a matched de Bruijn model can have logarithmic within-gap repeats alongside a linear crossing-clearance repeat).
5. **Cross-level dictionary (Paper proof, Barrier).** $\xi_{k+1}\equiv\big((q\xi_k+\rho_k)^5-\rho_{k+1}\big)(5q)^{-1}\pmod{6^{g_k}}$, with $\rho_{k+1}\equiv\rho_k\pmod q$. The last $g_k$ digits of gap $k+1$ are therefore a 6-adic quintic image of gap $k$ (with triangular dependence from the least significant end). On the matched dyadic fibre $q\xi+\rho_k\equiv0\pmod{2^{g_k}}$, its 2-adic part is constant, and on the 3-adic unit locus $3\nmid(q\xi+\rho_k)$, its 3-adic part is an isometry. The map does not factor through single-digit histograms, even on that restricted domain (§5).
6. **Finite certificate.** $R_{\max}(k)=3,5,7,9,10$ for $k=3,\dots,7$ ($g=45,238,1204,6039,30216$). The longest common factor of the gap with the following cleared window is $4,5,7,9,10$. Both stay within $2\lceil\log_6g\rceil+2$ (§6).
7. **Open.** The one-digit gap test $\max_j|H_{k,d}(j)-j/6|=o(q)$ and $D^->0$; any effective $k_0(\eta)$; any rate $R_{\max}(k)=O(q/\log q)$; excluding macroscopic windows on at most two digits (which would force at least three distinct digits) or on at most three digits (which would force at least four) (§7).

## 1. The three-dimensional upgrade

**Lemma 1.1 (approximation; Paper proof).** Let $s_k\le n<q$, $d\ge1$, $\ell\ge1$ with $(n,d,\ell)$ a repeat, and let $h=6^d-1$. Then there is an integer $u\ge1$ with
$$
|u-hS|\ <\ q\,6^{-\ell}+T,\qquad T=\frac{2\cdot6^{n+d}}{5\cdot3^{5q}} .
$$
*Proof.* Let $z$ be the real number whose base-6 digits repeat $a_{n+1}\cdots a_{n+d}$ forever. Then $(6^d-1)z=P\in\mathbb Z$, and $z$ agrees with $\{6^nx\}$ on the first $d+\ell$ digits, because the first $d$ agree by construction and the next $\ell$ agree by the repeat. Hence $|\{6^nx\}-z|\le6^{-d-\ell}$ and $\|h6^nx\|\le h6^{-d-\ell}<6^{-\ell}$. Multiply by $q$. We have $q6^nP_k=2^nA_k/3^e\equiv S\pmod1$ because $3^e\mid A_k-1$ for $e\le4q/5$ (W1-A2 Lemma 1.1(c); $n\ge s_k>q/5$). Also $hq6^n(x-P_k)<6^dq6^n\cdot2/(5q3^{5q})=T$. So $\|hS\|<q6^{-\ell}+T$. Finally $hS\ge5S\ge5q$ since $2^n\ge q3^e$ is equivalent to $6^n\ge D$, so the nearest integer $u$ is positive. ∎

**Subspace Theorem (External input; Schlickewei 1977, primitive projective form as in [Adamczewski–Bugeaud, Ann. of Math. 165 (2007), Theorem E](https://annals.math.princeton.edu/wp-content/uploads/annals-v165-n2-p04.pdf)).** Let $\Sigma$ be a finite set of places of $\mathbb Q$ containing $\infty$. For each $v\in\Sigma$ let $L_{1v},\dots,L_{Nv}$ be linearly independent linear forms in $N$ variables with algebraic coefficients. For every $\varepsilon>0$ the nonzero primitive integer vectors $\mathbf x\in\mathbb Z^N\setminus\{0\}$ with $\prod_{v\in\Sigma}\prod_i|L_{iv}(\mathbf x)|_v\le H(\mathbf x)^{-\varepsilon}$, where $H(\mathbf x)=\max_i|x_i|$, lie in finitely many proper subspaces of $\mathbb Q^N$.

**Theorem 1.2 (no macroscopic repeat; Paper proof, External input).** For every $\eta>0$ there is $k_0(\eta)$ (ineffective) such that for $k\ge k_0$ there is no repeat $(n,d,\ell)$ with
$$
s_k\le n<q,\qquad d\ge1,\qquad \ell\ge\eta q,\qquad n+d\le(5\log_63-\eta)\,q .
$$
In particular (case $n+d+\ell\le q$) no word of length $\ge\eta q$ occurs at two distinct positions of the gap, so $R_{\max}(k)<\eta q$. The value $5\log_63=3.0657\ldots$ is $\lim s_{k+1}/q$, so the second occurrence may also lie anywhere in the following cleared window up to $\eta q$ before its end.

*Proof.* Under the hypotheses, $T\le\frac25\,6^{-\eta q}$ because $6^{(5\log_63)q}=3^{5q}$. Lemma 1.1 then gives
$$
|u-hS|\ <\ (q+1)\,6^{-\eta q}.\tag{1}
$$

*Step 1: the vector and the product.* Put
$$
\mathbf x=(x_1,x_2,x_3)=(3^eu,\ 2^{n+d}3^d,\ 2^n)\in\mathbb Z^3,\qquad \Sigma=\{\infty,2,3\}.
$$
At $\infty$ take $L_1=X_1-X_2+X_3$, $L_2=X_2$, $L_3=X_3$, which have determinant 1. At $p=2$ and $p=3$ take the coordinate forms. Since $3^e(6^d-1)S=2^{n+d}3^d-2^n$, we have $L_1(\mathbf x)=3^e(u-hS)$. The coordinates $x_2,x_3$ are $\{2,3\}$-units, so their three local factors multiply to 1 by the product formula. For $x_1$ the factors are $3^e|u-hS|\cdot|3^eu|_2\cdot|3^eu|_3=|u-hS|\,2^{-v_2(u)}3^{-v_3(u)}$. Hence
$$
\prod_{v\in\Sigma}\prod_{i=1}^3|L_{iv}(\mathbf x)|_v\ =\ |u-hS|\,2^{-v_2(u)}3^{-v_3(u)}\ \le\ |u-hS|.
$$
The factor $h\approx6^d$ that set the threshold $2d$ in W1-A2 Theorem 3.1 has disappeared. There $hS$ was a single coordinate $h2^n$, and $|h2^n|_2|h2^n|_3=2^{-n}$ does not cancel $h$. Here $6^d2^n$ and $2^n$ are separate $S$-units. The height satisfies $3^eu\le3^e(hS+1)\le6^d2^n+3^q$ and $6^{n+d}\ge6^{s_k}\ge3^q$, so $H(\mathbf x)\le2\cdot6^{n+d}\le2\cdot3^{5q}$. With $\varepsilon=\eta/8$, (1) gives a product below $H(\mathbf x)^{-\varepsilon}$ for all large $q$, because $(q+1)6^{-\eta q}$ is $o(6^{-\eta q(5\log_63)/8})$ and $(5\log_63)/8<1$. If $\mathbf x$ is not primitive, its gcd divides $x_3=2^n$. Dividing by it leaves the product unchanged (product formula) and lowers the height, so the primitive vector also satisfies the inequality. By the Subspace Theorem all such vectors, over all $k,n,d,\ell$ in the hypotheses, lie in finitely many planes $aX_1+bX_2+cX_3=0$ with $(a,b,c)\in\mathbb Z^3\setminus\{0\}$.

*Step 2: planes.* Fix one plane and a vector $\mathbf x$ on it. The exact identity
$$
ax_1+bx_2+cx_3\ =\ a\,L_1(\mathbf x)+2^n\big((a+b)6^d+(c-a)\big)
$$
together with $L_1(\mathbf x)=3^e(u-hS)$ and $3^e/2^n=1/S$ gives
$$
M:=\big|(a+b)6^d+(c-a)\big|\ =\ |a|\,\frac{|u-hS|}{S}\ \le\ |a|\,\frac{(q+1)6^{-\eta q}}{q}.
$$
$M$ is an integer, so $M=0$ as soon as $6^{\eta q}>2|a|$. Then $aL_1(\mathbf x)=0$.
- If $a\ne0$ then $3^eu=(6^d-1)2^n$. This is impossible, since $e\ge1$ and $3\nmid(6^d-1)2^n$.
- If $a=0$ then $b6^d+c=0$ with $b\ne0$, so $6^d=-c/b$, which fixes $d$.

Since there are finitely many planes, for $k$ large every remaining vector has $d$ in a finite set $F(\eta)$.

*Step 3: the finitely many fixed periods.* This step is necessary: for fixed $d$ the plane $X_2=6^dX_3$ contains every vector, so the 3-D theorem says nothing about it. For a fixed $d\in F(\eta)$ apply the Subspace Theorem in dimension 2 to $\mathbf y=(3^eu,2^n)$. At $\infty$ take the forms $Y_1-hY_2$ and $Y_2$, and at 2 and 3 the coordinate forms. The product is again $|u-hS|2^{-v_2(u)}3^{-v_3(u)}$ and $H(\mathbf y)\le2\cdot3^{5q}$, so the vectors lie on finitely many lines $\alpha Y_1=\beta Y_2$ with $(\alpha,\beta)\in\mathbb Z^2\setminus\{0\}$. On such a line $\alpha\ne0$ and $u=(\beta/\alpha)S$. If $\beta=h\alpha$ then $3^eu=h2^n$, which is impossible as before. Otherwise $|u-hS|=S|\beta/\alpha-h|\ge q/|\alpha|$, which contradicts (1) for large $k$. (W1-A2 Theorem 3.1 and [GF-418](../../docs/registry/GF.toml) would also cover this step inside the gap.) ∎

**Finite certificate (§3 of the script).** At each level the longest gap repeat $(n,d,\ell)$ is fed through the proof. The script checks $3^e\mid A_k-1$, $2^n\ge q3^e$, the identity $L_1=3^eu-(6^d-1)2^n$, the stronger tail-free rational-model inequality $|L_1|6^\ell<q3^e$ (valid for digits of $P_k$ inside the gap; Lemma 1.1 for $x$ carries the extra tail $T$), the exact local product $=|u-hS|2^{-v_2(u)}3^{-v_3(u)}$ in both the 3-D and fixed-$d$ 2-D set-ups, the plane identity on a $7^3$ grid of $(a,b,c)$, $L_1\ne0$, and that the vector lies on $X_2=6^dX_3$. At $k=7$, with $n=49746$, $d=6752$, $\ell=10$ and $e=28379$, one has $\lfloor\log_6(1/\text{product})\rfloor=4$ against $\lfloor\log_6H\rfloor=25996$. Finite levels carry no Subspace information. The theorem is purely asymptotic.

## 2. Consequences and sharpness

**Corollary 2.1 (Paper proof).** Fix $\delta>0$. For every $0<\eta<\delta$ and all sufficiently large $k$:
1. $R_{\max}(k)=o(q)$. Every constant run in the gap has length $<\eta q+1$. A run of length $r$ is a repeat at distance 1 of length $r-1$.
2. *Repetition exponent → 1.* If a gap factor of length $L\ge\delta q$ has period $d<L$, then $(n,d,L-d)$ is a repeat, so $L-d<\eta q$ and $L/d<1+\eta/(\delta-\eta)$ (a factor with $d=L$ already has exponent $1$). This contains W1-A2 Theorem 3.1 ($L/d\le2/(1-\eta/\delta)$) and GF-418 (bounded $d$).
3. *Maximal complexity at macroscopic scales.* For each fixed $\theta>0$ and every window $V$ of the gap with $|V|\ge\theta q$, $V$ has exactly $|V|-\lceil\theta q\rceil+1$ distinct factors of length $\lceil\theta q\rceil$.
4. *Linear-complexity words.* Let $\omega$ be an infinite word on $\{0,\dots,5\}$ with $p_\omega(m)\le Cm$ for all $m$. Sturmian words, Thue–Morse and fixed points of primitive morphisms are examples (*recalled* for the last two). Then for large $k$ no gap factor of length $\ge\delta q$ is a factor of $\omega$. *Proof.* Apply Theorem 1.2 with $\eta=\delta/(2(C+2))$. If $V$ is such a factor with $N=|V|\ge\delta q$, take $m=\lfloor N/(C+2)\rfloor\ge\eta q$ for large $k$. Then $p_V(m)\le Cm<N-m+1$, so a length-$m$ word repeats in $V$, contradicting Theorem 1.2. ∎

**Barrier 2.2 (linear threshold of the sufficient upper-envelope bound; Paper proof).** Using the sufficient upper-envelope bound $q6^{-\ell}+T$ in Step 1 (which omits the factors $2^{-v_2(u)}3^{-v_3(u)}$ and any sharper real proximity), every admissible primitive vector $\mathbf x'=\mathbf x/G$ ($G=\gcd(3^eu,2^n)\mid u$) satisfies $H(\mathbf x')\ge\max(3^e,2^n/G)\ge 2^{n/2}$ (since $G\mid L_1\ne0$ and $|L_1|\le 3^e/2$ give $G\le 3^e/2$, while the raw vector satisfies $H(\mathbf x)\ge 2^{s_k}$ with $\log_6 H\ge(\log_6 3)(\log_6 2)q>0.23q$). For any fixed $\varepsilon>0$, comparing the sufficient envelope $q6^{-\ell}$ directly against $H(\mathbf x')^{-\varepsilon}$ forces $\ell\gg\varepsilon q$. Thus fixed-$\varepsilon$ invocations of the Subspace Theorem using this sufficient upper envelope stop at linear repeat length $\ell\asymp q$. Reaching $o(q)$ would require either taking $\varepsilon\to0$ with quantitative control of the plane coefficients $|a|$ in Step 2 (not supplied by subspace-count bounds alone) or exploiting arithmetic cancellations beyond the generic envelope (*Open*).

**Relation to Adamczewski–Bugeaud (Condition $(*)_w$).** Their stammering criterion for algebraic $\alpha$ ([Adamczewski–Bugeaud, Ann. of Math. 165 (2007), §4, Theorem 5](https://annals.math.princeton.edu/wp-content/uploads/annals-v165-n2-p04.pdf)) uses $(b^{r+s},b^r,p)$ with $L_1=\alpha X_1-\alpha X_2-X_3$ and bounds the ratio of prefix length $|W|$ to repeated block length $|U|$ (Condition $(*)_w$(ii)), because the prefix length enters the height. Here the target $S=2^n/3^e$ is itself an $S$-unit ratio, so the position $n$ costs nothing beyond the global height $\exp(O(q))$. That is why repeats can sit anywhere in the gap, and why the threshold is linear in $q$ rather than in the period.

## 3. The two α₂,₃ cases

**Theorem 3.1 (Paper proof, External input).** Let $(b,c,B)$ be $(3,5,6)$, $(2,3,20)$ or $(2,3,40)$, with $B=q_0b^p$ and $(q_0,p)=(2,1),(5,2),(5,3)$. Let $x=\alpha_{b,c}$, $m=c^k$, $s_k=\lceil\log_B(mb^m)\rceil$, $d_{k+1}=cm\,b^{cm}$, $\Lambda_B=c\log_Bb$ (approximately $3.0657$, $0.6941$, $0.5637$), and let $a_k$ be the clearance shift ($m$, $(m+1)/2$, $m/3$). For every $\eta>0$ and $k\ge k_0(\eta)$ there is no repeat $(n,d,\ell)$ in base $B$ with $s_k\le n<a_k$, $\ell\ge\eta m$ and $n+d\le(\Lambda_B-\eta)m$.

*Proof.* The proof is that of Theorem 1.2 with the following substitutions. [Phase 46 W3 §1.2](../phase46/w3-escalation-sol.md#12-recurrence-and-the-missing-estimate-in-the-gap) gives, throughout the gap, $mB^nP_k\equiv S=q_0^n/b^e\pmod1$ with $e=m-pn\ge1$, and $S\ge m$. The tail is $(B^d-1)mB^n(x-P_k)<2mB^{n+d}/d_{k+1}\le\frac2c B^{-\eta m}$. Use the vector $(b^eu,\,B^dq_0^n,\,q_0^n)$, places $\{\infty\}\cup\{\text{primes of }bq_0\}$ ($\{\infty,2,5\}$ for α₂,₃) and the same forms. The product is $|u-hS|\prod_{p\mid bq_0}|u|_p\le|u-hS|$ (each $|u|_p\le1$), and $H\le2B^{n+d}\le2b^{cm}$. Non-degeneracy uses $b^eu\ne q_0^n(B^d-1)$: since $b\mid B$ and $\gcd(b,q_0)=1$, $b$ divides neither factor on the right, while $e\ge1$. For α₂,₃ the right side is odd and the left side even. The fixed-$d$ step is identical. The range is non-empty for large $k$ because the limiting ratio satisfies $\Lambda_B>1/p$ (equivalently $6<3^5$, $20<2^6$, $40<2^9$; note $a_k/m=1/2+1/(2m)$ for base 20). Since the statement weakens as $\eta$ grows, one may assume $\eta<\Lambda_B-1/p$. ∎

No finite certificate is given for bases 20 and 40 in this lane.

## 4. The matched obstruction after the upgrade

Recall from [W1-A2 Theorem 4.1](w1-a2-stoneham-analytic-sonnet.md#4-matched-obstruction-d) the matched family $A'=A_k+5^k3^{r_0}z$. All its members share the cleared orbit, $A_k$ mod $5^k3^{r_0}$, the last $r_0$ gap digits, the 2-adic law $\xi'\equiv\xi\pmod{2^g}$ and the digit-mass identity. Their gap digits are $d_j=p_j+2c_j$, with parity $p_j$ forced and skeleton $c_j\in\{0,1,2\}$ ($j>r_0$, counted from the right end) arbitrary.

**Correction (Paper proof + Finite certificate).** Since $c_j=\lfloor d_j/2\rfloor$, a repeat of the digits forces a repeat of the skeleton. The converse fails, because the parity $p_j$ depends on all earlier digits through $\xi\bmod2^g$. Uniform recurrence of a Thue–Morse skeleton therefore says nothing about repeats of the model's digits. Measured values:

| $k$ | $g$ | $R_{\max}$ skeleton TM | $R_{\max}$ digits TM01 / TM12 / TM02 | $R_{\max}$ digits DB01 / DB12 / DB02 (bound) | $R_{\max}$ digits C0 |
|---|---|---|---|---|---|
| 5 | 1204 | 426 | 13 / 16 / 11 | 9 / 9 / 9 (20) | 16 |
| 6 | 6039 | 2037 | 19 / 16 / 18 | 11 / 12 / 11 (22) | 28 |
| 7 | 30216 | 8192 | 19 / 22 / 20 | 14 / 13 / 14 (24) | 28 |

So the Thue–Morse models look as non-repetitive as the actual gap at every measured level. Whether they satisfy $R_{\max}=o(q)$ asymptotically is not claimed either way. The de Bruijn construction below settles the within-gap barrier without that question.

**Theorem 4.1 (log-scale within-gap non-repetitive matched models; Paper proof, Barrier).** Fix $k\ge2$ and an integer $0\le r_0<g$. Let $m_0=\lceil\log_2g\rceil\ge1$ and let $\beta$ be a binary de Bruijn sequence of order $m_0$, extended linearly by its first $m_0-1$ terms. Then all $2^{m_0}\ge g$ of its length-$m_0$ windows are distinct. Define skeletons on $j>r_0$ by $c_j=\beta_{g-j}$ (DB01), $1+\beta_{g-j}$ (DB12) and $2\beta_{g-j}$ (DB02). The corresponding matched models satisfy every input of W1-A2 Theorem 4.1(a). On the free region $[s_k,q-r_0)$ they omit the digits $\{4,5\}$, $\{0,1\}$ and $\{2,3\}$ respectively. Their within-gap repeat lengths satisfy
$$
R_{\max}(\text{model})\ \le\ m_0+r_0-1\ =\ O(\log q)\quad\text{when }r_0=O(k).
$$
*Proof.* Matching is W1-A2 Theorem 4.1(b). Read the gap in shift order, so the free region is an initial segment of length $g-r_0$, on which the skeleton reads $\beta_0\beta_1\cdots$. Take a within-gap repeat of the digits at reading positions $i<i'$ with length $\ell$. At every offset where the later copy lies in the free region, the earlier copy also lies in the free region, and at most $r_0$ offsets of the later copy enter the frozen suffix of length $r_0$. Hence if $\ell\ge m_0+r_0$, the first $m_0$ symbols of both copies lie in the free region; projecting via $d\mapsto\lfloor d/2\rfloor$ repeats a length-$m_0$ window of $\beta$ at distinct indices, a contradiction. Thus $\ell\le m_0+r_0-1$. ∎

*Consequence (Within-gap barrier).* Combine the matched inputs of W1-A2 Theorem 4.1(a) with the within-gap non-repetition bound $R_{\max}=o(q)$, or even with $R_{\max}\le\lceil\log_2 g\rceil+r_0-1$ (for $r_0=O(k)$). No level-wise deduction from those hypotheses proves a positive occurrence rate for every specified digit on the free region $[s_k,q-r_0)$ or the uniform one-digit gap law $\max_j|H_{k,d}(j)-j/6|=o(q)$ there (each individual model omits two digits on the free region, while full-prefix $D^\pm$ of a single finite translate equals that of $x$, and GF-365 already supplies a positive full-prefix word floor). As noted in R3a (`C1`), a matched de Bruijn model can still exhibit a linear repeat *crossing clearance* (e.g., at $r_0=0$ matching the last gap digit $v$ to the periodic extension of the cleared orbit yields a length-$\lfloor q/2\rfloor$ repeat at $n=q-1,d=q/5$; at $k=3$ the script's DB02 has within-gap $R_{\max}=4$ and a length-62 crossing repeat); whether matched models omitting two digits can also satisfy the full cross-clearance exclusion of Theorem 1.2 remains **Open**. (Separately, a uniform bound $R_{\max}<C\log g$ does force positive lower digit entropy $\ge 1/C$ on the gap by subadditivity, excluding concentration on a single digit, while leaving two-digit omission unobstructed.)

*What is not covered.* With three or two allowed digits, the parity is forced and the skeleton loses its freedom. With digits $\{0,1\}$ (model C0) the word is fully determined by $\xi\bmod2^g$. Its $R_{\max}=28$ at $k=6,7$ is a finite measurement. No proof is available that it, or any three-letter model, is macroscopically non-repetitive. Both excluding macroscopic windows on at most two digits (which forces at least three distinct digits) and excluding macroscopic windows on at most three digits (which forces at least four) remain **Open** here.

## 5. Cross-level dictionary

**Proposition 5.1 (Paper proof).** Let $\rho_k=2^qA_k\bmod q$ and $\xi_k=\lfloor2^qA_k/q\rfloor\bmod6^{g_k}$. Then:
1. $q\xi_k+\rho_k\equiv2^q\pmod{6^{g_k}}$.
2. $2^{4q}\equiv1\pmod{5q}$, hence $\rho_{k+1}\equiv-2^{q-2}\pmod{5q}$ and $\rho_{k+1}\equiv\rho_k\pmod q$.
3. $\xi_{k+1}\equiv\Phi_k(\xi_k)\pmod{6^{g_k}}$, where $\Phi_k(\xi)=\big((q\xi+\rho_k)^5-\rho_{k+1}\big)(5q)^{-1}$.

*Proof.* (1) is W1-A2 Theorem 1.3 multiplied by $q$. (2) holds because $\mathrm{ord}_{5^{k+1}}(2)=4\cdot5^k$ and $\rho_{k+1}\equiv-2^{5q-2}=-2^{q-2}2^{4q}$ (W1-A2 Theorem 1.3 at level $k+1$). (3) follows from $\xi_{k+1}\equiv(2^{5q}-\rho_{k+1})(5q)^{-1}\pmod{6^{g_{k+1}}}$, $g_{k+1}>g_k$, and $2^{5q}=(2^q)^5\equiv(q\xi_k+\rho_k)^5$. ∎

So the last $g_k$ digits of gap $k+1$ (shifts $[5q-g_k,5q)$, about a fifth of that gap) are a 6-adic polynomial image of gap $k$, with triangular dependence counting digits from the least significant end (output digit $j$ depends only on input digits $1,\dots,j$). On the matched dyadic fibre $q\xi+\rho_k\equiv0\pmod{2^{g_k}}$ (which contains the actual $\xi_k$), $\Phi_k(\xi)\bmod2^{g_k}$ is the constant $-\rho_{k+1}(5q)^{-1}$. On the 3-adic unit locus $3\nmid(q\xi+\rho_k)$, $y\mapsto y^5$ permutes the units mod $3^j$ for every $j$ (as $\gcd(5,2\cdot3^{j-1})=1$) and preserves $v_3(y_1-y_2)$ on each unit class mod 3, since $y_1^4+\cdots+y_2^4\equiv5\not\equiv0\pmod 3$ (and keeps opposite classes distinct mod 3), so $\Phi_k$ is a 3-adic isometry on that locus.

**Barrier 5.2 (no exact histogram factorization; Paper proof + Finite certificate).** Base-6 digit counts of $\xi$ do not determine the digit counts of $\Phi_k(\xi)\bmod6^{g_k}$, even on the restricted local domain $q\xi+\rho_k\equiv0\pmod{2^{g_k}}$ and $3\nmid(q\xi+\rho_k)$. For example (verified at $k=2$, $q=25,g=7,\rho_2=\rho_3=17$, noted in R3a `M3`), the base-6 words `0021543` ($3015$) and `0051423` ($6855$) share the same single-digit histogram and both satisfy $25\xi+17\equiv0\pmod{128}$ and $25\xi+17\equiv2\pmod3$, yet their $\Phi_2$-images mod $6^7$ are `3000043` and `0244323` with different histograms. (On the unrestricted ring, the script also checks digit reversals of $\xi_k$ for $k=3,\dots,6$.) Thus $\Phi_k$ does not factor through single-digit histograms, and yields no purely histogram-based count transfer from gap $k$ to gap $k+1$. Meanwhile the real mantissa satisfies $t_{k+1}=(q^4/5)t_k^5$ for $t_k=2^q/q$, a carry-coupled real map before base-6 renormalization. Whether a deeper arithmetic estimate on the actual sequence $\xi_k$ can exploit $\Phi_k$ remains open.

Measured counts (finite only): gap 6 has counts $(1050,1025,987,1000,992,985)$, and the last 6039 digits of gap 7 have counts $(1059,1020,1007,981,986,986)$.

## 6. Finite certificate

[`scripts/phase47_w2_a_stoneham_opus.py`](../../scripts/phase47_w2_a_stoneham_opus.py) contains 197 checks; all pass under `python` and `python -O` with identical stdout and empty stderr.

1. **Gap digits for $k=3..7$.** The closed form $\lfloor2^qA_k/q\rfloor\bmod6^g$ matches the independent remainder loop. The $k=7$ counts reproduce the W1-A1 row $(4969,5052,5111,5030,4989,5065)$.
2. **$R_{\max}$.** Computed by binary search over exact substring sets and by a suffix automaton. For $k\le5$ it is also checked by brute force over all $d$, using $R_{\max}=\max_d(\text{longest run of }w_i=w_{i+d})$. Both algorithms are cross-checked on 60 pseudo-random words and on a periodic control. W1-A2's excess $E(k)=\max_d(\text{run}_d-d)$ reproduces their table.

| $k$ | $g$ | $R_{\max}$ | $R_{\max}/g$ | $2\lceil\log_6g\rceil$ | $E(k)$ | $L_{\rm sq}(k)$ | witness $(n,d)$ | LCF(gap, cleared window) / window length |
|---|---|---|---|---|---|---|---|---|
| 3 | 45 | 3 | 1/15 | 6 | 1 | 3 | (90, 9) | 4 / 258 |
| 4 | 238 | 5 | 5/238 | 8 | 2 | 6 | (389, 7) | 5 / 1291 |
| 5 | 1204 | 7 | 1/172 | 8 | 2 | 8 | (2241, 209) | 7 / 6455 |
| 6 | 6039 | 9 | 1/671 | 10 | 3 | 10 | (10248, 3809) | 9 / 32277 |
| 7 | 30216 | 10 | 5/15108 | 12 | 5 | 12 | (49746, 6752) | 10 / 161386 |

$L_{\rm sq}(k)$ is the longest factor of exponent $\ge2$. The cleared window runs over shifts $[q,n_{\rm end}]$, where $12\cdot6^n5^k<d_{k+1}$ guarantees that the digits of $x$ equal those of the period-$5^{k-1}$ orbit; on the five measured levels $s_{k+1}-n_{\rm end}\in\{5,6,7,8\}$ (asymptotically $s_{k+1}-n_{\rm end}=\log_6 q+O(1)$, and the script checks $\le10$). For $k\le5$ these digits are checked against $P_{k+1}$.

3. **3-D vector identities at each witness** (§1).
4. **Negative controls.**
   - The cleared windows ($n\ge q$, where $e\le0$) have period $5^{k-1}$ and $R_{\max}=233,1166,5830,29152,145761$ ($k=3..7$), illustrating that dropping the gap condition $e\ge1$ admits linear repeats.
   - The preceding cleared orbit on $[q/5,s_k)$ has period $q/25$ and $R_{\max}=236,1169,5833$ ($k=4,5,6$), illustrating that dropping $n\ge s_k$ wholesale admits linear repeats (note that a small backward shift $n\ge s_k-\gamma q$ with $0<\gamma<\eta$ still keeps $S\ge q6^{-\gamma q}$ and admits a partial backward extension of Theorem 1.2, so the sharp left boundary is not located at $s_k$ itself).
   - A planted repeat of length $\lfloor g/10\rfloor$ is detected at $k=5,6,7$.
   - Reversing the digits of $\xi_k$ keeps the counts but changes the counts of the unrestricted $\Phi_k$-image.
5. **Matched models TM01/12/02, DB01/12/02 and C0** at $r_0=10$, $k=3..7$. The script checks matching modulo $2^g$, $3^{r_0}$ and $5^k$, the last $r_0$ digits, and that the digits of $A'/D$ equal the model digits (also by the remainder loop for $k\le5$). It checks the omitted digits on the free region, the de Bruijn property, the proved within-gap bound $R_{\max}\le m_0+r_0-1$, and (at $k=7$, TM01) skeleton $R_{\max}\ge g/8$ against digit $R_{\max}<g/1000$.
6. **Cross-level identity** (Proposition 5.1) for $k=2..6$, plus the 3-adic quintic bijection and isometry checks.

These measurements establish only the listed finite facts (several table entries, including the LCF and model maxima, are printed measurements rather than stored-constant assertions). They are not evidence for normality and have no bearing on Theorem 1.2, which is asymptotic.

## 7. Open

1. The gap test $\max_j|H_{k,d}(j)-j/6|=o(q)$ (W1-A1/A2), $D^->0$, and recurrence of a specified digit. By Theorem 4.1, within-gap non-repetition together with the matched inputs does not imply the free-region one-digit law or positive rates for all digits there.
2. An effective $k_0(\eta)$, or any explicit rate such as $R_{\max}(k)=O(q/\log q)$. This needs either control of the exceptional planes in the quantitative Subspace Theorem (Barrier 2.2) or a Baker-type substitute for an inequality in which $u$ is not an $S$-unit.
3. Excluding a macroscopic window on at most two digits (forcing at least three distinct digits) or on at most three digits (forcing at least four). By Theorem 4.1, a proof or barrier below four digits must work below one free binary choice per digit. Whether the forced two-letter model (C0) is macroscopically non-repetitive is itself open.
4. Matching the full cross-clearance exclusion of Theorem 1.2 in a digit-omitting matched model, and locating the sharp left boundary of backward extensions into $[q/5,s_k)$.
5. Priority: no MathSciNet/zbMATH search was made. Theorem 1.2 should be compared with Corvaja–Zannier-type results on $\|q\alpha^n\|$ and with Adamczewski–Bugeaud and Bugeaud's work on repetitions in expansions (*recalled*).

## 8. Milestone Checkpoint Card

| Item | Label | Evidence | Registry suggestion (not edited) |
|---|---|---|---|
| No repeat of length $\ge\eta q$ starting in the gap, second occurrence up to $(5\log_63-\eta)q$; $R_{\max}=o(q)$ | Paper proof; External input (Schlickewei $p$-adic Subspace Theorem, dims 3 and 2) | Theorem 1.2; script §3 identities | supersede W1-A2 Thm 3.1 and strengthen GF-418; inputs: Schlickewei |
| Same for α₂,₃ in bases 20 and 40 | Paper proof; External input | Theorem 3.1 (no finite certificate) | same GF entry, three cases |
| Repetition exponent → 1; maximal complexity at scale $\theta q$; no long common factor with linear-complexity words | Paper proof | Corollary 2.1 | same entry |
| Linear threshold of sufficient upper-envelope bound for this $S$-unit vector | Paper proof (Barrier) | Barrier 2.2 | new BA: "Subspace upper-envelope stops at linear scale" |
| De Bruijn matched models: within-gap $R_{\max}=O(\log q)$, two digits omitted on free region | Paper proof (Barrier) | Theorem 4.1; script §6 | extend the W1-A2 matched-obstruction BA |
| TM skeleton repeats do not transfer to digits | Finite certificate | §4 table | note only |
| Cross-level identity $\xi_{k+1}\equiv\Phi_k(\xi_k)\pmod{6^{g_k}}$; no exact histogram factorization | Paper proof; Barrier + Finite certificate | Prop. 5.1, Barrier 5.2 | fold into the W1-A2 dictionary GF entry |
| $R_{\max}(k)=3,5,7,9,10$; LCF $=4,5,7,9,10$ | Finite certificate | §6 table | none |
| Gap test, $D^->0$, effective $k_0$, two-/three-digit exclusion | Open | §7 | none; no benchmark status change |

**Base.** Commit `8842c2b25c97c1c841d6f6d3b1a3a407519e8e3a`, branch `research/phase-47-cross-radix-digit-laws`. **Replay.** From the repository root run `python scripts/phase47_w2_a_stoneham_opus.py` and `python -O scripts/phase47_w2_a_stoneham_opus.py`; both exit 0 with identical output. **Next action.** Lean formalization of the elementary parts: Lemma 1.1, the plane identity and Step 2's integer argument, the de Bruijn bound of Theorem 4.1 and Proposition 5.1. Leave the Subspace Theorem as a named hypothesis.

Cross-model review is not independent human peer review.
