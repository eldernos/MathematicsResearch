# Phase 47 · Lane A2 · Stoneham α₃,₅ in base 6: analytic, discrepancy and obstruction route

Let $x=\alpha_{3,5}=\sum_{i\ge1}1/(5^i3^{5^i})$ and read it in base 6. At level $k$ put $q=5^k$, $D=q3^q$, $s_k=\min\{s:6^s\ge D\}$, $g=q-s_k$ and $e=q-n$. The pre-clearing gap is the set of shifts $s_k\le n<q$. Write $A_1=1$, $A_{k+1}=1+5\cdot3^{4q}A_k$, $P_k=A_k/D$ and $y_n=\{6^nP_k\}$. The open target is the one-digit test of [Corollary 12 of the Phase 46 transfer note](../phase46/w1-bc-stoneham-transfer-sol.md#4-exact-pre-clearing-laws-c1): $\max_j|H_{k,d}(j)-j/6|=o(q)$.

**Labels.** *Paper proof* = proved here by hand. *External input* = uses a cited theorem that was not re-derived. *Conditional* = reduces to a named unproved estimate. *Barrier* = a proved statement that a class of arguments cannot work. *Open* = not settled. *Finite certificate* = exact integer replay in [`scripts/phase47_a2_stoneham_analytic_sonnet.py`](../../scripts/phase47_a2_stoneham_analytic_sonnet.py), 101 checks, run under `python` and `python -O`, no floats, no asserts. Cross-model review is not independent human peer review. Literature statements marked *recalled* were not checked.

## 0. Summary

1. **Closed form of the whole gap (Paper proof).** $A_k\equiv(5^k-1)/4\pmod{5^k}$, and the gap digits of $x$ are exactly the $g$ low base-6 digits of the integer $N_k=\lfloor 2^qA_k/q\rfloor$. Equivalently they are the digits of $\xi_k\equiv(2^q-\rho_k)q^{-1}\pmod{6^g}$ with $\rho_k=2^qA_k \bmod q$. The new layer is the digit string of $\lfloor2^q/q\rfloor$ read from the top. It is of size ≥ 1 throughout the gap and is never a perturbation of the periodic layer (§1).
2. **Why power-saving incomplete-sum bounds are vacuous in the gap (Barrier).** For positive shifts $m>0$, Weyl–van der Corput differencing multiplies the frequency by $6^m-1$ (preserving the $3^e$ modulus component when $3\nmid h$) and lowers no complexity. Every incomplete-sum bound with power error $\ge cQ^{\kappa}$ ($\kappa>0$) for the effective modulus $Q=5^k3^{e}$ is vacuous on gap windows with $e\ge C_\kappa$ because the window length satisfies $M\le e\le\log_3Q$; in particular, square-root completion sees none of the gap at any $e\ge1$ (§2).
3. **A strengthening of GF-418 (Paper proof, External input).** For each $\eta>0$ and all large $k$, no digit factor of the gap with period $d$ and length $L\ge2d+\eta q$ exists. Bounded periods become macroscopic periods, and constant runs are shorter than $\eta q+2$. It uses only the two-dimensional (Ridout–Schlickewei) case of the Subspace Theorem. It carries no frequency information (§3).
4. **A matched obstruction (Paper proof, Barrier).** All level-$k$ models $A'_z=A_k+5^k3^{r_0}z$ share the cleared orbit, the numerator residue mod $5^k3^{r_0}$, the last $r_0$ gap digits, the 2-adic parity law, and the digit-mass identity. Their gap digits are $d_j=p_j+2c_j$ with the parity $p_j$ forced and the *skeleton* $c_j\in\{0,1,2\}$ completely free. Arbitrary models in this family can have macroscopic constant runs (e.g. choosing $\xi'=\xi\bmod(2^g3^{r_0})$ gives $\ge g\log_6 3-o(q)$ leading zeros when $r_0=o(q)$), while the designated Thue–Morse models $B_{01},B_{12},B_{02}$ additionally satisfy the repetition bound of §3 on their free regions (and across the whole gap whenever $r_0=o(q)$) while omitting digits $\{4,5\}$, $\{0,1\}$, or $\{2,3\}$ (§4). A square-root completion bound $3^{r/2}\lesssim M$ can use the residue mod $3^r$ only up to depth $r_\ast=2\log_3 g+O(\log\log q)=O(k)$, whereas $g\approx0.387\cdot5^k$.
5. **Open.** The gap test itself (§6). One sufficient analytic route is a *joint* equidistribution law for the 5-adic grid and the digit string of $\lfloor2^q/q\rfloor$, tied to the base-6 digit law of $2^{5^k}/5^k$, a relative of Erdős's question on ternary digits of $2^n$.

## 1. Exact baseline

**Lemma 1.1 (Paper proof).** (a) $v_5(3^{4\cdot5^j}-1)=j+1$ for all $j\ge0$. (b) $A_k\equiv(5^k-1)/4\equiv-1/4\pmod{5^k}$ for all $k\ge1$. (c) $A_1=1$, and for all $k\ge2$, $A_k\equiv1\pmod{3^{4q/5}}$, hence modulo $3^g$.

*Proof.* (a) is lifting the exponent at 5 from $81-1=5\cdot16$. For (b), $A_{k+1}=1+5\cdot3^{4\cdot5^k}A_k$ and $3^{4\cdot5^k}\equiv1\pmod{5^{k+1}}$ by (a), so $A_{k+1}\equiv1+5A_k\pmod{5^{k+2}}$ whenever $A_k$ is known mod $5^{k+1}$. Hence $A_{k+1}\bmod5^{k+1}=1+5(A_k\bmod5^k)$, and induction from $A_1=1$ gives $1+5+\dots+5^{k-1}$. (c) is $A_1=1$, and for $k\ge2$, $A_k-1=5\cdot3^{4q/5}A_{k-1}$ with $g<4q/5$. ∎

**Proposition 1.2 (new layer; Paper proof).** Fix $k\ge2$. Let $W=\lfloor2^q/q\rfloor$, $r=2^q-qW$, and for $n\ge q/5$ let $R_n\equiv A_{k-1}6^n(3^{q/5})^{-1}\equiv-6^n(4\cdot3^{q/5})^{-1}\pmod{5^{k-1}}$. Then for $s_k\le n<q$
$$
y_n=\Big\{\frac{R_n}{5^{k-1}}+\nu_n\Big\},\qquad
\nu_n=\frac{6^n}{D}=\frac{2^q/q}{6^e},\qquad
\{\nu_n\}=\frac{W\bmod6^e}{6^e}+\frac{r}{q\,6^e}\ (<1,\ \text{no wrap}).
$$
Moreover:
- $\nu_{s_k}=6^{s_k}/D\in[1,6)$ and $\nu_{n+1}=6\nu_n$. The new layer is **not small** anywhere in the gap; its integer part is irrelevant and its fractional part is the top-down digit reading of $W$.
- The periodic term $R_n/5^{k-1}$ has period $5^{k-2}=q/25$ and runs over a complete grid of mesh $25/q$ (it is a coset of $(1/5^{k-2})\mathbb Z$), since $\langle6\rangle=\{u\equiv1\bmod5\}$ mod $5^{k-1}$ by $v_5(6^t-1)=1+v_5(t)$. It is also not small.

*Proof.* $P_k=P_{k-1}+1/D$. For $n\ge q/5$, $6^nP_{k-1}=2^n3^{n-q/5}A_{k-1}/5^{k-1}$ has fractional part $R_n/5^{k-1}$. Also $6^n/D=2^n/(q3^e)=2^q/(q6^e)=(W+r/q)/6^e$, and $0\le W\bmod 6^e\le6^e-1$, $r/q<1$ rule out a carry. ∎

**Theorem 1.3 (dictionary; Paper proof).** Put $N_k=\lfloor2^qA_k/q\rfloor$ and $\xi_k=N_k\bmod6^g$. For every $k\ge2$ and $s_k\le n<q$, the digit of $x$ at position $n+1$ (the digit of the model $\lfloor6y_n\rfloor$) is the $e$-th digit of $\xi_k$ counted from the least significant one ($e=q-n$, so the right end of the gap is the least significant end). Furthermore, with $\rho_k=2^qA_k\bmod q\equiv-2^{q-2}\pmod q$,
$$
\xi_k\equiv(2^q-\rho_k)\,q^{-1}\pmod{6^g}\ \ \text{and}\ \ \xi_k\equiv2^{q-2}v_k-t_k\pmod{6^g},
$$
with $v_k=(4A_k+1)/q\in\mathbb Z$, $v_k\equiv5^{1-k}\pmod{3^g}$ and $t_k=\lceil2^{q-2}/q\rceil$. Thus $\xi_k\equiv-t_k\pmod{2^g}$ and $\xi_k\equiv2^{q-2}5^{1-k}-t_k\pmod{3^g}$.

*Proof.* $6^qP_k=2^qA_k/q$, so $\lfloor6^qP_k\rfloor=N_k$ and $y_n=\{6^{n-q}6^qP_k\}$ has first digit the digit of $N_k$ at place $6^{q-n-1}=6^{e-1}$. Reading is exact for the true number: the tail $x-P_k<2/d_{k+1}$ with $d_{k+1}=5q3^{5q}$, while $6y_n$ has reduced denominator $q3^{e-1}$ ($e\ge1$), hence lies at distance $\ge1/(q3^{g})$ from an integer, and $12\cdot6^q/(5q3^{5q})\ll1/(q3^g)$. Modulo $2^g$: $2^qA_k\equiv0$, so $N_k\equiv-\rho_kq^{-1}$. Modulo $3^g$: $A_k\equiv1$ (Lemma 1.1c), so $N_k\equiv(2^q-\rho_k)q^{-1}$. These combine to the first display by CRT because $2^q\equiv0\pmod{2^g}$. For the second form, $A_k=(q-1)/4+qu_k$ gives $4A_k+1=qv_k$ and $N_k=2^{q-2}v_k-\lceil2^{q-2}/q\rceil$. ∎

**Lemma 1.4 (parity law and skeleton; Paper proof).** Let $\xi'\in[0,6^g)$ and write $\xi'=\sum_{j=1}^gd_j6^{j-1}$. Then $\xi'\equiv\xi\pmod{2^g}$ if and only if, for every $j$,
$$
d_j\equiv X_j\pmod2,\qquad X_j=\frac{\xi-\sum_{i<j}d_i6^{i-1}}{2^{j-1}}\in\mathbb Z .
$$
So given $\xi$ and the earlier digits, the parity $p_j$ of $d_j$ is forced, and $d_j=p_j+2c_j$ with $c_j=\lfloor d_j/2\rfloor\in\{0,1,2\}$ otherwise free. Also $c_j\equiv p_j-\tau_j\pmod3$ with $\tau_j=d_j\bmod3$.

*Proof.* $\xi'_j:=\sum_{i\le j}d_i6^{i-1}$ satisfies $\xi'_j\equiv\xi'\pmod{2^j}$, and $\xi'_j\equiv\xi\pmod{2^j}$ iff $\xi'_{j-1}\equiv\xi\pmod{2^{j-1}}$ and $d_j3^{j-1}\equiv X_j\pmod2$. The relation $c\equiv p-\tau$ is checked on the six digits $0,\dots,5$. ∎

*Remark (what the dictionary says).* The digit at shift $n$ depends only on $\rho_k$ and on $A_k\bmod3^{q-n}$. For the actual numerator the 3-adic data are trivial ($A_k\equiv1$) to depth $0.8q$, so the whole gap is an explicit function of $(q,\rho_k)$. Normality of the gap is therefore a base-6 digit question about one explicit 6-adic integer $(2^q-\rho_k)/q$, the 2-adic half of which ($-\rho_k/q$, period $4q/5$ in base 2) is a rational of height $q$ and the 3-adic half of which carries the powers of 2. Up to the periodic layer, this is the digit string of $\lfloor2^{5^k}/5^k\rfloor$: a quotient-of-power-of-2 problem of Erdős type (Stewart gives a quantitative $\gg\log n/\log\log n$ lower bound on the number of nonzero ternary digits of $2^n$ as $n\to\infty$, distinct from Erdős's specified-digit omission conjecture, and equidistribution of the digits of $2^n$ is open).

## 2. Analytic mechanisms, one by one

**Proposition 2.1 (differencing preserves the 3-part; Paper proof).** For every positive integer shift $m>0$, $y_{n+m}=\{6^my_n\}$, so $e(hy_{n+m})\overline{e(hy_n)}=e(h(6^m-1)y_n)$. Writing the van der Corput inequality for $I=[u,v)$ and $1\le M\le|I|$ with the $m=0$ diagonal and positive lags $1\le m<M$ (on $I\cap(I-m)$),
$$
|S(h;I)|^2\le\frac{|I|+M}{M}\left(|I|+2\sum_{m=1}^{M-1}\Big(1-\frac{m}{M}\Big)\Big|\sum_{n\in I\cap(I-m)}e\big(h(6^m-1)y_n\big)\Big|\right),
$$
expresses the sum at frequency $h$ through the same exponential-orbit family at frequencies $h(6^m-1)$ on shorter ranges. While reducing modulo $Q=q3^e$ loses a factor of $5^{1+v_5(m)}$ in the 5-part, $6^m-1\equiv-1\pmod3$ is a 3-adic unit, so the $3^e$ modulus component is unchanged whenever $3\nmid h$ and no degree reduction occurs. ∎ (identity checked in the script for $m=1,2,5$)

**Proposition 2.2 (window length against modulus; Paper proof, Barrier).** For a window $I=[n_1,n_2)$ in the gap put $e_1=q-n_1$ and $Q=q3^{e_1}$. Every $y_n$, $n\in I$, lies in $(1/Q)\mathbb Z$ and $Qy_{n+1}\equiv6\,Qy_n\pmod Q$. The window length satisfies $M=|I|\le e_1\le\log_3Q$. Consequently:
- Any estimate with error term $\ge cQ^{\kappa}$ for a fixed $\kappa>0$ (Theorem 3 of the transfer note has $\kappa=1/2$ with polylog factors; Bourgain-type subgroup sums need orbit length $\ge Q^{\delta}$) is vacuous on every window of the gap with $e_1\ge C_\kappa$ (windows with $e_1<C_\kappa$ have length $<C_\kappa$ and are trivial), since $3^{\kappa e_1}q^{\kappa}>e_1\ge M$. For $\kappa=1/2$ the integer inequality $3^M>M^2$ holds for all $M\ge1$ (checked to 400).
- No bound giving uniform $o(M)$ cancellation over all frequency numerators can exist on the short range $M\le\log_6Q-3$: with numerator $1$, $|e(6^n/Q)-1|\le2\pi6^{M}/Q<1/2$, so $\mathrm{Re}\sum_{n<M}e(6^n/Q)\ge M/2$. Any saving on that range must use arithmetic of $A_k$.

The boundary is abrupt at $e=0$ ($n\ge q$): there the modulus is $5^k$, $\langle6\rangle$ is the full kernel of reduction mod 5, and Theorem 3 gives the cleared-window law. At $e=1$ the modulus is $3q$ and the window has length 1. A window straddling $q$ gains its length only from the cleared side. ∎

**Proposition 2.3 (the 5-adic layer average; Paper proof).** For fixed $n$ and fixed $\zeta\in\mathbb R$, as $\tau$ runs over $\mathbb Z/5^{k-2}$ the points $R_{n+\tau}/5^{k-1}+\zeta$ form a translate of $(1/5^{k-2})\mathbb Z$, so for any interval $J$ the count of $\tau$ with the point in $J$ mod 1 is $5^{k-2}|J|+\vartheta$, $|\vartheta|\le1$. Hence $\mathbb E_\tau H_{k,d}^{(\tau)}(j)=j/6+O(j\,25/q)$, where $H^{(\tau)}$ is the gap count with the periodic layer translated by $\tau$. (For the time marginal of $R_n/5^{k-1}$ on incomplete cycles along $n$, Phase 46 Theorem 3 at modulus $q/5$ supplies square-root polylogarithmic error $o(q)$.) ∎ The physical orbit is the single slice $\tau=0$ of this two-parameter family whose $\tau$-average is uniform; controlling the slice $\tau=0$ via a second moment would still require an extra bound singling out $\tau=0$.

**Regime map (Paper proof for the quantitative edges).**

| Region | Content | Saving available |
|---|---|---|
| $n\ge q$ | modulus $5^k$, window unlimited | complete or incomplete subgroup sums, error $K\sqrt q(1+\log q)^2S(q)$ |
| $e\ge1$, all gap | modulus $q3^e$, window $\le e$ | none from power-error $Q^\kappa$ bounds (Prop. 2.2) |
| last $r$ shifts, $r\le r_\ast=\lfloor 2\log_3g\rfloor+O(1)\approx 2.9k$ | digits fixed by $(\rho_k,A_k\bmod3^r)$ | exact formula (Thm 1.3), but only $O(k)$ digits per level |
| first $L$ shifts $s_k\le n<s_k+L$ | leading base-6 digits of $\nu_n$ (before adding $R_n/5^{k-1}$) | determined by $\{q\log_62-k\log_65\}$ to precision $6^{-L}$ |

The last row concerns $\nu_n$ before adding the periodic coordinate: resolving $\{5^k\log_62-k\log_65\}$ to precision $6^{-L}$ uses $\lceil L\log_5 6\rceil+O(1)$ base-5 places after shift $k$ (with a digit-cut guard), a cross-radix question that is itself open; it does not affect prefix frequencies because it involves $L=o(q)$ digits per level.

## 3. Pushing the Subspace route (c)

**Theorem 3.1 (macroscopic repetition exponent; Paper proof, External input: the two-dimensional Subspace Theorem of Ridout–Schlickewei).** For every $\eta>0$ there is $k_0(\eta)$ (ineffective) such that for $k\ge k_0$ there are no integers $n,L,d$ with
$$
s_k\le n,\quad n+L\le q,\quad 1\le d\le L/2,\quad L\ge2d+\eta q,
$$
for which the digits $a_{n+1},\dots,a_{n+L}$ of $x$ satisfy $a_i=a_{i+d}$ for $n<i\le n+L-d$.

*Proof.* Suppose such a factor exists and put $h=6^d-1$. Compare $\{6^nx\}$ with the real $z$ whose digits repeat the block $a_{n+1}\cdots a_{n+d}$ forever: $(6^d-1)z\in\mathbb Z$ and $|\{6^nx\}-z|<6^{-L}$, so $\|h6^nx\|\le h6^{-L}$ and $\|qh6^nx\|\le qh6^{-L}$. Now $q6^nP_k=2^nA_k/3^e\equiv S:=2^n/3^e\pmod1$ by Lemma 1.1(c) (valid for $e\le g$), and $\tau:=q6^n(x-P_k)<2q6^q/d_{k+1}\ll e^{-3q}$. Hence there is an integer $u$ with
$$
|u-hS|\le qh6^{-L}+h\tau .
$$
Since $n\ge s_k$ gives $S\ge6^{s_k}/3^q\ge q$ and the right side is below $1/2$, $u\ge1$. Put $\mathbf x=(3^eu,\ h2^n)\in\mathbb Z^2$ and $\Sigma=\{\infty,2,3\}$. Take at $\infty$ the forms $X-Y,\ Y$ and at $p=2,3$ the forms $X,\ Y$. Then
$$
\prod_{v\in\Sigma}\prod_i|L_{iv}(\mathbf x)|_v\ \le\ 3^e|u-hS|\cdot h2^n\cdot2^{-n}\cdot3^{-e}\ =\ h|u-hS|\ \le\ q6^{2d-L}+6^{2d}\tau\ \le\ q6^{-\eta q}+e^{-q}.
$$
(Here $|u|_p\le1$, $3\nmid h$ because $h\equiv-1\pmod3$, and $|h|_2=1$.) Also $H(\mathbf x)\le2\cdot6^d2^q\le e^{2q}$. To invoke the primitive-vector statement of the $p$-adic Subspace Theorem ([Evertse, Theorem 1.1](https://pub.math.leidenuniv.nl/~evertsejh/dio2011-padicsubspace.pdf)), divide $\mathbf x$ by $G=\gcd(3^eu,h2^n)\ge1$; the local product is divided by $(\prod_{v\in\Sigma}|G|_v)^2\ge1$ and the sup norm $H(\mathbf x)$ does not increase. With $\varepsilon=\min(\eta,1)/4$ the product is $<H(\mathbf x)^{-\varepsilon}$ for all large $q$. By the Subspace Theorem (dimension 2) such $\mathbf x$ lie on finitely many lines $aX=bY$. A line with $a3^eu=bh2^n$ forces $e\le v_3(b)$, because $3\nmid h2^n$; but $e=q-n\ge L\ge\eta q$ exceeds $\log_3|b|$ for large $k$. The lines $X=0$ and $Y=0$ are excluded by $u\ge1$ and $h2^n\ge1$, and $X=Y$ by the same valuation. Hence for $k$ large no such factor exists. ∎

*Consequences.* (i) The bounded-period statement of [GF-418](../../docs/registry/GF.toml) is the case $d\le d_0$. (ii) A constant run in the gap has length $<\eta q+2$ for $k\ge k_0(\eta)$, so a window of length $\delta q$ contains at least $\delta/\eta-O(1)$ digit changes. (iii) For any fixed $0<\eta<\delta$, every factor of length $L\ge\delta q$ has least period $d\ge(L-\eta q)/2$, i.e. repetition exponent at most $2/(1-\eta/\delta)$.

*What changed relative to GF-418.* The forms and places are fixed, so the finite union of exceptional lines does not depend on $h$; the factor $h$ enters only through the product $h|u-hS|$, which gives the threshold exponent 2.

**Open (Wave-2 candidate).** The threshold 2 is the 2-dimensional shadow of $h^2$ in the product. A three-term vector of Adamczewski–Bugeaud type (*recalled:* their prefix-repetition criterion needs exponent only $>1$ with $|U|/|V|$ bounded) may lower it to $1+\eta$ (see Wave 2 note [W2-A](w2-a-stoneham-escalation-opus.md), which carries this out).

**Barrier 3.2 (conclusion-level; Paper proof by §4).** Theorem 3.1 excludes only near-periodic (zero-entropy) macroscopic structure. The Thue–Morse matched models $B_{01},B_{12},B_{02}$ in §4 have digits in four-digit subalphabets and satisfy its conclusion on their free regions (and across the whole gap whenever $r_0=o(q)$). Therefore no level-wise deduction from Theorem 3.1 together with the inputs of Theorem 4.1(a) can give uniform gap frequencies or exclude a specified missing digit pair. The avoidance-graph criterion of GF-418 behaves the same way: a graph whose cyclic component is a complete digraph on a sub-alphabet (positive entropy) is never excluded.

## 4. Matched obstruction (d)

**Theorem 4.1 (free skeleton; Paper proof).** Fix $k\ge2$ and an integer $0\le r_0\le g$. For each integer $0\le z<3^{g-r_0}$ put
$$
A'_z=A_k+5^k3^{r_0}z,\qquad P'_z=\frac{A'_z}{D}=P_k+\frac{z}{3^{q-r_0}},\qquad x'_z=x+\frac{z}{3^{q-r_0}},\qquad y'_n=\{6^n P'_z\}.
$$
(a) **Matched inputs.** $A'_z\equiv A_k\pmod{5^k3^{r_0}}$; the new-layer numerator $1+5^k3^{r_0}z\equiv1\pmod{5^k3^{r_0}}$; the lower layers, hence $R_n$, are unchanged; and $\{6^nP'_z\}=\{6^nP_k\}$, $\{6^nx'_z\}=\{6^nx\}$ for every $n\ge q-r_0$. In particular the cleared orbit is identical and the last $r_0$ gap digits coincide. Since $A'_z$ remains a unit modulo $q$ and $x'_z-P'_z=x-P_k$, the exact digit guard transfers to $x'_z$. The 2-adic law $\xi'_z\equiv\xi_k\pmod{2^g}$ and the digit-mass identity $\sum_{n=u}^{v-1}\lfloor6y'_n\rfloor=5\sum_{n=u}^{v-1} y'_n+y'_u-y'_v$ hold for all $z$.

(b) **Dictionary.** $z\mapsto\xi'_z$ is a bijection from $[0,3^{g-r_0})$ onto $\{\xi'\in[0,6^g):\xi'\equiv\xi\ (\mathrm{mod}\ 2^g),\ \xi'\equiv\xi\ (\mathrm{mod}\ 3^{r_0})\}$. Equivalently the digit strings of the models are exactly the strings whose first $r_0$ digits from the right agree with $\xi$ and whose digit $d_j$, $j>r_0$, is $p_j+2c_j$ with parity $p_j$ forced by Lemma 1.4 and **every** skeleton $(c_j)_{j>r_0}\in\{0,1,2\}^{g-r_0}$ realized by exactly one $z$.

(c) **Sharpness.** For $r_0=g$ the family is $\{x\}$ (and the inverse congruence in the proof is vacuous). For $r_0<g$ it has $3^{g-r_0}$ members.

*Proof.* (a) is $6^nz/3^{q-r_0}=2^n3^{n-q+r_0}z\in\mathbb Z$ for $n\ge q-r_0$. For (b), $N'_z=N_k+z2^q3^{r_0}$, so $\xi'_z\equiv\xi\pmod{2^g}$ (as $2^g\mid2^q$) and $\xi'_z\equiv\xi\pmod{3^{r_0}}$. Moreover $z\mapsto z2^q3^{r_0}\bmod3^g$ is injective on $\mathbb Z/3^{g-r_0}$, and the target class has $6^g/(2^g3^{r_0})=3^{g-r_0}$ elements. Conversely, given the digits $d_j=p_j+2c_j$ chosen successively (first $r_0$ from $\xi$, then parity from Lemma 1.4 and $c_j$ arbitrary) one obtains such a $\xi'$, and for $r_0<g$, $z\equiv((\xi'-\xi)/3^{r_0})\,2^{-q}\pmod{3^{g-r_0}}$. ∎

**Corollary 4.2 (matched pair with incompatible frequencies; Paper proof, Barrier; External input: Thue–Morse overlap-freeness).** Let $t(j)$ be the Thue–Morse bit of $j$ and take skeletons on $j>r_0$:
- $B_{01}$: $c_j=t(j)$, so digits lie in $\{0,1,2,3\}$ and **digits 4,5 never occur** on $s_k\le n<q-r_0$.
- $B_{12}$: $c_j=1+t(j)$, digits in $\{2,3,4,5\}$, digits 0,1 never occur.
- $B_{02}$: $c_j=2t(j)$, digits in $\{0,1,4,5\}$, digits 2,3 never occur.

Each model satisfies every input in Theorem 4.1(a). Using overlap-freeness of the Thue–Morse sequence (**External input**, e.g. Allouche–Shallit, Theorem 2.6), a $d$-periodic digit factor projects to a $d$-periodic skeleton factor $c_j=\lfloor d_j/2\rfloor$, so every periodic factor inside the free region $j>r_0$ satisfies $L\le 2d$, and every periodic factor across the whole gap satisfies $L\le 2d+r_0$ (hence the conclusion of Theorem 3.1 holds across the whole gap whenever $r_0=o(q)$). On a free region of length $M=g-r_0$, the pair-class frequencies $(f_{01},f_{23},f_{45})$ equal $(1/2,1/2,0)$, $(0,1/2,1/2)$, and $(1/2,0,1/2)$ up to $O(1/M)$ (since $t(2j)+t(2j+1)=1$ leaves at most two boundary bits). An equidistributed skeleton in $\{0,1,2\}$ (such as base-3 Champernowne) illustrates asymptotic pair-class frequencies $(1/3,1/3,1/3)$ on macroscopic free windows. So any level-wise argument for uniform gap frequencies $\max_j|H_{k,d}(j)-j/6|=o(q)$ or missing-digit-pair exclusion on $[s_k,q-r_0)$ that uses only the inputs of Theorem 4.1(a) and the repetition bound of Theorem 3.1 fails for at least two of $B_{01},B_{12},B_{02}$ whenever $r_0\le(1-\delta)g$ (with $r_0=o(q)$ for the whole-gap repetition bound).

**Corollary 4.3 (square-root completion depth barrier; Paper proof).** For any incomplete-sum bound carrying a square-root error $\gtrsim 3^{r/2}$ on a window of length $M$ (even with the generous budget $M\le g$; on a single gap window at depth $r$, one has $M\le r$ and the full modulus also includes $q$), nontriviality requires $3^{r/2}\lesssim g$, i.e. $r\le r_\ast=2\log_3g+O(\log\log q)=O(k)$. Taking $r_0=r_\ast$ in Theorem 4.1, the matched family has $3^{g-r_\ast}$ members and the free region is $1-O(k/5^k)$ of the gap.

**What Theorems 4.1–4.3 do not say.** They are a barrier for level-wise arguments whose arithmetic input is the stated residue data. They are **not** a counterexample to normality: the actual $A_k\equiv1\pmod{3^{0.8q}}$ pins $\xi_k$ completely (Theorem 1.3), and a single translate $x'_z$ differs from $x$ at finitely many shifts, so it has the same asymptotic frequencies as $x$. A translate with a modification at every level also perturbs earlier cleared windows (through $6^nz_{k+1}3^{r-q'}$ at shifts $n\gtrsim1.9q$), so no real-number statement is claimed. The general models lose the full-depth congruence $A'_z\equiv1\pmod{3^e}$ used in the Subspace proof; the designated Thue–Morse models match the *conclusions* of Theorem 3.1, not its arithmetic proof input. The earlier W3 alternative numerators ([§1.2](../phase46/w3-escalation-sol.md#12-recurrence-and-the-missing-estimate-in-the-gap)) matched the cleared orbit only at single shifts. Here the whole gap orbit is a consistent rational orbit with a fully parametrized digit set.

## 5. Priority context

Stoneham's theorem and Bailey–Crandall give $b$-normality of $\alpha_{b,c}$ for $c$ prime and $b$ a primitive root mod $c^2$; $3$ has order 20 mod 25, so $\alpha_{3,5}$ is 3-normal. Bailey–Borwein (2012, Ramanujan J. 29) treat nonnormality for radices sharing primes with $c$ and record 3-normality of $\alpha_{2,3}$ as unknown (per [`PRIORITY_AND_READINESS.md`](../../papers/candidate-n-cross-radix-stoneham-v1/PRIORITY_AND_READINESS.md), not re-read). Mira Cult's polynomial-normality claim concerns polynomials in Stoneham numbers in their own radix, and Captain Sude's results concern Lambert/Erdős–Borwein series; neither overlaps the base-6 gap of $\alpha_{3,5}$, so no priority conflict is expected but none is established. The closed forms of §1, Theorem 3.1 and Theorem 4.1 are new relative to the project sources consulted; **no MathSciNet/zbMATH or recent-literature search was made** (the human gate in the priority file stays open). Theorem 3.1 should be checked against the Adamczewski–Bugeaud and Bugeaud–Evertse literature on repetitions and distinct digits in expansions of algebraic numbers (*recalled, not checked*).

## 6. Conditional and Open

**Conditional 6.1 (sufficient joint-law reduction; Paper proof).** The gap word counts have the exact mean $j/6^L+o(q)$ on every gap subwindow of length $\ge\delta q$ if the pairs $(R_n/5^{k-1},\{\nu_n\})\in\mathbb T^2$ are uniformly distributed on boxes along the full gap $n\in[s_k,q)$ with error $o(q)$. Indeed, full-gap box uniformity gives full-gap uniformity of the circle sum $y_n=\{R_n/5^{k-1}+\{\nu_n\}\}$ because $\{\{a+b\}\in J\}$ is a Jordan region approximated by finite box unions. To pass from the full gap to every macroscopic subwindow of length $\ge\delta q$, note that both coordinates evolve by $T_6$ on $\mathbb T$, so any weak-* cluster $\nu$ along subwindows of length $\ge\delta q$ is $(T_6,T_6)$-invariant and satisfies $\nu\le(g_k/(\delta q))\lambda_{\mathbb T^2}\le\delta^{-1}\lambda_{\mathbb T^2}$, hence is absolutely continuous with respect to $\lambda_{\mathbb T^2}$; invariance and the Riemann–Lebesgue lemma give $\widehat\nu(m)=\widehat\nu(6^j m)\to0$ for every nonzero $m\in\mathbb Z^2$, forcing $\nu=\lambda_{\mathbb T^2}$ uniformly by subsequence contradiction. This joint law is a *sufficient* condition (uniformity of the sum alone does not force product uniformity).

**Open 6.2.** The one-digit gap test (Corollary 12), $D^->0$ for $x$ in base 6, and recurrence of a *specified* digit in the gap.

## 7. Finite certificate

[`scripts/phase47_a2_stoneham_analytic_sonnet.py`](../../scripts/phase47_a2_stoneham_analytic_sonnet.py) (integer and `Fraction` arithmetic only; 101 checks; identical output and exit status under `python` and `python -O`; about 10 s). It verifies: $A_k\equiv(5^k-1)/4\pmod{5^k}$ ($k\le7$) and the finite congruence $3^{4\cdot5^k}\equiv1\pmod{5^{k+1}}$ ($1\le k\le6$); $6^{s_k-1}<D\le6^{s_k}<6D$ and the gap $[1921,3125)$; for $k=2,\dots,6$ direct digit extraction equals the low $g$ digits of $\lfloor2^qA_k/q\rfloor$, equals $(2^q-\rho_k)q^{-1}\bmod6^g$ and equals $2^{q-2}v_k-t_k\bmod6^g$, with $v_k5^{k-1}\equiv1\pmod{3^g}$; the layer decomposition of Proposition 1.2 at every gap shift ($k=3,4$); the shift identity; single-digit equality of $P_k$ against $P_{k+1}$ across the gap ($k=3,4,5$); the matched models $B_{01},B_{12},B_{02}$ at $k=3,4,5$, $r_0=10$ (construction divisibility, digits equal those of $A'$, $A'\equiv A_k$ mod $5^k$ and $3^{r_0}$, rational-model orbit equality on $q-r_0\le n<q+40$, last $r_0$ digits equal, omitted digits absent and pair-count conservation, longest periodic factor minus $2d$ at most 1 to 3); and three negative controls (altering $A$ modulo $5^k$ changes the cleared orbit; $r_0=g$ forces $A'=A_k$; a wrong parity digit breaks $\xi'\equiv\xi\pmod{2^g}$).

**Finite measurements of the actual gap (finite scope only, not evidence of normality).**

| $k$ | gap length | digit counts 0..5 | $\max_d(\text{longest period-}d\text{ factor}-2d)$ |
|---|---|---|---|
| 3 | 45 | 10, 6, 3, 6, 13, 7 | 1 |
| 4 | 238 | 35, 39, 44, 43, 37, 40 | 2 |
| 5 | 1204 | 200, 185, 224, 184, 196, 215 | 2 |
| 6 | 6039 | 1050, 1025, 987, 1000, 992, 985 | 3 |

## 8. Milestone Checkpoint Card (for Wave 2)

| Item | Label | Evidence | Registry suggestion (not edited) |
|---|---|---|---|
| $A_k\equiv(5^k-1)/4\pmod{5^k}$; $v_k,t_k,\rho_k$ closed forms | Paper proof | Lemma 1.1, script checks 1, 3 | fold into a GF entry |
| Gap digits = low $g$ digits of $\lfloor2^qA_k/q\rfloor$; layer decomposition; new layer ≥ 1 | Paper proof + Finite certificate | Prop 1.2, Thm 1.3 | new GF: "gap dictionary for α₃,₅ in base 6" |
| Parity/skeleton law $d_j=p_j+2c_j$ | Paper proof | Lemma 1.4 | same entry |
| Power-error incomplete-sum / differencing barrier; completion depth $r_\ast=O(k)$ | Paper proof (Barrier) | Prop 2.1–2.3, Cor 4.3 | new BA: "power-error analytic tools vs the pre-clearing gap" |
| Macroscopic repetition bound $L<2d+\eta q$ eventually for each $\eta>0$ | Paper proof, External input (2-dim Subspace) | Thm 3.1; finite measurement $L-2d\le3$ | extend GF-418; inputs list: Ridout–Schlickewei |
| Free-skeleton matched obstruction | Paper proof (Barrier) | Thm 4.1, Cor 4.2, script checks 7–8 | new BA: "matched residue obstruction for α₃,₅" |
| Gap test, $D^->0$, specified-digit recurrence | Open | §6 | none; no benchmark status change |

**Hand-off to Lane A1.** The numerator recurrence should reproduce $A_k\bmod5^k=(5^k-1)/4$ and $\rho_k\equiv-2^{q-2}\pmod q$ (so $t_k$ is the integer with $q\,t_k=2^{q-2}+\rho_k$). The A1 residue/orbit data fix only the parity half of the dictionary; the 3-adic half is $\xi_k\bmod3^g=2^{q-2}5^{1-k}-t_k$.

**Wave 2 options (ranked by expected value).**
1. *Lean formalization of the elementary core:* lifting-the-exponent identity, $A_k\bmod5^k$, closed form of $N_k$ and $\xi_k$, parity law, and Theorem 4.1(b) as a bijection between $z$ and skeletons (all finite integer arithmetic, no external theorem).
2. *Three-term Subspace upgrade* of Theorem 3.1 (threshold $2\to1+\eta$) with a literature check against Adamczewski–Bugeaud and Bugeaud–Evertse; the target conclusion would be a stronger macroscopic non-repetitiveness, still not a frequency law.
3. *Missing-digit exclusion on macroscopic windows:* only plausible via a Bugeaud–Evertse-type argument ("at least three distinct digits recur") adapted to the S-unit structure $2^n/3^e$; Theorem 4.1 shows that Theorem 3.1 alone cannot do it.
4. *Joint-law attack:* attempt the diagonal estimate of Conditional 6.1 for the pair $(R_n,\{\nu_n\})$ via the relation $R_n\equiv-6^n(4\cdot3^{q/5})^{-1}$ and the digit string of $\lfloor 2^q/q\rfloor$; the first new estimate lies here and is a base-6 digit law for $2^{5^k}/5^k$.
5. *Cross-level self-similarity:* seek a recursion linking $\xi_{k+1}$ to $\xi_k$ through $2^{5q}=(2^q)^5$; no result yet.
6. *Priority gate:* human MathSciNet/zbMATH search for Theorem 3.1, Theorem 4.1 and the dictionary.
