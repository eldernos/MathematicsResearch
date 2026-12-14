# An Eisenstein relation after a polynomial change of variable

**Paper proof.** This is the corrected version of the general algebraic transfer. It does not require coefficients of a nonlinear substitution to stay bounded.

Let $X(z)$ have bounded integer coefficients and $X(1/b)=x$. Suppose that $P(x)$ is a zero of a monic integer polynomial of degree $e\ge2$ Eisenstein at a prime $p\nmid b$. Thus every nonleading coefficient is a multiple of $p$ and the constant term is not divisible by $p^2$. Let $m=\deg P\ge1$ and $P=\widetilde P/(p^r M)$ with $\widetilde P\in\mathbb Z[t]$, $r\ge0$, $M$ an integer prime to $p$. Let $q$ be the least power of $p$ at least $e$. Put $s=1+\#\{0\le i\le N:X_i\ne0\}$.

Then, with constants depending on the fixed data and the coefficient bound,
$$
 N+1\ll s^{\,m[e+(r+1)(q-1)]}. \tag{1}
$$
This strengthens the more expensive iteration in the preliminary generalization. It uses the support-preserving idea in [the quadratic lift](Inert.md).

## An initial bound using the original series

Put $Z=\widetilde P(X)$ and let $f$ be the original Eisenstein polynomial rescaled to have root $MP(x)$, by multiplying its coefficient of degree $i$ by $M^{e-i}$. This preserves the Eisenstein conditions. Put $F_j(t)=p^{je}f(t/p^j)$. The numerator $F_r(Z)$ is a polynomial of degree at most $me$ in $X$, vanishing at $z=1/b$. Its coefficient mass through $N+l$ is $O((s+l)^{me})$, by the convolution triangle inequality applied to the *original* bounded coefficients. The number of occupied indices of $Z$ through $N$ is $O(s^m)$, since every such index is a sum of at most $m$ supported indices of $X$ (allow the empty sum).

Define $U=F_r(Z)/(1-bz)$ in integer formal series. The vanishing of the numerator at $1/b$ gives
$$
|U_N|\le\sum_{l\ge1}b^{-l}|[z^{N+l}]F_r(Z)|\ll s^{me}.
$$
Sum $b|U_{j-1}|\le|U_j|+|[z^j]F_r(Z)|$ over $1\le j\le N$. The count of nonzero carries through $N$ is $O(s^{me})$. Bounded coefficients for $Z$ itself would be false in general, for example when squaring a series of ones.

## Descent

Rescale $z$ to $z/b$ modulo $p^{er+2}$ and put $d=1-z$. At stage $j$ use modulus $p^{ej+2}$ and relation $F_j(A)=dV$, starting with the rescaled $Z,U$. Write $S=O(s^m)$ for a common upper bound, at least one, on the number of occupied indices of $A$ in the available prefix. Write $u$ for the corresponding count for $V$.

Lift $A/d\bmod p$ coefficientwise to $H$ with entries $0,\ldots,p-1$. Then $dH$ is supported on the support of $A$ and $B=A-dH$ is divisible by $p$. In characteristic $p$,
$$
A^{q-e}V=(1+z+\cdots+z^{q-1})H(z^q).
$$
Thus on changing prefix length from $T$ to $\lfloor T/q\rfloor$, the support of $H$ has size at most $S^{q-e}u/q$. The difference of powers gives a polynomial $G$ of degree at most $e-1$ in $A,B$ with
$$
F_j(A)-F_j(B)=dHG,\qquad F_j(B)=d(V-HG).
$$
Both $A$ and $B$ are supported on the previous support of $A$. Consequently $G$ has support size $O_e(S^{e-1})$ on the retained prefix.

If $j>0$, all terms of $F_j(B)$ are divisible by $p^e$. Since $d$ is a unit, replace $A$ by $B/p$, $V$ by $(V-HG)/p^e$ and $j$ by $j-1$. Use zero integer representatives of zero classes. The relation is preserved, the support of $A$ does not grow, and $u$ increases by a factor at most $O_e(S^{q-1})$. At $j=0$, $f(B)\equiv f(0)\not\equiv0\bmod p^2$. Thus $V-HG$ has a nonzero coefficient at every remaining index, costing at most $O_e(S^{q-1}u)$ positions. With $r+1$ shortenings and $r$ fixed this proves (1), including bounded initial lengths.

## Digits, ordinary changes and finite-state errors

For changes use the digit-difference expansion of $(b-1)x$ and replace $P(t)$ by $P(t/(b-1))$, so $r$ may be replaced by $r+m v_p(b-1)$. For a fixed machine let $L$ be the least common multiple of the autonomous cycle lengths. The expansion of $(b^L-1)x$ has fractional coefficients $d_{j+L}-d_j$. If the machine makes no errors from $j-S_0+1$ through $j+L$ for a machine with $S_0$ states, the state at $j-1$ is already on a cycle and $d_j=d_{j+L}$. Each error is charged at most $S_0+L$ times. Replacing $r$ by $r+m v_p(b^L-1)$ gives a power lower bound for mistakes for every fixed machine. This version does not assert uniform constants for growing machines. For the uniform quadratic result see [State-cost](../B/State-cost.md).

Here are direct examples, with $T_b$ the number of adjacent changes in the first $N$ fractional digits.

| Target | Polynomial transformation and prime | Consequence |
|---|---|---|
| $\sqrt[3]2$ in binary | $P(t)=t-2$, $f(y)=y^3+6y^2+12y+6$, $p=3$ | $T_2\gg N^{1/5}$ |
| $\sqrt[3]2$ in decimal | Same transformation, $v_3(9)=2$ | $T_{10}\gg N^{1/9}$ |
| $\sqrt[3]2$ in ternary | Identity, $p=2$, $q=4$, $v_2(2)=1$ | $T_3\gg N^{1/9}$ and balanced support $\gg N^{1/6}$ |
| $\sqrt2+\sqrt3$ in binary | $P(t)=t^2-5$, $P(x)^2=24$, $p=3$ | $T_2\gg N^{1/8}$ |
| $\sqrt2+\sqrt3$ in ternary | $P(t)=(t^2-5)/2$, $P(x)^2=6$, $p=2$, $r=1$ | $T_3\gg N^{1/12}$ |
| $\sqrt3$ in any odd base | $P(t)=t+1$, $f(y)=y^2-2y-2$, $p=2$ | Signed support $\gg N^{1/3}$ |

The exponent on the right is a lower bound, with no optimality assertion. The prime must be a unit in the radix. For instance the two prime choices for the cube root together do not cover radix 6. No recurrence conclusion about a particular trit is implied. The Gemini extension supplied the degree-$e$ Frobenius argument and the examples. The coordinator replaced the bounded-composition step and the exponent iteration. See [the audit](../Reviews/Algebraic.md).
