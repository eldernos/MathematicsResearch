# Phase 85 E · A computable field of normal numbers and the decision problem

*Package E, built at base `53326d58` and revised at `dea56c65` to repair every item of the [independent review](../../../reviews/phase85/E-review.md) (verdict: accept with revisions), awaiting a fresh review. A is pinned at `656bd6d7` (Efficient subtree `0e6daccedc16cec8a45d128a7d3714ace50dfd52`). Written with AI assistance (Anthropic Sonnet 5.5). Every Phase 85 claim is Open until its independent review is integrated. Cross-model review is not independent human peer review. Finite computations establish only the finite facts they print. Nothing here bears on the normality of ln 2, or of any other fixed classical constant, and no benchmark status changes.*

[Dispatch](../../../docs/phase85-dispatch.md#e--computable-fields-and-the-decision-problem) · [E packet](../../../docs/phase85-potentials.md#e-symbolic-field-and-effective-access) · [LS-39](../../phase84/Computable/README.md) · [Phase 83 fields](../../phase83/Fields/README.md) · [A at the pin](../Efficient/README.md) · [E review](../../../reviews/phase85/E-review.md) · [Lean field reduction](../../../NormalityChecker/Phase83FieldReduction.lean) · [Checker](checker.py) · [inputs](inputs.json) · [expected output](expected_output.txt)

## 0. Statements

Fix the LS-39 algorithm λ first. Write

$$
a_m=\frac{2}{m3^m},\qquad W_i=\sum_{\lambda(m)=i}a_m,\qquad \ell=\sum_iW_i=\ln 2,\qquad F=\mathbb Q(\ell).
$$

Let $E=\mathbb Q(W_0,W_1,\dots)\subset\mathbb R$ and $E_F=F(W_0,W_1,\dots)=\mathbb Q(\ell,W_0,W_1,\dots)$. An **expression** is a finite tree over rational numerals, the symbols $w_i$ (standing for $W_i$), optionally $L$ (standing for ℓ) and optionally path symbols $s_X$ ([§6](#6-presentations-and-obstructions), M3), with $+,-,\times,\div$ and powers `(pow e k)` whose exponent $k$ is a natural-number numeral (its bit length counts toward the size of the tree). Its **formal value** is evaluated in the rational function field $\mathbb Q(L,w_0,w_1,\dots,s_X,\dots)$. Write label indices in canonical decimal form without leading zeros. The checker assumes each distinct path symbol already names a distinct path. Identify equal periodic descriptions first by comparing through the larger preperiod and one common period. Every division is checked, innermost first, before any cancellation, and the base of a power is checked even when $k=0$ (the empty product 1).

**Input model.** The decision procedure of §3 takes a *symbolic* expression in this grammar. It never receives a program. Programs for reals enter only in §6, as presentations for which the corresponding problems are undecidable. The checker's S-expression reader validates the grammar (it rejects the 18 malformed inputs listed in `inputs.json`), but it is a fixture parser and not offered as a public decision interface.

The four outputs are `UNDEFINED` (some division is by the formal zero), `RATIONAL c`, `ABSOLUTELY_NORMAL` (the formal value depends on some class or path symbol) and `OPEN_F`. **`OPEN_F` is the branch on which this method returns no normality verdict:** the formal value lies in $F\setminus\mathbb Q$, a set that contains ℓ itself. A member can be settled by an outside theorem (for example $a\ell+b$ with rational $a\ne0$ is normal iff ℓ is, by invariance results of Wall type), but the method does not do so.

| # | Claim | Evidence | § |
|---|---|---|---|
| E1 | For every finite set of labels the $W_i$ are algebraically independent over $F$. $E$ is a countable field of transcendence degree $\aleph_0$ over $\mathbb Q$ with $E\cap F=\mathbb Q$ and $\ell\notin E$. Every element of $E$ is rational or absolutely normal, and every element of $E_F\setminus F$ is absolutely normal and transcendental over $F$. | Lean-supported paper proof from LS-39 §6 | [§2](#2-independence-the-field-and-the-dichotomy) |
| E2 | **Decision.** Given an expression, one algorithm outputs `UNDEFINED`, `RATIONAL c`, `ABSOLUTELY_NORMAL` or `OPEN_F`. Rationality and equality are decided on the whole defined domain, with $L$ included. Normality is decided completely without $L$ and on every defined value outside $F$. `OPEN_F` is the unclassified branch (a value in $F\setminus\mathbb Q$, including ℓ). | Paper proof, Finite certificate | [§3](#3-the-decision-procedure) |
| E3 | **Finite tuples in $E$.** $x_1,\dots,x_n\in E$ are jointly normal in one integer base iff in every base iff $1,x_1,\dots,x_n$ are $\mathbb Q$-linearly independent. This is a rank computation. | Lean-supported paper proof, External input (Weyl) | [§4](#4-finite-tuples) |
| E3′ | **Finite tuples in $E_F$.** A nonzero integer row with a rational value rejects joint normality in every base. If no nonzero row has its value in $F$, the tuple is jointly normal in every base. Otherwise, in base $b$, the tuple is jointly normal iff **every** nonzero row with value in $F$ has a base-$b$ normal value. Both row lattices are integer kernels. | Paper proof, External input (Weyl, Wall), Finite certificate | [§4](#4-finite-tuples) |
| E4 | Each element of $E_F$ is a computable real, uniformly in a defined expression. The stated exhaustive LS-39 selector costs $\exp(\Theta(m\log\log m))$ at slot $m$. This is used only as an upper bound for evaluation by this implementation. | Paper proof | [§5](#5-computability-and-scale) |
| E5 | Presentation matters. The four-way classification is decidable on symbolic expressions including $L$ and ultimately periodic paths. Normality is decided outside `OPEN_F`. Undecidable: expressions in path symbols given by total bit programs (every individual path sum is absolutely normal, so the raw single-symbol question has the constant answer yes), programs for bounded patterns $\sum c_iW_i$ with the index-zero convention, and programs for arbitrary computable reals (base-10 normality via Champernowne, normality in any fixed base and absolute normality via a fixed absolutely normal source). No field containing all computable reals can have every irrational element normal. | Paper proof, External input (Champernowne) | [§6](#6-presentations-and-obstructions) |
| E6 | **Fixed expressions.** One interval algorithm with outward dyadic rounding evaluates a fixed defined expression $e$ to $2^{-n}$ with $O_e(p+1)$-bit endpoints and a constant number of oracle calls per leaf in the final evaluation. The constants $p^*_e$ and $\Lambda_e$ are computable from $e$, but no useful explicit estimate is stated. No algorithm that writes an explicit binary approximation is polynomial in the encoding length of $e$. | Paper proof, Finite certificate | [§7](#7-fixed-expressions-and-the-transfer-to-a) |
| E7 | **Transfer to A at `656bd6d7`** (zero background). The field presentation, the decision procedure and the tuple criteria hold verbatim for A's partition. A fixed defined expression is evaluated to $2^{-n}$ in time $n^{7+o(1)}$ and space $n^{2+o(1)}$. For a value classified `ABSOLUTELY_NORMAL` and a fixed base $b$, the canonical first $n$ digits cost $(2n\log_2b+O(1))^{7+o(1)}$ for $n\ge n_0(e,b)$. Rational values use the exact branch. `OPEN_F` values are outside the digit conclusion. | Paper proof relying on A's reviewed paper proofs at the pin | [§7.4–7.5](#74-transfer-to-a-at-656bd6d7) |
| E8 | Scale, as an absolute-error statement. For LS-39 (first positive label at $N_1=3^{24}$) and for A ($N_1=3^{216}$), $0<W_i<2^{-3N_1/2}$ for every $i\ge1$ and $0<\ell-W_0<2^{-3N_1/2}$. | Paper proof, Finite certificate | [§5](#5-computability-and-scale), [§7.5](#75-scale) |

**What is not claimed.** No statement about ℓ, nor about the rows that return elements of $F\setminus\mathbb Q$ (the residual case of E3′ contains the normality of ℓ), nor about the digits of any unchanged classical constant. No practical evaluator. No polynomial bound in the size of the expression, either for exact symbolic expansion or for explicit output. A's cost bounds are used only as reviewed at the pin. Nothing here changes a benchmark status.

## 1. Inputs and quantifier order

LS-39 fixes the algorithm and **then** allows arbitrary bounded integer columns $v_i\in[-H,H]^d$, including noncomputable choices depending on the whole partition. Put $X=\sum_iv_iW_i$, $p=\ell v_0$, $V=\mathrm{span}_{\mathbb R}\{v_i-v_0\}$, $A=p+V$. This note uses only the following parts of [LS-39](../../phase84/Computable/README.md) (Paper proof, registry [LS-39](../../../docs/registry/LS.toml), independent audit [reviews/phase84/A-review.md](../../../reviews/phase84/A-review.md)).

* **(T1) Descent and independence** ([§6](../../phase84/Computable/README.md#6-deterministic-descent-and-paths)). If $V\ne0$ and $U$ is a matrix of independent differences $v_{j_s}-v_0$ spanning $V$, the coordinates of $t=U^{+}(X-p)$ are algebraically independent over $F$ for a rational left inverse $U^{+}$.
* **(T2) Rational images** (theorem statement, [§§4–5](../../phase84/Computable/README.md#4-restoring-the-means-with-explicit-constants), [§6](../../phase84/Computable/README.md#6-deterministic-descent-and-paths)). For $P,Q$ polynomials over $F$ with $Q|_A\not\equiv0$ and $(P/Q)|_A$ nonconstant, $Q(X)\ne0$ and $P(X)/Q(X)$ is absolutely normal.
* **(T3) Digit frequencies** ([§5](../../phase84/Computable/README.md#5-full-prefixes-moduli-and-words)). For fixed stratum data (template, $d$, $H$, labels $u,v$, separation $\eta$) every integer base and every $\epsilon>0$ have a cutoff after which every digit frequency is within $\epsilon$.
* **(T4) Computability and births.** λ is a total algorithm, all classes are infinite, the tail of $\sum a_m$ after slot $t$ is at most $3^{-t}/(t+1)$, and label $i\ge1$ cannot occur before stage $12(i+1)$ ($w_r=1$ below stage 24, so $\lambda(m)=0$ for all odd $m<3^{24}$). The stated exhaustive selector of LS-39 §2 costs $\exp(\Theta(m\log\log m))$ bit time per slot $m$. It is used below only as an upper bound for evaluation by this implementation.

LS-39 has no Lean proof. The **algebraic** deductions of §2 and the row step of §4 are kernel-verified once (T1) and (T2) are given as hypotheses, in [`NormalityChecker.Phase83FieldReduction`](../../../NormalityChecker/Phase83FieldReduction.lean). For its two hypotheses `AlgebraicIndependent F P` and `RationalImages F P N` take $P=\{W_i\}$ and $N$ absolute normality. The relevant declarations are [`finite_fraction`](../../../NormalityChecker/Phase83FieldReduction.lean#L45), [`denominator_ne_zero`](../../../NormalityChecker/Phase83FieldReduction.lean#L71), [`transcendental_iff_outside`](../../../NormalityChecker/Phase83FieldReduction.lean#L103), [`outside_iff_nonconstant`](../../../NormalityChecker/Phase83FieldReduction.lean#L114), [`image_of_outside`](../../../NormalityChecker/Phase83FieldReduction.lean#L141), [`scalar_equivalences`](../../../NormalityChecker/Phase83FieldReduction.lean#L156), [`irrational_not_mem`](../../../NormalityChecker/Phase83FieldReduction.lean#L169), [`log_two_irrational`](../../../NormalityChecker/Phase83FieldReduction.lean#L245), [`log_two_not_mem`](../../../NormalityChecker/Phase83FieldReduction.lean#L309) and [`independent_iff_normal_rows`](../../../NormalityChecker/Phase83FieldReduction.lean#L362). I have not rebuilt them in this run.

**Order.** First λ. Then labels, expressions, tuples and bases. Nothing below is conditioned on a probability event, and no later choice feeds back into λ. The theorem for the partition of Package A replaces (T1)–(T4) by A's versions ([§7.4](#74-transfer-to-a-at-656bd6d7)).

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

(3) Countability: finitely many symbols and rational data per element. $E=\bigcup_k\mathbb Q(W_0,\dots,W_{k-1})$, and each $W_i$ is independent over $F$, so $\operatorname{trdeg}\ge k$ for every $k$. $E\cap F=\mathbb Q$ by (1). The number ℓ is irrational (Lean `log_two_irrational`), lies in $F$, so $\ell\notin E$ (`irrational_not_mem`, `log_two_not_mem`). Irrationality suffices for this exclusion. Adding the independent formal symbol $L$ needs the stronger fact that ℓ is transcendental (Lemma 2.2, Hermite–Lindemann), a separate external input. $\square$

**Remarks.**

* *Rational values are exactly the formal constants.* A rational number has a finite orbit under $x\mapsto bx\bmod1$, so it is normal in no base. Therefore on $E$ "normal in one base", "absolutely normal", "irrational" and "transcendental over $\mathbb Q$" coincide, while **simple** normality in one base does not (for example $1/3$ is simply normal in base 2).
* *ℓ is outside by necessity, and `OPEN_F` is nonempty.* For every nonconstant $g\in\mathbb Q(L)$ the value $g(\ell)$ is irrational (ℓ is transcendental) and lies in $F\setminus\mathbb Q$, where this method returns no verdict. For $g=\mathrm{id}$ this is the open question BC-09. For rational affine $g$ theorems of Wall type, from outside this note, relate it to ℓ, and for nonlinear $g$ it is also unclassified here. Inside $E_F$ the proper tail $\ell-\sum_{i<k}W_i$ with $k\ge1$ is the pattern sum with $c=\mathbf 1_{i\ge k}$, a nonconstant bounded pattern, so it is absolutely normal by LS-39(1), in agreement with Theorem 2.3(2) since it depends on $w_0,\dots,w_{k-1}$ (checker F16 for $k=2$ and F28 for $k=1$). It lies in $E_F\setminus E$. For $k=0$ the pattern is constant 1 and the sum is ℓ itself (F10).
* *Why not all labels.* The infinite sum $\sum_iW_i=\ell$ is not in $E$. A field containing a complementary pair contains ℓ, as in [LS-33 A1(e)](../../phase83/Fields/README.md#25-step-5-exclusion-of-ln-2-and-computability). In $E$ every expression involves finitely many symbols, so a spare label always exists.

## 3. The decision procedure

```text
decide(e):                                   # e a symbolic expression over Q, w_i, s_X, L
    for each subexpression, innermost first:
        compute its formal value as a pair (num, den) of sparse rational polynomials
        at a division a / b: if num(b) is the zero polynomial return UNDEFINED
        at a power (pow a k): check a first, also for k = 0
    f = formal value of e
    if some generator w_i or s_X has  d num/dg * den - num * d den/dg  != 0:
        return ABSOLUTELY_NORMAL              # value in the field generated by E_F, outside F
    if  the same quantity for L is nonzero:
        return OPEN_F                         # value in Q(ln 2) minus Q: no normality verdict here
    return RATIONAL c  where num = c * den    # all partial derivatives vanish, so c is in Q
```

**Theorem 3.1 (Paper proof).** The procedure terminates, and:

* `UNDEFINED` iff the real evaluation of $e$ (with $w_i:=W_i$, $L:=\ell$) divides by exactly 0 at the innermost bad division. The test at a division $P/Q$ by $R/S$ with defined children is whether $R$ is the zero polynomial. It precedes any cancellation, including under a zero factor or a zeroth power.
* otherwise every intermediate divisor of the real evaluation is a nonzero real, the real value is $f(\ell,W)$ for the returned formal value $f$, and the output is correct by Theorem 2.3: `RATIONAL c` means value $c$, normal in no base; `ABSOLUTELY_NORMAL` means absolutely normal and transcendental over $F$; `OPEN_F` means a value in $F\setminus\mathbb Q$, on which the procedure returns no normality verdict.

*Proof.* Evaluation is a field homomorphism on its domain (Lemma 2.2). Induct on the tree. A first bad division has a formally zero divisor whose own subtree is defined, so the real divisor is the image of the zero polynomial, namely 0. If all divisors are formally nonzero, injectivity makes their real values nonzero, so the real evaluation is defined and equals the image of the formal value. The three tests are Theorem 2.3(1)–(2). The partial-derivative test is exact in characteristic zero, one variable at a time over the field of the others: if all partials vanish, the value lies in $\mathbb Q(L)$ when only the $L$ partial may survive and in $\mathbb Q$ when that one vanishes too. A rational function over ℚ with all partial derivatives zero is a constant of ℚ, and the quotient of any monomial coefficient of num and den gives $c$. $\square$

**Domain.** Equality in $E_F$ is decidable ($PQ'=P'Q$), also for `OPEN_F` values. Rationality is decidable on every defined value, with $L$ included. Normality, absolute normality and simple normality in a given base are decided on all defined expressions that do not return `OPEN_F`: a `RATIONAL c` output is normal in no base and simply normal in base $b$ exactly when the periodic digit block of $c$ is balanced, and every `ABSOLUTELY_NORMAL` output is fully normal. With $L$ the single undecided class is $F\setminus\mathbb Q$ (`OPEN_F`), and it includes the normality of ℓ. The tail example needs $k\ge1$: $\ell-\sum_{i<k}W_i$ is `ABSOLUTELY_NORMAL` for $k\ge1$ (F16, F28), while $k=0$ is ℓ (F10).

**Cost.** The checker expands every subtree to a sparse polynomial pair. Charge bit lengths: the time is polynomial in the number of monomials produced and in their coefficient bit lengths, and both can be exponential in the tree size. Nine nested squares have tree size 37 and degree 512 (257 monomials); $(w_0+\dots+w_3)^8$ has 165 monomials; a binary exponent is worse: the tree `(pow (+ w0 w1) 64)` has size 5 but 65 monomials with a 61-bit coefficient $\binom{64}{32}$, and $(w_0+w_1)^{2^k}$ has $2^k+1$ monomials and coefficients of about $2^k$ bits (checker §8). Exact output can also outgrow the tree without any variable: nine nested squares of the constant 2 form a tree of size 19 whose value is $2^{512}$. **No polynomial bound in the size of the expression is claimed** for the classification by expansion or for exact rational output. Whether a division-free subtree is identically zero is polynomial identity testing. Randomized algorithms exist in the arithmetic-circuit model, but their error and running time depend on a degree bound (up to $2^{|e|}$ here), on coefficient heights and on the prime selection, none of which this note charges, and a zero test is not a classification. Every intermediate division is tested on a **formal** value, so no pole is ever evaluated, and removable poles are harmless: $(w_0^2-w_1^2)/(w_0-w_1)=w_0+w_1$ is a defined, normal element (F01), although at the synthetic point $w_0=w_1=2$ the tree itself cannot be evaluated (checker §3). That is exactly the situation LS-39's regularization avoids.

**Exact fixtures** (checker §1; each also cross-checked at 6 points over ℚ and modulo $2^{61}-1$ by an independent tree evaluator, and each with its smallest field among $\mathbb Q$, $E=\mathbb Q(w)$, $\mathbb Q(w,s)$, $F=\mathbb Q(L)$, $E_F=\mathbb Q(L,w)$ and $\mathbb Q(L,w,s)$, decided by dependence of the reduced value, not by appearance in the tree):

| Fixture | Expression | Output |
|---|---|---|
| F02 constant disguised | $6w_0(w_1+w_2)/(2(w_1+w_2)w_0)$ | `RATIONAL 3` |
| F09 normal quotients, constant sum | $w_0/(w_0+w_1)+w_1/(w_0+w_1)$ | `RATIONAL 1` |
| F13 constant of $\mathbb Q(\ell)$ disguised | $(L+w_0)/(L+w_0)$ | `RATIONAL 1` |
| F03, F21 vanishing denominator | $w_0/(w_1-w_1)$, $1/(w_3-w_3)$ | `UNDEFINED` |
| F04 zero only after expansion | $w_0/((w_0+w_1)^2-(w_0^2+2w_0w_1+w_1^2))$ | `UNDEFINED` |
| F05, F17 bad division under a zero or $L$ factor | $0\cdot w_2/(w_3-w_3)$ | `UNDEFINED` |
| F24, F25 bad division under a zeroth power; zero product as divisor | $(w_0/(w_1-w_1))^0$; $w_0/(0\cdot w_1)$ | `UNDEFINED` |
| F26, F27 zero numerator; zeroth power of a formal zero (convention $x^0=1$) | $0/w_0$; $(w_0-w_0)^0$ | `RATIONAL 0`; `RATIONAL 1` |
| F01 removable pole | $(w_0^2-w_1^2)/(w_0-w_1)$ | `ABSOLUTELY_NORMAL`, value $w_0+w_1$ |
| F06, F07 repeated label | $w_0+w_0+w_0-3w_0$; $w_5(w_5+1)-w_5^2$ | `RATIONAL 0`; normal, value $w_5$ |
| F08 genuine nonconstant image | $w_0/(w_0+w_1)$ | `ABSOLUTELY_NORMAL` |
| F10, F15 | $L$, $L^2$ | `OPEN_F` |
| F29, F30, F31 | $(L+1)/(L+2)$; $3L+2$; $(L^2-1)/(L-1)$ with value $L+1$ | `OPEN_F` (F30 is classified only through an outside invariance theorem) |
| F11, F12 | $w_0+L$; $(w_0+L)-L$ | normal in $E_F\setminus E$; normal, in $E$ (value $w_0$) |
| F16, F28 tails | $L-w_0-w_1$ ($k=2$); $L-w_0$ ($k=1$) | normal, in $E_F\setminus E$ |
| F20, F22 path symbols | $s_{0^\infty}+w_0$; $s_{0^\infty}-s_{(01)^\infty}$ | normal, **outside $E$** (smallest field $\mathbb Q(w,s)$) |
| F23 | $s_{0^\infty}-s_{0^\infty}$ | `RATIONAL 0` |

## 4. Finite tuples

**Theorem 4.1 (Lean-supported paper proof, External input).** For $x_1,\dots,x_n\in E$ and any integer base $b\ge2$ the following are equivalent: $(b^mx_1,\dots,b^mx_n)_{m\ge0}$ is uniformly distributed modulo one in $[0,1)^n$; the same for every base; $1,x_1,\dots,x_n$ are $\mathbb Q$-linearly independent; every nonzero integer row $h$ has $h\cdot x$ irrational; every such $h\cdot x$ is absolutely normal. The same holds in the path field of §6.

*Proof.* The last three equivalences are Lean `independent_iff_normal_rows` with Theorem 2.3. If a dependence exists, clear denominators to get $h\ne0$ with $h\cdot x=p\in\mathbb Z$ (a rational value $p/q$ is cleared by the row $qh$), so $e(h\cdot b^mx)=1$ for all $m$ and the Weyl average is 1. If independent, every $h\cdot x$ is absolutely normal, so $\frac1M\sum_{m<M}e(b^m\,h\cdot x)\to0$ for all nonzero $h$, and the multidimensional Weyl criterion gives uniform distribution (**External input**: Kuipers–Niederreiter, *Uniform Distribution of Sequences*, Ch. 1, Theorems 6.2–6.3, as recorded in [Phase 83 §2.3](../../phase83/Fields/README.md#23-step-3-joint-normality)). $\square$

**Decision.** Write $x_i=P_i/Q_i$, $D=\prod Q_i$ and $N_i=P_i\prod_{j\ne i}Q_j$. Then $c_0+\sum c_ix_i=0$ iff $c_0D+\sum c_iN_i=0$ as polynomials, so independence is the statement that the $n+1$ polynomials $D,N_1,\dots,N_n$ are $\mathbb Q$-linearly independent: a rank computation over ℚ on the coefficient matrix, polynomial in the size and bit lengths of that expanded matrix. A dependence yields a primitive integer row $h$ and the rational value $h\cdot x$ (checker §4):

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
| J13 $(s_{0^\infty}-s_{(01)^\infty},s_{0^\infty},s_{(01)^\infty})$; J14 $(s_{0^\infty},s_{(01)^\infty},w_0)$ | row $(1,-1,1)$, value 0; independent |

J05 and J10 show that marginal normality of each coordinate does not give joint normality, even inside $E$.

**Tuples in $E_F$.** For a tuple that may contain $L$ and path symbols, put $\Lambda_F=\{h\in\mathbb Z^n:h\cdot x\in F\}$ and $\Lambda_{\mathbb Q}=\{h\in\mathbb Z^n:h\cdot x\in\mathbb Q\}$, so $\Lambda_{\mathbb Q}\subseteq\Lambda_F$.

**Theorem 4.2 (Paper proof, External input).** Let $x_1,\dots,x_n$ be defined expression values.

1. *Both lattices are computable.* With $D,N_i$ as above, $f_h=h\cdot x=(\sum h_iN_i)/D$. By Theorem 2.3(1) and §3, $f_h\in F$ iff $\partial f_h/\partial g=0$ for every class or path symbol $g$, and $f_h\in\mathbb Q$ iff additionally $\partial f_h/\partial L=0$. The numerator of $\partial f_h/\partial v$ is $\sum_ih_i(N_i'D-N_iD')$ with $'=\partial/\partial v$, linear in $h$. Equating all its monomial coefficients to zero and clearing denominators gives an integer system, and $\Lambda_F$ ($v$ ranging over the class and path symbols) and $\Lambda_{\mathbb Q}$ ($v$ ranging over all symbols) are its saturated integer kernels.
2. *Rational row.* If $\Lambda_{\mathbb Q}\ne0$, the tuple is jointly normal in **no** base.
3. *Zero lattice.* If $\Lambda_F=0$, the tuple is jointly normal in **every** base.
4. *Residual case.* If $\Lambda_{\mathbb Q}=0\ne\Lambda_F$ then, for a given base $b$, the tuple is jointly normal in base $b$ iff $h\cdot x$ is normal in base $b$ for **every nonzero** $h\in\Lambda_F$. A lattice basis lists the residual rows, but normality of the basis values alone does not establish the condition.

*Proof.* (1) is the derivative test of Theorem 3.1 applied to $f_h$ for each $h$, and the system is the stated one. (2) A nonzero $h\in\Lambda_{\mathbb Q}$ has $h\cdot x=p/q$, and $h\cdot b^mx\bmod1=b^mp/q\bmod1$ takes finitely many values, so this projection of $(b^mx)_m$ to the circle is not uniformly distributed, and a uniformly distributed sequence in $[0,1)^n$ would project to a uniformly distributed one. (3) Every nonzero row value lies outside $F$, hence depends on some class or path symbol and is absolutely normal by Theorem 2.3(2); Weyl as in Theorem 4.1 gives joint normality. (4) By Weyl, joint normality in base $b$ means $\frac1M\sum_{m<M}e(b^m\,h\cdot x)\to0$ for all nonzero $h$. The one-dimensional Weyl criterion applied to $y=h\cdot x$ with the multiples $kh$, $k\ne0$, says this holds for all nonzero $h$ iff every nonzero row value $h\cdot x$ is base-$b$ normal (Wall: $y$ is normal in base $b$ iff $(b^my)$ is uniformly distributed modulo 1; **External input**, Kuipers–Niederreiter Ch. 1 §8, locator not reopened here). Rows outside $\Lambda_F$ are absolutely normal by Theorem 2.3(2), so only rows in $\Lambda_F$ impose a condition. $\square$

For tuples without $L$, $\Lambda_F=\Lambda_{\mathbb Q}$ is the lattice of relations of Theorem 4.1, and the checker verifies on every L-free fixture that the derivative lattice and the nullspace of $(1,f_1,\dots,f_n)$ agree. A returned nonrational value alone cannot force an open verdict: the tuple $(\ell,\ell)$ has the row $(1,0)$ returning ℓ, but the row $(1,-1)$ has value 0 and already rejects. The singleton $(\ell)$ genuinely asks for the normality of ℓ. Checker §4b:

| Tuple | $\Lambda_{\mathbb Q}$, $\Lambda_F$ | Verdict |
|---|---|---|
| JF01 $(L,L)$ | rank 1 (row $(1,-1)$, value 0), rank 2 | reject |
| JF09 $(L+1,2L+3)$ | rank 1 (row $(2,-1)$, value $-1$), rank 2 | reject |
| JF08 $(w_0+L,2(w_0+L),w_1)$ | rank 1 (row $(2,-1,0)$, value 0), rank 1 | reject |
| JF04 $(w_0+L,w_1+L)$ | 0, 0 | accept in every base |
| JF02 $(L)$ | 0, rank 1 (basis $(1)$, value $L$) | residual: normality of ℓ |
| JF05 $(L,L^2)$ | 0, rank 2 (basis $(1,0)$, $(0,1)$, values $L$, $L^2$) | residual: every row $h_1\ell+h_2\ell^2$ |
| JF03 $(w_0+L,w_0+2L)$ | 0, rank 1 (row $(1,-1)$, value $-L$) | residual: normality of ℓ |
| JF06 $(w_0,2w_0+L)$ | 0, rank 1 (row $(2,-1)$, value $-L$) | residual: normality of ℓ |
| JF07 $(w_0,w_1,w_0+w_1+L)$ | 0, rank 1 (row $(1,1,-1)$, value $-L$) | residual: normality of ℓ |

JF06 shows two coordinates that are each absolutely normal (Theorem 2.3) whose joint normality is equivalent to the normality of ℓ, so the residual case cannot be removed by this method.

**The depth-3 prefix-path family** (checker §5). Let $\operatorname{lab}(\sigma)=2^{|\sigma|}-1+\mathrm{int}_2(\sigma)$ be the breadth-first label of a binary string. The eight truncated path sums $y_\sigma=\sum_{j\le3}w_{\operatorname{lab}(\sigma|_j)}$, $\sigma\in\{0,1\}^3$, together with 1 have rank 9: each has a distinct depth-three label occurring in no other row and the constant 1 supplies the ninth independent row. So they are jointly normal, and all 28 differences are nonconstant. The labels of the 8191 nodes through depth 12 are exactly $0,\dots,8190$. The LS-39 explicit irrational $\sum_{\lambda(m)+1=2^j}a_m=s_{0^\infty}=W_0+W_1+W_3+W_7+\cdots$ is the limit of the truncations $W_0+W_1+W_3+W_7+W_{15}+\cdots$. It is not in $E$ (the labels $2^j-1$ are infinitely many) but belongs to the path field of §6.

## 5. Computability and scale

**Theorem 5.1 (Paper proof).** There is a total algorithm that, given an expression $e$ whose formal evaluation is defined and a natural $n$, outputs dyadic endpoints $lo\le hi$ with $hi-lo\le2^{-n}$ enclosing its value. In particular every element of $E_F$ is a computable real.

*Proof.* By (T4), $W_i$ to within $3^{-t}/(t+1)$ is the sum over odd slots $\le t$ with $\lambda=i$, so a computable enclosure of every leaf of width $2^{-p}$ is obtained for every $p$ (the sum through $t=p+2$ has tail $<2^{-p-1}$, checker §7, $n\le2000$). The value of ℓ is the standard series. Intervals add, subtract and multiply, and a quotient first takes a reciprocal. For a division, double the working precision until the divisor's enclosure excludes 0. This terminates because the divisor is a **nonzero** real, guaranteed by Theorem 3.1 since the formal check is complete. Once all divisors are separated the width is $O_e(1)\cdot2^{-p}$ (Lemma 7.1), so a finite further precision reaches $2^{-n}$. $\square$

**Cost under LS-39.** The stated exhaustive selector of LS-39 §2 determines the labels of the slots up to $m$ in $\exp(\Theta(m\log\log m))$ bit time. An enclosure of a fixed expression to $n$ bits uses slots up to $n+O_e(1)$, so this implementation costs $\exp(O_e(n\log\log n))$ bit operations: computable and not practical. This is an upper bound for this implementation only. The count gives no lower bound for approximating an individual generator, and no lower bound for any other algorithm.

**Scale (checker §7).** By (T4), $w_r=1$ below stage 24, so the unique permutation gives $\lambda(m)=0$ for every odd $m<3^{24}=282429536481$. Label $i\ge1$ first occurs at stage $12(i+1)$ with $N=3^{12(i+1)}$ and lies in the first block, slots $N,N+2,\dots,N+2(w-1)$. Hence

$$
a_{N+2(w-1)}\le W_i\le\tfrac98a_N,\qquad
\tfrac32N<-\log_2W_i<3(N+2w).
$$

The upper bound uses $a_{m+2}<a_m/9$ and $\tfrac98\cdot2/N<1$, then $3^N>2^{3N/2}$. The lower bound uses $m3^m<2^{3m+1}$, which holds for all $m\ge1$ since $(8/3)^m\ge1+5m/3>m/2$ (Bernoulli). Checker §7 also verifies both integer inequalities exactly for $m,j\le3000$.

Every slot carrying a positive label is at least $N_1=3^{24}$, and the tail of $\sum a_m$ after slot $N_1-2$ is at most $3^{-(N_1-2)}/(N_1-1)<2^{-3N_1/2}$ (the integer inequality $2^{3N}<3^{2N-4}(N-1)^2$ for $9\le N\le3000$ is checked in §7 and its truncated version is the stated one). So $0<\ell-W_0=\sum_{i\ge1}W_i<2^{-3N_1/2}$ and $0<W_i<2^{-3N_1/2}$ for each $i\ge1$, where $\lfloor3N_1/2\rfloor=423\,644\,304\,721$. In absolute-error terms, at every precision $n\le4.2\cdot10^{11}$ bits each $W_i$, $i\ge1$, is within $2^{-n}$ of 0 and $W_0$ is within $2^{-n}$ of $\ln2$. These are inequalities between the numbers $W_i$ and ℓ. They say nothing about agreement of digit prefixes, and nothing about the output of a particular algorithm. This is a property of the LS-39 construction, not of the theorem.

## 6. Presentations and obstructions

| Model | Equality of presented elements | Normality of the value | Evidence |
|---|---|---|---|
| M1 expressions in $w_i$ over ℚ | decidable | decidable | §3 |
| M2 expressions in $w_i$ and $L$ | decidable | decidable except class $F\setminus\mathbb Q$ | §3 |
| M3 symbols $s_\pi$ for ultimately periodic paths, symbolic expressions | decidable | decidable | below |
| M4 **expressions** in symbols $s_\pi$ for paths given by total bit programs | undecidable | undecidable (but every **individual** $s_\pi$ is absolutely normal: the raw single-symbol question has the constant answer yes) | below |
| M5 sums $\sum c_iW_i$, $c$ a computable bounded sequence given by a program | undecidable | undecidable | below |
| M6 arbitrary computable reals given by programs | undecidable | undecidable | below |
| M7 the full path field, uncountable | no presentation | all irrationals normal (LS-39 §6) | below |

**Individual paths and expressions over paths.** The two questions must not be confused. Every individual path sum $s_\pi$ is absolutely normal (it is nonconstant, see M7), so the question "is $s_\pi$ normal?" for a program-given path has the answer yes. What is undecidable (M4) is equality of two such symbols and the normality of **expressions** in them, such as the difference of two path sums.

**M3.** For mixed tuples in §§3–5 and 7.4 take a separating depth beyond all named singleton labels, with a spare node. This gives each pure path unit and zero. Subtracting the path units from the singleton columns gives the other units. Paths are indexed as in LS-39 §6 by $\sigma$ with label $\operatorname{lab}(\sigma)$, and $s_\pi=\sum_jW_{\operatorname{lab}(\pi|_j)}$ (root label 0 included). For distinct paths LS-39 §6 gives algebraic independence over $F$ of any finite tuple. Any finite set of distinct infinite paths has a sufficiently deep level with one separate node for each path and a spare node; for mixed path and class symbols take the depth above every named singleton as well. Their indicator columns together with the singletons give full affine rank. This proves the mixed independence of finitely many $w_i$ and $s_\pi$, including that the all-zero path sum $s_{0^\infty}$ lies outside $E$. Equality of ultimately periodic paths $u\,v^\infty$ is decided by reducing $v$ to its primitive root and absorbing the common suffix of $u$ and $v$ into the period. For two descriptions it is enough to compare $\max(|u_1|,|u_2|)+\operatorname{lcm}(|v_1|,|v_2|)$ places, one full common period beyond the larger preperiod, and the canonical forms agree iff those words agree (checker §9 verifies this on all 210 descriptions with $|u|,|v|\le3$, 22 155 pairs, with each pair's own bound and also with 64 places). Hence the formal field on symbols $s_\pi$ for distinct canonical forms is the same polynomial algebra as in §3, with the same decision procedure. Each $s_\pi$ is computable: a machine computing an individual path computes its sum by deciding membership up to a finite slot cutoff and bounding the tail by (T4). There are continuum many distinct path sums and only countably many computable reals.

**M4 (Paper proof).** The input is an expression in path symbols with the promise that the bit programs are total. Neither an effective enumeration of all such programs nor decidable path identity is assumed. For a Turing machine $M$ put the path $\pi^M=c^M$ with the index-zero convention of M5 below. If $M$ never halts, $\pi^M=0^\infty$ and $s_{\pi^M}-s_{0^\infty}=0$. If $M$ halts, $\pi^M\ne0^\infty$, so the two paths are distinct and the difference is nonconstant, hence absolutely normal by (T1)–(T2) as in §2. A decision procedure for the normality of the value would decide halting. Equality of two path programs is the same problem.

**M5 (Paper proof; index-zero convention).** For a machine $M$ with halting time $\tau\in\{0,1,2,\dots\}$ ($\tau=\infty$ if it never halts) put $c^M_0=0$ and, for $i\ge1$, $c^M_i=1$ iff $M$ has halted within $i$ steps. Then $c^M=0^\infty$ if $M$ never halts, and $c^M=0^k1^\infty$ with $k=\max(\tau,1)\ge1$ otherwise. Without the convention a machine halting at step 0 would give the constant pattern 1, whose sum is ℓ, an open case. With it: if $M$ never halts, $\sum c^M_iW_i=0$. If $M$ halts, $\sum_{i\ge k}W_i=\ell-\sum_{i<k}W_i$ with $k\ge1$ is absolutely normal by LS-39(1). Normality of the value decides halting (checker §11 prints the patterns, including $\tau=0$). Programs for constant nonzero patterns $c\equiv k$ give $k\ell$, whose normality is open, so they lie outside the subclass on which the reduction is used.

**M6 (Paper proof, External input).** Two gadgets, each with the halting convention that digit $k\ge1$ is replaced by 0 iff $M$ has halted within $k$ steps (so $\tau=0$ gives all zeros).

* *Base 10, Champernowne.* Digit $k$ of $x_M$ is the $k$th digit of Champernowne's constant $0.123456789101112\ldots$ if $M$ has not halted within $k$ steps and 0 otherwise. If $M$ never halts, $x_M$ is Champernowne's constant, normal in base 10 (**External input**: Champernowne 1933, locator not reopened). If it halts, $x_M$ has a terminating expansion, so it is rational and not normal. This decides nothing about other bases and states **base 10** only.
* *Any fixed base $b$ and absolute normality.* Replace Champernowne by the fixed absolutely normal source $s_{0^\infty}$ (the computable all-zero path sum, irrational and absolutely normal by M7). Its base-$b$ digits are computable by interval refinement: refine an enclosure until it lies strictly inside one cell $[k/b^n,(k+1)/b^n)$, which happens eventually because the value is irrational (checker §11 runs the refinement on $\sqrt2$ as an illustration). Let digit $k$ of $x_M^{(b)}$ be the base-$b$ digit of $s_{0^\infty}$ if $M$ has not halted within $k$ steps and 0 otherwise. A non-halting $M$ gives $s_{0^\infty}$, normal in every base. A halting $M$ gives a rational. So normality in base $b$, for each fixed $b\ge2$, and absolute normality are undecidable on programs.

Rationality is also undecidable: put the digit 1 at position $k!$ iff $M$ has not halted within $k$ steps. A halting machine gives a rational, a non-halting one the Liouville number $\sum_k10^{-k!}$, irrational. So no algorithm decides normality or rationality of arbitrary programs, and [LS-33](../../phase83/Fields/README.md#25-step-5-exclusion-of-ln-2-and-computability) and [BA-330](../../../docs/barriers.md#ba-330) are the structural reflection of this.

**The field of all computable reals.** It contains $W_0$ for every computable partition, so the polynomial $x-W_0$ over this field is nonconstant but vanishes at the point $W_0$, and (T2) cannot hold with coefficients in such a field (BA-325, BA-330). It also contains the Liouville number $\sum_k10^{-k!}$, which has digits 0 and 1 only and is not normal in base 10. Therefore **no field containing all computable reals has all its irrational elements normal.** The field $E$ evades this because it is countable, effectively presented with decidable equality, and omits ℓ.

**M7 (Paper proof from LS-39 §6).** Any finite tuple of distinct paths is algebraically independent over $F$, so $\mathbb Q(s_\pi:\pi\in\{0,1\}^{\mathbb N})$ has transcendence degree $2^{\aleph_0}$ and every irrational element is absolutely normal (the argument of §2). Only countably many of its elements are computable, and its elements need not be. The countable subfields M3 and M4 are the ones with algorithmic presentations.

## 7. Fixed expressions and the transfer to A

### 7.1 Interval lemma with outward rounding

**Setup.** Fix a defined expression $e$ and a guard $c\ge1$ (the checker uses $c=3$). An oracle $\mathrm{orc}(i,p)$ returns dyadic endpoints enclosing $W_i$ with width $\le2^{-p}$. At precision $p$, round the enclosure of every leaf, rational constant, product and reciprocal outward to multiples of $2^{-(p+c)}$. Sums, differences and negations of such numbers are exact. Phase 1 doubles $p$ from 4 until every divisor's enclosure excludes 0. This gives the preliminary precision $p^*$, and the enclosure $I_a(p^*)$ of every node $a$ is stored. Phase 2 evaluates at the final precision $p\ge p^*$ and **intersects each node's new enclosure with its stored $I_a(p^*)$**. All enclosures contain the true value of their node, so no intersection is empty. Each new enclosure lies inside the preliminary enclosure. Successive refinements need not be nested. The final evaluation uses one oracle call per leaf occurrence. Intersecting with every earlier precision individually would add a factor.

**Lemma 7.1 (Paper proof, Finite certificate).** Put $r=2^{1-c}$. Let $M_a=\max|I_a(p^*)|$ and, for a divisor $b$, $\delta_b=\operatorname{dist}(0,I_b(p^*))>0$. Define $\Lambda$ on the tree by:

* leaf: $\Lambda=1+r$; rational constant: $\Lambda=r$; sum, difference, negation: $\Lambda_a+\Lambda_b$ (no rounding, so no $r$);
* product: $\Lambda=M_a\Lambda_b+M_b\Lambda_a+\Lambda_a\Lambda_b+r$;
* quotient $a/b$: first the reciprocal, with $\Lambda_{\rm inv}=\Lambda_b/\delta_b^2+r$ and modulus bound $M_{\rm inv}=\max|I_{\rm inv}(p^*)|$, then the product of $a$ with it.

Then for **every** $p\ge p^*$ every node's enclosure has width at most $\Lambda_a\cdot2^{-p}$.

*Proof.* Induct on the tree. Intersection with the stored enclosures keeps every modulus below $M_a$ and every divisor at distance at least $\delta_b$ from 0, for all $p\ge p^*$, and never increases a width. Widths obey $w(A\pm B)=w_A+w_B$, $w(AB)\le M_Aw_B+M_Bw_A+w_Aw_B$ and $w(1/B)\le w_B/\delta^2$. Rounding outward to multiples of $2^{-(p+c)}$ adds at most $2\cdot2^{-(p+c)}=r\,2^{-p}$. Use $2^{-p}\le1$ for the quadratic term. $\square$

**Algorithm.** Find $p^*$ and $\Lambda$ as above. For a requested $n$ use $p=\max(p^*,\,n+\operatorname{bitlength}\lfloor\Lambda\rfloor)$. Then $\Lambda<2^{\operatorname{bitlength}\lfloor\Lambda\rfloor}$ and the final width is below $2^{-n}$.

**Bit sizes and oracle calls.** After rounding, every stored endpoint is a multiple of $2^{-(p+c)}$ of modulus at most $\max_aM_a$, so it has at most $p+c+\lceil\log_2(\max_aM_a+1)\rceil+1$ bits. For the fixed tree this is $O_e(p+1)$. The corresponding statement without rounding is only true for a **fixed** tree, since exact products add bit lengths. A size-uniform $O(|e|p)$ bound does not follow when exponents are binary numerals: the tree `(pow 2 2^k)` forces an exact integer of $2^k+1$ bits. The final evaluation calls the oracle once for each leaf occurrence, the doubling phase $O(\log p^*)$ times per leaf. The bit cost is (number of leaves)$\cdot T_{\rm leaf}(p+O_e(1))$ plus (number of nodes) times the cost of arithmetic on $O_e(p+1)$-bit numbers, where $T_{\rm leaf}(p)$ is the time to enclose one $W_i$ to $2^{-p}$.

**What depends on $e$.** $p^*$, $M_a$, $\delta_b$ and $\Lambda$ depend on $e$ through the size of the real divisors. The checker (§10) runs the algorithm on four *synthetic* oracles (not the $W_i$): surds with enclosures from integer square roots, and an explicit dyadic near-collision. V01 has $p^*=4$, $\log_2\Lambda<3$. V02, the expression $1/(\sqrt2-q)$ with $q=\lfloor2^{60}\sqrt2\rfloor/2^{60}$, has size 5, $p^*=64$ and $\log_2\Lambda<124$. V03 (size 11) has $p^*=4$, $\log_2\Lambda<9$. V04, with the non-dyadic constant 1/3, a fourth power and a reciprocal, has $p^*=4$, $\log_2\Lambda<5$. At requested precisions 20, 100 and 300 bits every enclosure has width at most $2^{-n}$, the final endpoints lie on the grid $2^{-(p+3)}$ and every stored endpoint has at most the stated number of bits, and each enclosure meets the **exact reference enclosure** obtained with unrounded interval arithmetic at 1200 bits (width below $2^{-1000}$). The width bound $\Lambda2^{-p}$ was also checked at $p^*$, $p^*+7$, $p^*+50$, $p^*+200$. This is a finite certificate for these four trees and shows the dependence on $e$, nothing more.

No useful explicit estimate of $p^*_e$ or $\Lambda_e$ in terms of the encoded length is stated here. A computable one exists: for each length $s$ enumerate the finitely many strings of that length, keep those that pass the grammar and the symbolic domain tests, and maximize the terminating preliminary searches on them. The resulting function of $s$ is computable, with no claim about its growth, and it is not a polynomial bound.

### 7.2 Output size: no polynomial evaluation in the encoding length

**Proposition 7.2 (Paper proof).** For the LS-39 partition, and for any partition whose label $i$ first occurs in the first block of stage $12(i+1)$ (A: stage $(3(i+1))^3$), the integer part of $1/W_i$ exceeds $2^{3N/2}$ with $N=3^{12(i+1)}$ (A: $N=3^{(3(i+1))^3}$). Hence any procedure that outputs an approximation to $1/W_i$ with absolute error below 1 writes more than $3N/2-1$ bits, while the expression `(/ 1 w_i)` has size 3 and encoding length $O(\log i)$. The output length alone is doubly exponential in the encoding length. **No algorithm for these partitions that writes an explicit binary approximation of arbitrary expressions runs in time polynomial in the encoding length of the expression**, even if every $W_i$ is available in polynomial time in the precision. This is independent of A's complexity claim. It is a statement about explicit output and gives no lower bound on returning a decision tag (§3) or on the preliminary phase.

### 7.3 Digit extraction

**Proposition 7.3 (Paper proof from (T3)).** Let $e$ be a fixed expression whose output is `ABSOLUTELY_NORMAL` (an irrational normal value from the proven class), and $b\ge2$ fixed. There are $n_0=n_0(e,b)$ and a constant $c$ such that for $n\ge n_0$ the first $n$ base-$b$ digits of the fractional part of $x$ are determined by any enclosure of $x$ with width strictly below $b^{-2n}$, which is available at precision $\lceil2n\log_2b\rceil+c$.

*Proof.* Take $\epsilon=1/12$ and, by (T3), $n_0$ such that for all $M\ge n_0$ the frequency of each digit among the first $M$ digits is within $\epsilon$ of $1/b$. Suppose digits $n+1,\dots,2n$ all equal $g$. Then $\mathrm{count}_g(2n)-\mathrm{count}_g(n)=n$, but (T3) bounds the left side by $2n(1/b+\epsilon)-n(1/b-\epsilon)=n/b+3n\epsilon\le n/2+n/4<n$, a contradiction. So neither the all-zero run nor the all-$(b-1)$ run occurs in positions $n+1,\dots,2n$. Hence $x$ is at distance at least $b^{-2n}$ from every multiple $k/b^n$, and a closed enclosure of width $<b^{-2n}$ containing $x$ lies strictly inside one cell, whose base-$b$ expansion gives the digits. $\square$

The cutoff $n_0$ is computable for fixed $e$ and $b$: by the review's reduction, one finds by interval search strict denominator and directional-derivative witnesses for the fixed symbolic input and then applies the proved modulus of (T3). I rely on that reduction and do not reprove the stratum data. A sufficient cutoff obtained from one proof is an **upper bound** on where extraction becomes valid. **No lower bound on the actual onset is claimed**, and in particular nothing here says that the true first valid position is large. Positions $n<n_0$ form a finite table. The proposition sharpens the caution in the [E packet](../../../docs/phase85-potentials.md#e-symbolic-field-and-effective-access) that polynomial approximation does not automatically give canonical digits, but only on this class:

* **Rational outputs** (`RATIONAL c`) use the exact branch: the digits are read from the periodic expansion of $c$ with the terminating convention. The theorem above is not used.
* **`OPEN_F` values** are outside the proved class. No digit-cost conclusion is made for them.
* The caution still stands for uniformity in $e$.

### 7.4 Transfer to A at `656bd6d7`

A is pinned at commit `656bd6d7bdcb6b89de8bfdbc3a992a292c14191e`, Efficient subtree `0e6daccedc16cec8a45d128a7d3714ace50dfd52`, with its [method review](../../../reviews/phase85/A-review.md), [complexity review](../../../reviews/phase85/A-complexity.md) and [independent reconstruction](../../../reviews/phase85/A-independent.md). The reviewed scope is the **zero-background** partition, and cross-model review is not independent human peer review.

**Inputs from A's note** (Paper proof there, not verified here):

* **(H1) Cost** (A §4). A's λ is a total algorithm with cold-start bit time $m^{7+o(1)}$ and space $m^{2+o(1)}$ in the numerical slot index $m$. Through slots $m=O(n)$ this gives $n^{7+o(1)}$ time and $n^{2+o(1)}$ space to enclose a fixed $W_i^A$ to $2^{-n}$, and, by the interval argument of §7.1, a fixed defined expression.
* **(H2) Independence and rational images** (A §7, with §§5–6). Unit-column coordinates are algebraically independent over $F$ and the rational-image implication holds, as (T1) and (T2) at $H=1$, $d=k$ with A's dimension cap eventually $\ge k$. A's default width eventually includes every fixed finite set of labels.
* **(H3) Frequency modulus** (A §§5–6). The Fourier conclusion is restored on A's own partition and the effective separated-stratum modulus of (T3) holds there. The square-potential proof derives its $2/r$ centered bound for its own test family and does not inherit it from LS-39.
* **(H4) Births.** Label $i\ge1$ first appears in the first block of stage $(3(i+1))^3$, with $w_r=1$ for $r<216$ and $\lambda(1)=0$ (checker §7).

**Corollary 7.4 (Paper proof, relying on H1–H4).** Replace λ by A's labelling $\lambda_A$ and put $E^{A}=\mathbb Q(W_0^A,W_1^A,\dots)$.

1. *Field and decision.* Lemmas 2.1–2.2, Theorems 2.3, 3.1, 4.1 and 4.2 hold verbatim for $E^A$, with the same procedure. Only (T1), (T2) at unit columns, Hermite–Lindemann and the Lean reductions were used.
2. *Fixed expressions.* For each fixed defined expression $e$ there are constants $p^*_e$, $\Lambda_e$ and a deterministic algorithm computing an enclosure of width $2^{-n}$ in bit time $n^{7+o(1)}$ and space $n^{2+o(1)}$. The constants come from the preliminary phase, a finite number of evaluations independent of $n$.
3. *Digits, restricted to the proved class.* For fixed $e$ whose output is `ABSOLUTELY_NORMAL` and fixed $b$, the first $n$ base-$b$ digits for $n\ge n_0(e,b)$ cost $\big(2n\log_2b+O(1)\big)^{7+o(1)}$ by Proposition 7.3 applied to (2). A `RATIONAL c` output is read exactly. An `OPEN_F` output has no digit-cost conclusion.

*Proof.* (1) is the same proof, since H2 supplies exactly the hypotheses used. (2) By Lemma 7.1 the cost is the leaf cost at precision $p=n+O_e(1)$ for each of the leaves, plus polynomial arithmetic on $O_e(p+1)$-bit numbers, and (H1) gives $n^{7+o(1)}$ for each leaf. (3) is Proposition 7.3 with the cost of (2) at precision $\lceil2n\log_2b\rceil+c$. $\square$

**What fails if A fails.** (1) and the decision procedure survive unchanged on LS-39 (§§2–5), at exponential evaluation cost. (2) and (3) are then only the exponential upper bounds of §5.

**What A would not give.** Proposition 7.2 holds for A as well: no polynomial in the encoding length for explicit output. The constants $O_e(1)$ and $n_0(e,b)$ have no useful explicit bound in $|e|$. A polynomial label algorithm does not speed up the decision (§3), which never evaluates anything.

### 7.5 Scale

Under A the first positive label is $1$, born at stage 216, i.e. $N_1=3^{216}$, a number with 104 digits (leading 1143381127), so $3N_1/2$ has 104 digits (leading 1715071690). $W_2^A$ has $N=3^{729}$, 348 digits (checker §7). $W_0^A$ is already positive by slot 1. By the argument of §5, $0<W_i^A<2^{-3N_1/2}$ for all $i\ge1$ and $0<\ell-W_0^A<2^{-3N_1/2}$. So at every absolute precision below $3N_1/2$ bits the first positive-label sums are within the error of 0 and $W_0^A$ is within the error of $\ln2$, and the algorithm may output trivial enclosures there. The polynomial-time statement is about asymptotics far beyond any such precision. This is the same limitation as for LS-39 in §5, and it concerns absolute error, not digit agreement.

## 8. Comparison and priority

No priority claim is made. Comparisons are carried from the earlier notes, whose primary-text checks are recorded there and were not reopened here.

* **Same dichotomy, different object.** [LS-33](../../../docs/results.md#ls-33) proves A1(a)–(e) for a probabilistic partition and an uncountable path field $K_0$, with no computability. $E$ is its deterministic, countable, effectively presented analogue over $\mathbb Q(\ell)$, with a decision procedure, exact undecidability boundaries and the conditional cost corollary. LS-33(5) and BA-330 exclude the field of all computable reals, and §6 gives the elementary reason. The ambient existence of fields of this kind may follow from classical perfect-set theorems ([Phase 83 priority note](../../phase83/Priority/README.md)).
* **Single computable absolutely normal numbers.** Becher–Heiber–Slaman, *A polynomial-time algorithm for computing absolutely normal numbers*, Inf. Comput. 232 (2013), and Lutz–Mayordomo, *Computing absolutely normal numbers in nearly linear time*, give one number with digits in polynomial or nearly linear time; see the [Phase 82 priority note](../../phase82/Priority/README.md). They are not fields, are not expressed through one fixed series and do not concern decision problems. $E$ contains infinitely many independent computable absolutely normal numbers, but the cost and onset here are far worse.
* **Closure properties.** Classical results of Wall type say that normality is preserved by nonzero rational multiples and rational translates (not reopened here). $E$ is closed under all field operations, with the exceptions decided by §3, and J05 shows that two normal elements can have a rational sum.

## 9. Strongest objection, gaps and the next step

* **Objection.** All of E1–E6 follows from LS-39 plus formal algebra; the new content is the exact decision boundary, the finite-tuple criteria on a **computable** field and the transfer to A. If LS-39 §6 (T1) fails the whole note falls, since LS-39 has a paper proof and no Lean proof of its probabilistic estimates. The independent audit of LS-39 is recorded in [reviews/phase84/A-review.md](../../../reviews/phase84/A-review.md).
* **Gaps.** (i) E7 uses A's paper proofs at the pin. They are cross-model reviewed, not human reviewed, and the [cube-root transfer](../Formal/Deterministic.md) assumes `PrefixSmall` for every nonzero frequency on the true uncentered retained projections. The older transfer requires LS-39 widths. (ii) The decision procedure's worst-case cost is exponential by expansion, with bit lengths charged; no polynomial claim is made. (iii) $p^*_e$, $\Lambda_e$ and $n_0(e,b)$ are computable from $e$ and $b$ but come with no useful explicit estimate. (iv) Lean verifies the stated algebraic reductions and generic Fourier implication. The cancellation, nonlinear descent, symbolic algorithms and cost remain paper arguments. (v) Champernowne's theorem, the Weyl and Wall criteria and Hermite–Lindemann are quoted from the standard literature, with locators not reopened in this run. (vi) The residual case of Theorem 4.2(4) contains the normality of ℓ and is not addressed.
* **First open step.** Obtain an explicit, useful lower bound for $|Q(W_{i_1},\dots,W_{i_k})|$ in terms of the degree, height and the labels. That would turn $p_e^*$ from a computable but unestimated constant into an explicit function of $e$. It is an irrationality-measure type problem for these numbers, and LS-39 gives none.

## 10. Replay

The checker uses exact integer and `Fraction` arithmetic only: **no floats** (the schedule's cube root is an integer bisection), **no Decimal references** (the interval fixtures are compared with exact reference enclosures from unrounded interval arithmetic at 1200 bits, and the two small-integer checks of §7 are exact), and no `assert`. It reconfigures standard output to LF, so on every host the redirected output is byte for byte `expected_output.txt` with no line-ending normalization. The reader validates the grammar of §0 and is a fixture parser.

After the [independent recheck](../../../reviews/phase85/E-recheck-1.md), Hail replayed the corrected checker in both modes with **171 checks and zero failures**. The outputs match the expected 15,753 LF bytes with SHA-256 `4d5eafebe50e73f4ba7392e5246e26af7c14af42471f878ae611bb51903e5a65`. The checker SHA-256 is `ccab4efb1591a985ab32d919099cad9d8bd2659d4bab321effe94b1b4b683156`. The input SHA-256 is `1dee288090eb43eb63d4d0398281e7baffd5eb9d5d0c696656898bec05bc4daf`.

```sh
python3 -I -B checker.py >plain & a=$!
python3 -I -B -O checker.py >opt & b=$!
wait "$a" && wait "$b" && cmp plain opt && cmp plain expected_output.txt
sha256sum plain opt
```

These are finite computations: they check the grammar, the polynomial engine, the fixtures, the rank and lattice computations, the schedules, and interval evaluation on synthetic oracles. They do **not** exercise the real $W_i$, whose first positive-label sum is below $2^{-4\cdot10^{11}}$. A fresh review should replay the exact blobs of the revised commit independently.

**Proposed ledger row** (for Package H and the coordinator, not edited here). *E · Field/ — Decision of normality on the computable field $E=\mathbb Q(W_0,W_1,\dots)$, joint normality of tuples including the residual all-rows case in $E_F$, and transfer to A at `656bd6d7`. Strongest prior: LS-33, LS-39 §6, BA-330. Change: expression-level decision procedure with exact `UNDEFINED/RATIONAL/ABSOLUTELY_NORMAL/OPEN_F` output (OPEN_F unclassified), finite-tuple rank criterion and the row-lattice criterion in $E_F$, undecidability on program presentations with explicit conventions, interval lemma with outward rounding, and the A transfer restricted to the proved class. Evidence: Lean-supported paper proof for E1 and E3, Paper proof for E2 and E3′–E8, Finite certificate. Source: this note at its commit. Objection: depends on LS-39 and, for E7, on A's reviewed paper proofs. Formal: algebraic reductions already in `Phase83FieldReduction`. Next: an explicit separation bound for $|Q(W)|$.*

Prepared with AI assistance from base `53326d5876bd9176250d42a14290f761e3d250c9`, revised at `dea56c65` after [the independent review](../../../reviews/phase85/E-review.md). Cross-model review is not independent human peer review.
