# Phase 85 E · A computable field of normal numbers and the decision problem

*Package E, built at base `53326d58` (A draft at `88ea2dba`). Written with AI assistance (Anthropic Sonnet 5.5). Every Phase 85 claim is Open until its independent review is integrated. Cross-model review is not independent human peer review. Finite computations establish only the finite facts they print. Nothing here bears on the normality of ln 2, or of any other fixed classical constant, and no benchmark status changes.*

[Dispatch](../../../docs/phase85-dispatch.md#e--computable-fields-and-the-decision-problem) · [E packet](../../../docs/phase85-potentials.md#e-symbolic-field-and-effective-access) · [LS-39](../../phase84/Computable/README.md) · [Phase 83 fields](../../phase83/Fields/README.md) · [A draft](../Efficient/README.md) · [Lean field reduction](../../../NormalityChecker/Phase83FieldReduction.lean) · [Checker](checker.py) · [inputs](inputs.json) · [expected output](expected_output.txt)

## 0. Statements

Fix the LS-39 algorithm λ first. Write

$$
a_m=\frac{2}{m3^m},\qquad W_i=\sum_{\lambda(m)=i}a_m,\qquad \ell=\sum_iW_i=\ln 2,\qquad F=\mathbb Q(\ell).
$$

Let $E=\mathbb Q(W_0,W_1,\dots)\subset\mathbb R$ and $E_F=F(W_0,W_1,\dots)=\mathbb Q(\ell,W_0,W_1,\dots)$. An **expression** is a finite tree over rational constants, the symbols $w_i$ (standing for $W_i$) and optionally $L$ (standing for ℓ), with $+,-,\times,\div$ and natural powers. Its **formal value** is evaluated in the rational function field $\mathbb Q(L,w_0,w_1,\dots)$, and every division is checked, innermost first, before any cancellation.

| # | Claim | Evidence | § |
|---|---|---|---|
| E1 | For every finite set of labels the $W_i$ are algebraically independent over $F$. $E$ is a countable field of transcendence degree $\aleph_0$ over $\mathbb Q$ with $E\cap F=\mathbb Q$ and $\ell\notin E$. Every element of $E$ is rational or absolutely normal, and every element of $E_F\setminus F$ is absolutely normal and transcendental over $F$. | Lean-supported paper proof from LS-39 §6 | [§2](#2-independence-the-field-and-the-dichotomy) |
| E2 | **Decision.** Given an expression, one algorithm outputs `UNDEFINED`, `RATIONAL c`, `ABSOLUTELY_NORMAL` or `OPEN_F`. The last case is a value in $F\setminus\mathbb Q$ (it contains ℓ itself). Without $L$ the problem is decided completely. | Paper proof, Finite certificate | [§3](#3-the-decision-procedure) |
| E3 | **Finite tuples.** $x_1,\dots,x_n\in E$ are jointly normal in one integer base iff in every base iff $1,x_1,\dots,x_n$ are $\mathbb Q$-linearly independent. This is a rank computation. | Lean-supported paper proof, External input (Weyl) | [§4](#4-finite-tuples) |
| E4 | Each element of $E$ is a computable real, uniformly in the expression. Cost under LS-39 is $\exp(\Theta(m\log\log m))$ at slot $m$. | Paper proof | [§5](#5-computability-and-scale) |
| E5 | Presentation matters. Decidable: expressions in the $w_i$ and ultimately periodic path symbols. Undecidable: programs for bounded patterns $\sum c_iW_i$, programs for paths, programs for arbitrary computable reals. No field containing all computable reals can have every irrational element normal. | Paper proof, External input (Champernowne) | [§6](#6-presentations-and-obstructions) |
| E6 | **Fixed expressions.** One interval algorithm evaluates a fixed expression to $2^{-n}$ in $|e|\cdot T_{\rm leaf}(n+O_e(1))+\mathrm{poly}(n)$. The constant $O_e(1)$ is not bounded in terms of $|e|$, and no algorithm is polynomial in $|e|$. | Paper proof, Finite certificate | [§7](#7-fixed-expressions-and-the-conditional-corollary-for-a) |
| E7 | **Conditional on A at `88ea2dba`.** The same field presentation exists for A's partition, a fixed expression is evaluated in time $n^{7+o(1)}$, and for fixed base its first $n$ digits cost the same at precision $2n\log_2 b+O(1)$ for $n\ge n_0(e,b)$. | Conditional | [§7.4–7.5](#74-the-conditional-corollary-for-a) |
| E8 | Scale. For LS-39 every $W_i$ with $i\ge1$ is below $2^{-3\cdot3^{24}/2}$ and $\lambda(m)=0$ for all odd $m<3^{24}$. For A the threshold is $3^{216}$. Below it $W_0=\ln2$ and every other $W_i=0$ to the requested precision. | Paper proof, Finite certificate | [§5](#5-computability-and-scale), [§7.5](#75-scale) |

**What is not claimed.** No statement about ℓ, the rows returning to $F\setminus\mathbb Q$, or the digits of any unchanged classical constant. No practical evaluator. No polynomial bound in the size of the expression. No claim that A's cost bound holds.

## 1. Inputs and quantifier order

LS-39 fixes the algorithm and **then** allows arbitrary bounded integer columns $v_i\in[-H,H]^d$, including noncomputable choices depending on the whole partition. Put $X=\sum_iv_iW_i$, $p=\ell v_0$, $V=\mathrm{span}_{\mathbb R}\{v_i-v_0\}$, $A=p+V$. This note uses only the following parts of [LS-39](../../phase84/Computable/README.md) (Paper proof, registry [LS-39](../../../docs/registry/LS.toml), independent audit [reviews/phase84/A-review.md](../../../reviews/phase84/A-review.md)).

* **(T1) Descent and independence** ([§6](../../phase84/Computable/README.md#6-deterministic-descent-and-paths)). If $V\ne0$ and $U$ is a matrix of independent differences $v_{j_s}-v_0$ spanning $V$, the coordinates of $t=U^{+}(X-p)$ are algebraically independent over $F$ for a rational left inverse $U^{+}$.
* **(T2) Rational images** (theorem statement, [§§4–5](../../phase84/Computable/README.md#4-restoring-the-means-with-explicit-constants), [§6](../../phase84/Computable/README.md#6-deterministic-descent-and-paths)). For $P,Q$ polynomials over $F$ with $Q|_A\not\equiv0$ and $(P/Q)|_A$ nonconstant, $Q(X)\ne0$ and $P(X)/Q(X)$ is absolutely normal.
* **(T3) Digit frequencies** ([§5](../../phase84/Computable/README.md#5-full-prefixes-moduli-and-words)). For fixed stratum data (template, $d$, $H$, labels $u,v$, separation $\eta$) every integer base and every $\epsilon>0$ have a cutoff after which every digit frequency is within $\epsilon$.
* **(T4) Computability and births.** λ is a total algorithm, all classes are infinite, the tail of $\sum a_m$ after slot $t$ is at most $3^{-t}/(t+1)$, and label $i\ge1$ cannot occur before stage $12(i+1)$ ($w_r=1$ below stage 24, so $\lambda(m)=0$ for all odd $m<3^{24}$). Cost per slot $m$ is $\exp(\Theta(m\log\log m))$.

LS-39 has no Lean proof. The **algebraic** deductions of §2 and §4 are kernel-verified once (T1) and (T2) are given as hypotheses, in [`NormalityChecker.Phase83FieldReduction`](../../../NormalityChecker/Phase83FieldReduction.lean). For its two hypotheses `AlgebraicIndependent F P` and `RationalImages F P N` take $P=\{W_i\}$ and $N$ absolute normality. The relevant declarations are [`finite_fraction`](../../../NormalityChecker/Phase83FieldReduction.lean#L45), [`denominator_ne_zero`](../../../NormalityChecker/Phase83FieldReduction.lean#L71), [`transcendental_iff_outside`](../../../NormalityChecker/Phase83FieldReduction.lean#L103), [`outside_iff_nonconstant`](../../../NormalityChecker/Phase83FieldReduction.lean#L114), [`image_of_outside`](../../../NormalityChecker/Phase83FieldReduction.lean#L141), [`scalar_equivalences`](../../../NormalityChecker/Phase83FieldReduction.lean#L156), [`irrational_not_mem`](../../../NormalityChecker/Phase83FieldReduction.lean#L169), [`log_two_irrational`](../../../NormalityChecker/Phase83FieldReduction.lean#L245), [`log_two_not_mem`](../../../NormalityChecker/Phase83FieldReduction.lean#L309) and [`independent_iff_normal_rows`](../../../NormalityChecker/Phase83FieldReduction.lean#L362). I have not rebuilt them in this run.

**Order.** First λ. Then labels, expressions, tuples and bases. Nothing below is conditioned on a probability event, and no later choice feeds back into λ. The theorem for the partition of Package A replaces (T1)–(T4) by A's versions ([§7.4](#74-the-conditional-corollary-for-a)).

## 2. Independence, the field and the dichotomy

**Lemma 2.1 (unit columns).** For every finite set $S=\{i_1<\dots<i_k\}$ of labels, $(W_i)_{i\in S}$ is algebraically independent over $F$.

*Proof.* Take $d=k$, $H=1$ and the columns $v_{i_s}=e_s$, $v_i=0$ for $i\notin S$. The sequence is bounded and is chosen **after** λ, as (T1) allows. Then $X=(W_{i_1},\dots,W_{i_k})$ because coordinate $s$ of $X$ is $\sum_i(v_i)_sW_i=W_{i_s}$. All classes are infinite, so some label $j\notin S$ exists and has $v_j=0$.

If $0\notin S$ then $v_0=0$ and $V\ni v_{i_s}-v_0=e_s$ for every $s$, so $V=\mathbb R^k$. If $0=i_{s_0}\in S$ then $v_0=e_{s_0}$, and $V$ contains $v_j-v_0=-e_{s_0}$ and then $v_{i_s}-v_0+e_{s_0}=e_s$, so again $V=\mathbb R^k$. Hence $A=\mathbb R^k$. Choose the basis of column differences $U$ as follows. If $0\notin S$ it is $(e_1,\dots,e_k)$ and $p=\ell v_0=0$. If $0=i_{s_0}$ it is $\{e_s-e_{s_0}\}_{s\ne s_0}\cup\{-e_{s_0}\}$ and $p=\ell e_{s_0}$. Both are unimodular integer matrices (determinant $\pm1$, checker §6 for $k\le8$ and for eight label sets with and without label 0), so $U^{+}=U^{-1}$ is an integer matrix. Then $t=U^{-1}(X-p)$ has coordinates that are integer combinations of $W_{i_1},\dots,W_{i_k}$ and (when $0\in S$) the element $\ell\in F$, and conversely $W=p+Ut$. Hence $F[t]=F[W_{i_1},\dots,W_{i_k}]$ and (T1) gives independence. $\square$

**Lemma 2.2 (formal evaluation).** Let $\mathcal F=\mathbb Q(L,w_0,w_1,\dots)$ be the formal rational function field. The evaluation $L\mapsto\ell$, $w_i\mapsto W_i$ is defined on $\mathbb Q[L,w_0,\dots]$ and is **injective** there. Hence it extends to a field isomorphism of $\mathcal F$ onto $E_F$, and restricts to $\mathbb Q(w_0,\dots)\cong E$.

*Proof.* Lemma 2.1 gives injectivity on $F[w_S]$. The map $\mathbb Q[L]\to\mathbb R$ is injective because ℓ is transcendental, by Hermite–Lindemann (**External input**: if $\ln2$ were algebraic, $2=e^{\ln 2}$ would be transcendental). A nonzero polynomial in $L,w_S$ is a nonzero polynomial in $w_S$ over $F\cong\mathbb Q(L)$, so its value is nonzero. For $E$ alone only Lemma 2.1 over $\mathbb Q\subset F$ is needed. $\square$

**Theorem 2.3 (Lean-supported paper proof).**

1. *Constants.* Let $f\in\mathbb Q(L,w)$ have a defined value $f(\ell,W)$. Then $f(\ell,W)\in F$ iff $f\in\mathbb Q(L)$ (it does not depend on any $w_i$), and $f(\ell,W)\in\mathbb Q$ iff $f\in\mathbb Q$.
2. *Dichotomy.* If $f\notin\mathbb Q(L)$ (it genuinely depends on some $w_i$), then $f(\ell,W)$ is transcendental over $F$ and absolutely normal. For $f\in\mathbb Q(w)$ nonconstant this gives every element of $E\setminus\mathbb Q$.
3. *Structure.* $E$ is countable, $\operatorname{trdeg}_{\mathbb Q}E=\aleph_0$, $E\cap F=\mathbb Q$ and $\ell\notin E$. Every irrational element of $E$ is transcendental over $F$, hence over $\mathbb Q$.

*Proof.* (1) By Lemma 2.2, $f=P/Q$ with $P,Q\in\mathbb Q[L,w]$ and $Q\ne0$ evaluates with $Q(\ell,W)\ne0$. If $f(\ell,W)=c\in F$, view $P,Q$ as polynomials in the $w_i$ over $F$. Then $P-cQ$ is such a polynomial that vanishes at $W$, so by Lemma 2.1 it is the zero polynomial, $P=cQ$ over $F$ and $f=c\in F$. The converse is clear, and rational $c$ is the same argument over $\mathbb Q$.

(2) Write $f=P/Q$ with $P,Q\in F[w_S]$, $S$ the labels involved. Take the columns of Lemma 2.1, so $A=\mathbb R^S$. As $Q\ne0$ over the infinite field $\mathbb R$, $Q|_A\not\equiv0$. If $(P/Q)|_A$ were constant $c'$ on the dense set $\{Q\ne0\}$, then $P=c'Q$ over $\mathbb R$. Comparing a nonzero coefficient of $Q$ gives $c'\in F$, so $f=c'\in F$, a contradiction. By (T2), $Q(W)\ne0$ and $f(W)$ is absolutely normal. Transcendence over $F$ is Lean `transcendental_iff_outside` and `outside_iff_nonconstant`: a field is algebraically closed in a purely transcendental extension, and $F(W_S)\cong F(w_S)$.

(3) Countability: finitely many symbols and rational data per element. $E=\bigcup_k\mathbb Q(W_0,\dots,W_{k-1})$, and each $W_i$ is independent over $F$, so $\operatorname{trdeg}\ge k$ for every $k$. $E\cap F=\mathbb Q$ by (1). The number ℓ is irrational (Lean `log_two_irrational`), lies in $F$, so $\ell\notin E$ (`irrational_not_mem`, `log_two_not_mem`). $\square$

**Remarks.**

* *Rational values are exactly the formal constants.* A rational number has a finite orbit under $x\mapsto bx\bmod1$, so it is normal in no base. Therefore on $E$ "normal in one base", "absolutely normal", "irrational" and "transcendental over $\mathbb Q$" coincide, while **simple** normality in one base does not (for example $1/3$ is simply normal in base 2).
* *ℓ is outside by necessity.* The class `OPEN_F` of §3 is nonempty: for every nonconstant $g\in\mathbb Q(L)$ the value $g(\ell)$ is irrational (ℓ is transcendental) and its normality is open (BC-09). Inside $E_F$ the tail sum $\ell-\sum_{i<k}W_i$ is the pattern sum with $c=\mathbf 1_{i\ge k}$, a nonconstant bounded pattern, so it is absolutely normal by LS-39(1), in agreement with Theorem 2.3(2) since it depends on $w_0,\dots,w_{k-1}$ (checker F16). It lies in $E_F\setminus E$.
* *Why not all labels.* The infinite sum $\sum_iW_i=\ell$ is not in $E$. A field containing a complementary pair contains ℓ, as in [LS-33 A1(e)](../../phase83/Fields/README.md#25-step-5-exclusion-of-ln-2-and-computability). In $E$ every expression involves finitely many symbols, so a spare label always exists.

## 3. The decision procedure

```text
decide(e):                                   # e an expression over Q, w_i, L
    for each subexpression, innermost first:
        compute its formal value as a pair (num, den) of sparse rational polynomials
        at a division a / b: if num(b) is the zero polynomial return UNDEFINED
    f = formal value of e
    if some generator w_i has  d num/dw_i * den - num * d den/dw_i  != 0:
        return ABSOLUTELY_NORMAL              # value in E_F outside F
    if  the same quantity for L is nonzero:
        return OPEN_F                         # value in Q(ln 2) minus Q
    return RATIONAL c  where num = c * den    # all partial derivatives vanish, so c is in Q
```

**Theorem 3.1 (Paper proof).** The procedure terminates, and:

* `UNDEFINED` iff the real evaluation of $e$ (with $w_i:=W_i$, $L:=\ell$) divides by exactly 0 at the innermost bad division;
* otherwise every intermediate divisor of the real evaluation is a nonzero real, the real value is $f(\ell,W)$ for the returned formal value $f$, and the output is correct by Theorem 2.3: `RATIONAL c` means value $c$, normal in no base; `ABSOLUTELY_NORMAL` means absolutely normal and transcendental over $F$; `OPEN_F` means a value in $F\setminus\mathbb Q$ with unknown normality.

*Proof.* Evaluation is a field homomorphism on its domain (Lemma 2.2). Induct on the tree. A first bad division has a formally zero divisor whose own subtree is defined, so the real divisor is the image of the zero polynomial, namely 0. If all divisors are formally nonzero, injectivity makes their real values nonzero, so the real evaluation is defined and equals the image of the formal value. The three tests are Theorem 2.3(1)–(2). A rational function over ℚ with all partial derivatives zero is a constant of ℚ, since its coefficients are rational, and the quotient of any monomial coefficient of num and den gives $c$. $\square$

**Domain.** Equality in $E_F$ is decidable ($P\,Q'=P'Q$). Normality, absolute normality, simple normality in a given base, and rationality are decidable on all expressions without $L$; with $L$ the single undecided class is $F\setminus\mathbb Q$. Simple normality of a rational output $c$ in base $b$ is decided by the periodic digit block of $c$.

**Cost.** The checker expands to sparse polynomials. That costs time polynomial in the number of monomials produced, which can be exponential in the tree size (nine nested squares have size 37 and degree 512; $(w_0+\dots+w_3)^8$ has 165 monomials, checker §8). A randomized test that evaluates the pair (num, den) at random points modulo a large prime runs in time polynomial in $|e|$ with a one-sided Schwartz–Zippel error (**External input**: DeMillo–Lipton, Schwartz, Zippel; Ibarra–Moran for rational functions; locators not reopened here). I claim no deterministic polynomial bound; that is the polynomial identity testing problem. Every intermediate division is tested on a **formal** value, so no pole is ever evaluated, and removable poles are harmless: $(w_0^2-w_1^2)/(w_0-w_1)=w_0+w_1$ is a defined, normal element (F01), although at the synthetic point $w_0=w_1=2$ the tree itself cannot be evaluated (checker §3). That is exactly the situation LS-39's regularization avoids.

**Exact fixtures** (checker §1; each also cross-checked at 6 points over ℚ and modulo $2^{61}-1$ by an independent tree evaluator):

| Fixture | Expression | Output |
|---|---|---|
| F02 constant disguised | $6w_0(w_1+w_2)/(2(w_1+w_2)w_0)$ | `RATIONAL 3` |
| F09 normal quotients, constant sum | $w_0/(w_0+w_1)+w_1/(w_0+w_1)$ | `RATIONAL 1` |
| F13 constant of $\mathbb Q(\ell)$ disguised | $(L+w_0)/(L+w_0)$ | `RATIONAL 1` |
| F03, F21 vanishing denominator | $w_0/(w_1-w_1)$, $1/(w_3-w_3)$ | `UNDEFINED` |
| F04 zero only after expansion | $w_0/((w_0+w_1)^2-(w_0^2+2w_0w_1+w_1^2))$ | `UNDEFINED` |
| F05, F17 bad division under a zero or $L$ factor | $0\cdot w_2/(w_3-w_3)$ | `UNDEFINED` |
| F01 removable pole | $(w_0^2-w_1^2)/(w_0-w_1)$ | `ABSOLUTELY_NORMAL`, value $w_0+w_1$ |
| F06, F07 repeated label | $w_0+w_0+w_0-3w_0$; $w_5(w_5+1)-w_5^2$ | `RATIONAL 0`; normal, value $w_5$ |
| F08 genuine nonconstant image | $w_0/(w_0+w_1)$ | `ABSOLUTELY_NORMAL` |
| F10, F15 | $L$, $L^2$ | `OPEN_F` |
| F11, F12, F16 | $w_0+L$; $(w_0+L)-L$; $L-w_0-w_1$ | normal, not in $E$; normal, in $E$ (value $w_0$); normal, not in $E$ |
| F20–F23 path symbols | $s_{0^\infty}+w_0$; $s_{0^\infty}-s_{(01)^\infty}$; $s_{0^\infty}-s_{0^\infty}$ | normal; normal; `RATIONAL 0` |

## 4. Finite tuples

**Theorem 4.1 (Lean-supported paper proof, External input).** For $x_1,\dots,x_n\in E$ and any integer base $b\ge2$ the following are equivalent: $(b^mx_1,\dots,b^mx_n)_{m\ge0}$ is uniformly distributed modulo one in $[0,1)^n$; the same for every base; $1,x_1,\dots,x_n$ are $\mathbb Q$-linearly independent; every nonzero integer row $h$ has $h\cdot x$ irrational; every such $h\cdot x$ is absolutely normal.

*Proof.* The last three equivalences are Lean `independent_iff_normal_rows` with Theorem 2.3. If a dependence exists, clear denominators to get $h\ne0$ with $h\cdot x=p\in\mathbb Z$, so $e(h\cdot b^mx)=1$ for all $m$ and the Weyl average is 1. If independent, every $h\cdot x$ is absolutely normal, so $\frac1M\sum_{m<M}e(b^m\,h\cdot x)\to0$ for all nonzero $h$, and the multidimensional Weyl criterion gives uniform distribution (**External input**: Kuipers–Niederreiter, *Uniform Distribution of Sequences*, Ch. 1 §6 Theorem 6.2, as recorded in [Phase 83 §2.3](../../phase83/Fields/README.md#23-step-3-joint-normality)). $\square$

**Decision.** Write $x_i=P_i/Q_i$, $D=\prod Q_i$ and $N_i=P_i\prod_{j\ne i}Q_j$. Then $c_0+\sum c_ix_i=0$ iff $c_0D+\sum c_iN_i=0$ as polynomials, so independence is the statement that the $n+1$ polynomials $D,N_1,\dots,N_n$ are $\mathbb Q$-linearly independent: a rank computation over ℚ on the coefficient matrix, polynomial in its size. A dependence yields a primitive integer row $h$ and the rational value $h\cdot x$ (checker §4):

| Tuple | Outcome |
|---|---|
| J01 $(w_0,w_1)$; J04 $(w_0,w_0^2)$; J06 $(w_0/w_1,w_1/w_0)$ | independent |
| J02 $(w_0,2w_0+1)$ | row $(2,-1)$, value $-1$ |
| J11 $(w_0,2w_0)$ | row $(2,-1)$, value 0 |
| J12 $(w_0,w_0)$ | row $(1,-1)$, value 0 |
| J03 $(w_0,w_1,w_0+w_1+3)$ | row $(1,1,-1)$, value $-3$ |
| J05 $(\frac{w_0}{w_0+w_1},\frac{w_1}{w_0+w_1})$ | row $(1,1)$, value 1: each is normal, the pair is not |
| J07 $(w_7-w_8,w_7,w_8)$ | row $(1,-1,1)$, value 0 |
| J08 $(w_0/w_0)$ | row $(1)$, value 1 |
| J09 three quotients over $w_0+w_2$ | independent (rank 4 of 4) |
| J10 same denominator, numerators $w_0+w_1,w_1+w_2,w_0-w_1$ | row $(0,1,1)$, value 1 |

J05 and J10 show that marginal normality of each coordinate does not give joint normality, even inside $E$.

**The depth-3 prefix-path family** (checker §5). Let $\operatorname{lab}(\sigma)=2^{|\sigma|}-1+\mathrm{int}_2(\sigma)$ be the breadth-first label of a binary string. The eight truncated path sums $y_\sigma=\sum_{j\le3}w_{\operatorname{lab}(\sigma|_j)}$, $\sigma\in\{0,1\}^3$, together with 1 have rank 9, so they are jointly normal, and all 28 differences are nonconstant. The labels of the 8191 nodes through depth 12 are exactly $0,\dots,8190$. The LS-39 explicit irrational $\sum_{\lambda(m)+1=2^j}a_m=s_{0^\infty}=W_0+W_1+W_3+W_7+\cdots$ is the limit of the truncations $W_0+W_1+W_3+W_7+W_{15}+\cdots$. It is not in $E$ (the labels $2^j-1$ are infinitely many) but belongs to the path field of §6.

**Rows returning to $F$.** For $x\in E_F^{\,n}$ the rows with $h\cdot x\in F$ form a lattice computable by linear algebra, and joint normality reduces to the returned constants in $F$ exactly as in [LS-33 A2(b)](../../phase83/Fields/README.md#32-joint-normality-in-k_1). Whenever the lattice contains a row returning a nonrational element of $F$, the answer includes the normality of that element and is Open.

## 5. Computability and scale

**Theorem 5.1 (Paper proof).** There is a total algorithm that, given an expression $e$ whose formal evaluation is defined and a natural $n$, outputs dyadic endpoints $lo\le hi$ with $hi-lo\le2^{-n}$ enclosing its value. In particular every element of $E_F$ is a computable real.

*Proof.* By (T4), $W_i$ to within $3^{-t}/(t+1)$ is the sum over odd slots $\le t$ with $\lambda=i$, so a computable enclosure of every leaf of width $2^{-p}$ is obtained for every $p$ (the sum through $t=p+2$ has tail $<2^{-p-1}$, checker §7, $n\le2000$). The value of ℓ is the standard series. Intervals add, subtract and multiply with exact endpoints. For a division, double the working precision until the divisor's enclosure excludes 0. This terminates because the divisor is a **nonzero** real, which is guaranteed by Theorem 3.1, and the formal check is complete. Once all divisors are separated the width is $O_e(1)\cdot2^{-p}$ (Lemma 7.1), so a finite further precision reaches $2^{-n}$. $\square$

**Cost under LS-39.** To bound the labels of slots up to $m$, (T4) costs $\exp(\Theta(m\log\log m))$, so an $n$-bit enclosure costs $\exp(O_e(n\log\log n))$ bit operations: computable and not practical.

**Scale (checker §7).** By (T4), $w_r=1$ below stage 24, so the unique permutation gives $\lambda(m)=0$ for every odd $m<3^{24}=282429536481$. Label $i\ge1$ first occurs at stage $12(i+1)$ with $N=3^{12(i+1)}$ and lies in the first block, slots $N,N+2,\dots,N+2(w-1)$. Hence

$$
a_{N+2(w-1)}\le W_i\le\tfrac98a_N,\qquad
\tfrac32N<-\log_2W_i<3(N+2w).
$$

The upper bound uses $a_{m+2}<a_m/9$ and $\tfrac98\cdot2/N<1$, then $3^N>2^{3N/2}$. The lower bound uses $m3^m<2^{3m+1}$, which holds for all $m\ge1$ since $(8/3)^m\ge1+5m/3>m/2$ (Bernoulli). Checker §7 also verifies both integer inequalities exactly for $m,j\le3000$. For $i=1$: $N=3^{24}$ and $\lfloor3N/2\rfloor=423\,644\,304\,721$. So at every precision $n\le4.2\cdot10^{11}$ bits, $W_0$ agrees with $\ln 2$ and every $W_i$, $i\ge1$, is below $2^{-n}$. The elements of $E$ are numerically trivial far beyond any computation. This is a property of the LS-39 construction, not of the theorem.

## 6. Presentations and obstructions

| Model | Equality of presented elements | Normality of the value | Evidence |
|---|---|---|---|
| M1 expressions in $w_i$ over ℚ | decidable | decidable | §3 |
| M2 expressions in $w_i$ and $L$ | decidable | decidable except class $F\setminus\mathbb Q$ | §3 |
| M3 symbols $s_\pi$ for ultimately periodic paths | decidable | decidable | below |
| M4 symbols $s_\pi$ for computable paths given by programs | not decidable | **undecidable** | below |
| M5 sums $\sum c_iW_i$, $c$ a computable bounded sequence given by a program | not decidable | **undecidable** | below |
| M6 arbitrary computable reals given by programs | not decidable | **undecidable** | below |
| M7 the full path field, uncountable | no presentation | all irrationals normal (LS-39 §6) | below |

**M3.** Paths are indexed as in LS-39 §6 by $\sigma$ with label $\operatorname{lab}(\sigma)$, and $s_\pi=\sum_jW_{\operatorname{lab}(\pi|_j)}$ (root label 0 included). For distinct paths LS-39 §6 gives algebraic independence over $F$ of any finite tuple. Equality of ultimately periodic paths $u\,v^\infty$ is decided by reducing $v$ to its primitive root and absorbing the common suffix of $u$ and $v$ into the period: canonical forms agree iff the first 64 bits agree for all 210 descriptions with $|u|,|v|\le3$ (checker §9, 22 155 pairs). Hence the formal field on symbols $s_\pi$ for distinct canonical forms is the same polynomial algebra as in §3, with the same decision procedure. Each $s_\pi$ is computable by (T4). This field contains infinite sums such as $s_{0^\infty}$ that are not in $E$. Mixed tuples of symbols $w_i$ and $s_\pi$ are independent too: by (T1) the dimension of $V$ equals the rank of the indicator functions of the label sets modulo constants, a combination $\sum c_j\mathbf 1_{T_j}$ that is constant must vanish because some label lies in no $T_j$, and evaluating at a label of depth beyond every $w$-label that separates the paths (it lies in exactly one path set and no singleton) and then at each singleton gives all $c_j=0$.

**M4 (Paper proof).** For a Turing machine $M$ let $\pi^M_j=1$ iff $M$ halts in at most $j$ steps and $j\ge1$, a computable total sequence. If $M$ never halts, $\pi^M=0^\infty$ and $s_{\pi^M}-s_{0^\infty}=0$. If $M$ halts, $\pi^M\ne0^\infty$, so the two paths are distinct and the difference is nonconstant, hence absolutely normal by (T1)–(T2) as in §2. A decision procedure for normality of the value would decide halting. Equality of programs for paths is the same problem.

**M5 (Paper proof).** For $c^M_i=\pi^M_i$ the pattern is bounded. If $M$ never halts, $\sum c^M_iW_i=0$. If $M$ halts at $\tau$, the pattern is nonconstant, and $\sum_{i\ge\tau}W_i=\ell-\sum_{i<\tau}W_i$ is absolutely normal by LS-39(1). Normality of the value decides halting. The programs for constant nonzero patterns $c\equiv k$ give $k\ell$, whose normality is open, so they lie outside the class on which the reduction is used.

**M6 (Paper proof, External input).** For $M$ let $x_M$ have base-10 digit $k$ equal to the $k$th digit of Champernowne's constant $0.123456789101112\ldots$ if $M$ has not halted within $k$ steps and 0 otherwise. This is a computable real (checker §11 prints the gadget). If $M$ never halts, $x_M$ is Champernowne's constant, normal in base 10 (**External input**: Champernowne 1933, locator not reopened). If it halts, $x_M$ has a terminating expansion, so it is rational and not normal. Rationality is also undecidable via $\sum_{k\le\tau}10^{-k!}$ versus the Liouville number. So no algorithm decides normality or rationality of arbitrary programs, and [LS-33](../../phase83/Fields/README.md#25-step-5-exclusion-of-ln-2-and-computability) and [BA-330](../../../docs/barriers.md#ba-330) are the structural reflection of this.

**The field of all computable reals.** It contains $W_0$ for every computable partition, so the polynomial $x-W_0$ over this field is nonconstant but vanishes at the point $W_0$, and (T2) cannot hold with coefficients in such a field (BA-325, BA-330). It also contains the Liouville number $\sum_k10^{-k!}$, which has digits 0 and 1 only and is not normal in base 10. Therefore **no field containing all computable reals has all its irrational elements normal.** The field $E$ evades this because it is countable, effectively presented with decidable equality, and **omits** both ℓ and every pattern sum except finite ones.

**M7 (Paper proof from LS-39 §6).** Any finite tuple of distinct paths is algebraically independent over $F$, so $\mathbb Q(s_\pi:\pi\in\{0,1\}^{\mathbb N})$ has transcendence degree $2^{\aleph_0}$ and every irrational element is absolutely normal (the argument of §2). Only countably many of its elements are computable, and its elements need not be. The countable subfields M3 and M4 are the ones with algorithmic presentations.

## 7. Fixed expressions and the conditional corollary for A

### 7.1 Interval lemma

**Lemma 7.1 (Paper proof, Finite certificate).** Let $e$ be an expression with variables $w_{i_1},\dots,w_{i_k}$ and let $\mathrm{orc}(i,p)$ return an enclosure of $W_i$ of width $\le2^{-p}$, nested as $p$ increases. Any oracle can be made nested by intersecting with its earlier enclosures. Evaluate $e$ with exact interval arithmetic at working precision $p$. Suppose that at precision $p^*$ every divisor's enclosure excludes 0, at distance $\delta_b>0$ for the divisor $b$. Then for **every** $p\ge p^*$ the result has width at most $\Lambda\cdot2^{-p}$, where $\Lambda$ is computed from the enclosures at $p^*$ by the recursion:

* leaf: $\Lambda=1$; constant: $\Lambda=0$; sum and difference: $\Lambda_a+\Lambda_b$;
* product: $\Lambda=M_a\Lambda_b+M_b\Lambda_a+\Lambda_a\Lambda_b$, with $M$ the modulus bound of each enclosure at $p^*$;
* quotient $a/b$: product of $a$ with $1/b$, which has $M=1/\delta_b$ and $\Lambda=\Lambda_b/\delta_b^2$.

*Proof.* Enclosures at larger $p$ are nested in those at $p^*$, so moduli and distances from 0 are controlled by the $p^*$ values. Widths obey $w(A\pm B)=w_A+w_B$, $w(AB)\le M_Aw_B+M_Bw_A+w_Aw_B$ and $w(1/B)\le w_B/\delta^2$. Induct, using $2^{-p}\le1$. $\square$

**Algorithm.** Double $p$ from 4 until all divisors are separated, giving $p^*$ and then $\Lambda$. For a requested $n$ use $p=\max(p^*,\,n+\operatorname{bitlength}\lfloor\Lambda\rfloor)$. Then $\Lambda<2^{\operatorname{bitlength}\lfloor\Lambda\rfloor}$ and the width is below $2^{-n}$. With exact endpoints each node has $O(|e|(p+c))$ bits, so the bit cost is $|e|\cdot T_{\rm leaf}(p)+\mathrm{poly}(|e|,p)$, where $T_{\rm leaf}(p)$ is the time to enclose a single $W_i$ to $2^{-p}$.

**What depends on $e$.** $p^*$ and $\Lambda$ depend on $e$ through the **size of the real divisors**, which no estimate in terms of $|e|$ bounds. The checker (§10) runs the algorithm on *synthetic* oracles (not the $W_i$): surds, with enclosures from integer square roots, compared with 200-digit decimal references. V01 and V03 have $p^*=4$ and $\log_2\Lambda<2$ and $<7$. V02, the expression $1/(\sqrt2-q)$ with $q=\lfloor2^{60}\sqrt2\rfloor/2^{60}$, has size 5, $p^*=64$ and $\log_2\Lambda<124$. At requested precisions 20, 100 and 300 bits the enclosures contain the reference and have width at most $2^{-n}$. This is a finite certificate for these three trees and shows the dependence, nothing more.

### 7.2 No bound in the size of the expression

**Proposition 7.2 (Paper proof).** For the LS-39 partition, and for any partition whose label $i$ first occurs in the first block of stage $12(i+1)$ (A: stage $(3(i+1))^3$), the integer part of $1/W_i$ exceeds $2^{3N/2}$ with $N=3^{12(i+1)}$ (A: $N=3^{(3(i+1))^3}$). Hence any procedure that outputs an approximation to $1/W_i$ with absolute error below 1 writes more than $3N/2-1$ bits, while the expression `(/ 1 w_i)` has size 3 and encoding length $O(\log i)$. The output length alone is doubly exponential in the encoding length. **No algorithm for these partitions evaluates arbitrary expressions in time polynomial in the encoding length of the expression**, even if every $W_i$ is available in polynomial time in the precision. This is independent of A's complexity claim.

### 7.3 Digit extraction

**Proposition 7.3 (Paper proof from (T3)).** Let $e$ be an expression with irrational value $x$, and $b\ge2$. There are computable constants $n_0=n_0(e,b)$ and $c$ such that for $n\ge n_0$ the first $n$ base-$b$ digits of the fractional part of $x$ are determined by any enclosure of $x$ of width $<2^{-(\lceil2n\log_2b\rceil+c)}$.

*Proof.* By (T3) with $\epsilon=1/12$ take $n_0$ so that for all $M\ge n_0$ the frequency of each digit among the first $M$ digits is within $\epsilon$ of $1/b$. Suppose digits $n+1,\dots,2n$ all equal $g$. Then count$_g(2n)-$count$_g(n)\ge n$, but (T3) bounds the left side by $2n(1/b+\epsilon)-n(1/b-\epsilon)=n/b+3n\epsilon$, so $1\le1/b+3\epsilon\le1/2+1/4$, a contradiction. Hence for $n\ge n_0$ no digit is repeated $n$ times directly after position $n$. Let $k/b^n$ be the nearest multiple of $b^{-n}$ below or above the fractional part of $x$. Because the digits after position $n$ are neither all 0 nor all $b-1$ over a stretch of $n$ places, $x$ is at distance at least $b^{-2n}$ from every multiple of $b^{-n}$. An enclosure of width $<b^{-2n}$ lies within a single cell, whose base-$b$ expansion gives the digits. $\square$

Positions $n<n_0$ form a finite table. The constant $n_0$ comes from the separation data of (T3) and is astronomically large (at least $3^{32}$ already for the smallest template). The proposition **does** give extraction at the price of a factor 2 in precision, which sharpens the caution in the [E packet](../../../docs/phase85-potentials.md#e-symbolic-field-and-effective-access) that polynomial approximation does not automatically give canonical digits. The caution still stands for **uniformity in $e$**, for the $n_0$ constant, and for unknown rational outputs.

### 7.4 The conditional corollary for A

**Hypotheses, taken from the [A draft at `88ea2dba`](../Efficient/README.md) and not verified here.**

* **(H1) Cost** (A §4, pending independent complexity review). A's λ is a total algorithm with cold-start bit time $m^{7+o(1)}$ and space $m^{2+o(1)}$ at slot $m$, and for each fixed $i$ it computes $W_i^{A}$ to $2^{-n}$ in time $n^{7+o(1)}$ ($O(1+\log(i+1))$ extra to read $i$).
* **(H2) Independence and rational images on A's partition** (A §§5–7, Paper proof pending review). A's partition satisfies (T1) and (T2) with $H=1$ unit columns and A's dimension cap $K\ge d=k$ eventually.
* **(H3) Digit frequencies** (A §6). The frequency modulus of (T3) holds for A's partition at fixed stratum data.
* **(H4) Births.** Label $i\ge1$ first appears in the first block of stage $(3(i+1))^3$, with $w_r=1$ for $r<216$.

**Corollary 7.4 (Conditional on H1–H3).** Replace λ by A's labelling $\lambda_A$ and put $E^{A}=\mathbb Q(W_0^A,W_1^A,\dots)$.

1. *Field and decision.* Lemmas 2.1–2.2, Theorems 2.3, 3.1 and 4.1 hold verbatim for $E^A$, with the same procedure. Only (T1), (T2) at unit columns, Hermite–Lindemann and the Lean reductions were used.
2. *Fixed expressions.* For each fixed defined expression $e$ there are constants $p^*_e$, $\Lambda_e$ and a deterministic algorithm that computes an enclosure of the value of width $2^{-n}$ in bit time $|e|\,(n+O_e(1))^{7+o(1)}+\mathrm{poly}(|e|\,n)=n^{7+o(1)}$ and space $n^{2+o(1)}$.
3. *Digits.* For fixed $e$ and $b$ and $n\ge n_0(e,b)$ the first $n$ base-$b$ digits cost $\big(2n\log_2b+O(1)\big)^{7+o(1)}$.

*Proof.* (1) is the same proof, since the hypotheses are exactly what A establishes for its partition. (2) By Lemma 7.1 the cost is the leaf cost at precision $p=n+O_e(1)$ for each of the $\le|e|$ leaves, plus polynomial arithmetic, and (H1) gives $n^{7+o(1)}$ for each leaf. The constants $p_e^*,\Lambda_e$ come from the preliminary doubling phase, which is a finite number of evaluations independent of $n$. (3) is Proposition 7.3 with $T_e$ from (2). $\square$

**What fails if A fails.** (1) and the decision procedure survive unchanged on LS-39 (§§2–5), at exponential evaluation cost. (2) and (3) are then only the exponential statements of §5.

**What A would not give.** Proposition 7.2 holds for A as well: no polynomial in $|e|$. The constant $O_e(1)$ and $n_0(e,b)$ are not effectively bounded by any polynomial in $|e|$. A polynomial label algorithm does not speed up the decision (§3), which never evaluates anything.

### 7.5 Scale

Under A the first nonzero class sum is $W_1^A$ with $N=3^{216}$, a number with 104 digits (leading 1143381127), so $3N/2$ has 104 digits (leading 1715071690). $W_2^A$ has $N=3^{729}$, 348 digits (checker §7). The polynomial-time statement is therefore about asymptotics far beyond any precision at which a $W_i$, $i\ge1$, differs from 0, and at precisions below $3N/2$ the algorithm outputs trivial enclosures. This is a limitation of the constructions, and is the same remark as for LS-39 in §5.

## 8. Comparison and priority

No priority claim is made. Comparisons are carried from the earlier notes, whose primary-text checks are recorded there and were not reopened here.

* **Same dichotomy, different object.** [LS-33](../../../docs/results.md#ls-33) proves A1(a)–(e) for a probabilistic partition and an uncountable path field $K_0$, with no computability. $E$ is its deterministic, countable, effectively presented analogue over $\mathbb Q(\ell)$, with a decision procedure, exact undecidability boundaries and the conditional cost corollary. LS-33(5) and BA-330 exclude the field of all computable reals, and §6 gives the elementary reason. The ambient existence of fields of this kind may follow from classical perfect-set theorems ([Phase 83 priority note](../../phase83/Priority/README.md)).
* **Single computable absolutely normal numbers.** Becher–Heiber–Slaman, *A polynomial-time algorithm for computing absolutely normal numbers*, Inf. Comput. 232 (2013), and Lutz–Mayordomo, *Computing absolutely normal numbers in nearly linear time*, give one number with digits in polynomial or nearly linear time; see the [Phase 82 priority note](../../phase82/Priority/README.md). They are not fields, are not expressed through one fixed series and do not concern decision problems. $E$ contains infinitely many independent computable absolutely normal numbers, but the cost and onset here are far worse, and no digit of an element is practically computable.
* **Closure properties.** Classical results of Wall type say that normality is preserved by nonzero rational multiples and rational translates (not reopened here). $E$ is closed under all field operations, with the exceptions decided by §3, and J05 shows that two normal elements can have a rational sum.

## 9. Strongest objection, gaps and the next step

* **Objection.** All of E1–E6 follows from LS-39 plus formal algebra; the new content is the exact decision boundary, the finite-tuple criterion on a **computable** field and the conditional cost corollary. If LS-39 §6 (T1) fails the whole note falls, since LS-39 has a paper proof and no Lean proof of its probabilistic estimates. The independent audit of LS-39 is recorded in [reviews/phase84/A-review.md](../../../reviews/phase84/A-review.md).
* **Gaps.** (i) A's bit-cost proof is unreviewed and so is the transfer of the moving-block estimates to its widths. (ii) The decision procedure's worst-case cost is exponential by expansion, and I give only an external randomized bound. (iii) $n_0(e,b)$ and $p^*_e$ have no a priori bound. (iv) Lean covers algebraic reductions only, not (T1), (T2) or cost. (v) Champernowne's theorem and the Ibarra–Moran and Schwartz–Zippel results are quoted from the standard literature, without verified locators in this run. (vi) Nothing here addresses the rows returning $F\setminus\mathbb Q$.
* **First open step.** Obtain an a priori lower bound for $|Q(W_{i_1},\dots,W_{i_k})|$ in terms of the degree, height and the labels. That would turn $p_e^*$ from an unbounded constant into an explicit function of $e$. It is an irrationality-measure type problem for these numbers, and LS-39 gives none.

## 10. Replay

On Hail, Python 3.14.4, in a private directory created by `mktemp -d /tmp/p85_E.XXXXXX` and removed by an exit trap. Both modes exited 0 with **92 checks and no failure**, identical outputs (`cmp`), 8150 LF bytes, SHA-256 `f16cb56f36a7db23d6107ea12ca7c5d6f0edc0741c959c0a4761023f3dce320d`. Source hashes: `checker.py` `9d5e3b131c7642c0297298646b4d4a39f2c534866ff42293ce47bebea4ecb6b7`, `inputs.json` `53826376d882069bf0ff20c41b68fae7b93f6579c9cfe7bd667e4495fb535f00`.

```sh
python3 -I -B checker.py >plain & a=$!
python3 -I -B -O checker.py >opt & b=$!
wait "$a" && wait "$b" && cmp plain opt && cmp plain expected_output.txt
sha256sum plain opt
```

The checker uses no floats and no `assert`. Windows redirection of Python output writes CRLF, so compare on Hail or normalize line endings. These are finite computations: they check the polynomial engine, the fixtures, the rank computations, the schedules, and interval evaluation on synthetic oracles. They do **not** exercise the real $W_i$, whose first nonzero class sum is below $2^{-4\cdot10^{11}}$.

**Proposed ledger row** (for Package H and the coordinator, not edited here). *E · Field/ — Decision of normality on the computable field $E=\mathbb Q(W_0,W_1,\dots)$ and conditional polynomial evaluation under A. Strongest prior: LS-33, LS-39 §6, BA-330. Change: expression-level decision procedure with exact `UNDEFINED/RATIONAL/ABSOLUTELY_NORMAL/OPEN_F` output, finite-tuple rank criterion, undecidability on program presentations, interval lemma and conditional corollary for A. Evidence: Lean-supported paper proof for E1–E3, Paper proof for E4–E6, Conditional for E7, Finite certificate. Source: this note at its commit. Objection: depends on LS-39 and, for E7, on A's unreviewed cost. Formal: algebraic reductions already in `Phase83FieldReduction`. Next: an a priori separation bound for $|Q(W)|$.*

Prepared with AI assistance from base `53326d5876bd9176250d42a14290f761e3d250c9`. Cross-model review is not independent human peer review.
