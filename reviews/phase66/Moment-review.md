# Phase 66 Q, Theorem 1.1 — moment review

**Verdict on the submitted proof: incomplete, with a missing one-eligible case in the pointwise estimate.** The corrected proof and the proposed lower-tail moment bound certify
\[
 \liminf_{n\to\infty}\frac{W_*(n)}{n^{1/3}}>1.984480
\]
for \(\sqrt 2\), where \(W_*(n)\) counts nonzero balanced ternary digits in positions \(1,\ldots,n\), using nearest-integer rounding at each cut. If ordinary ternary \(1\) occurs only finitely often, each of the \(02\) and \(20\) switch counts has lower limit after division by \(n^{1/3}\) strictly above \(0.992240\). The analytic deduction is **Paper proof**, the rational comparisons are a **Finite certificate**, and the switch conclusion is **Conditional**. Taking the suggested \(r=16/25=0.64\) gives \(1.984442\) and \(0.992221\). Taking \(r=83/125=0.664\) gives the bounds above.

## Phase 65 inputs and the weighted limit

The dependency is Phase 65 Q2 (11) → Q–H §1 (2)–(7) → corrected cyclic weighted estimate → lower-tail moment bound and rational certificate. For the switch claim, also use Q2 (5) and its norm recurrence.

Write \(u_i=|w_i|\) for the balanced-digit weights, including \(u_0=1\), and \(W(n)=W_*(n)+1\). Put \(\ell=\liminf W(n)/n^{1/3}\). For \(\ell=\infty\) the support conclusion is immediate. On a realizing subsequence with finite \(\ell\), Q–H takes a weak limit \(\nu\) of \(\nu_n=n^{-1/3}\sum_{i=0}^n u_i\delta_{i/n}\), so \(\nu([0,1])=\ell\) and \(\mu_n=\nu_n^{\otimes3}\) tends weakly to \(\mu=\nu^{\otimes3}\). The finite measure \(\Lambda_n\le\mu_n\) selects the ordered triples \((i,j,h)\) with \(1\le j+h\le2i\) and \(k=i+\lfloor(j+h-1)/2\rfloor<n\). Those conditions recover exactly the triples in Q2's \(L([0,n))\), with all three indices at most \(k+1\le n\). For \(F(x,y,z)=x+(y+z)/2\), the displacement \(F(i/n,j/n,h/n)-k/n\) is \(1/(2n)\) or \(1/n\).

On each integer window \([a,b)\subseteq[0,n)\) the selected mass at the \(k/n\) cuts is at least \((4(b-a)-2W(n)^2-(W(n)+2)^2)/n\) by Q2 (11) and \(R([a,b))\le W(n)^2\). The error tends to zero uniformly along the subsequence. Lower step approximation of a continuous nonnegative test function and the uniform displacement bound give \(F_*\Lambda\ge4\,dt|_{[0,1]}\) for a weak limit \(\Lambda\) of \(\Lambda_n\). The finite supports lie in the closed region \(2x\ge y+z,\ F\le1\). For \(0<t<s\le1\), the closed interval \([0,t]\) and the definition of \(\ell\) give \(\nu([0,t])\ge\ell t^{1/3}\). Letting \(t\uparrow s\) gives \(\nu([0,s))\ge\ell s^{1/3}\), with the open upper endpoint needed below.

Let \(D=\{x>2\max(y,z)\}\), \(p=2/3\), \(a=2^{-p}\), and \(M=\int x^p\,d\nu(x)\). There are at most two eligible distinguished slots off the full diagonal and only one on each of the three disjoint rotated copies of \(D\). The finite diagonal has mass \(W(n)/n=o(1)\), since \(u_i^3=u_i\). Cyclic averaging followed by the open-set weak-limit inequality gives \(\Lambda([0,1]^3)\le(2/3)\ell^3-\mu(D)\). The interval domination and the lower tail give
\[
 4\le \frac23\ell^3-\mu(D)\le\frac23\ell^3-a\ell^2 M. \tag{1}
\]
Indeed \(\mu(D)=\int\nu([0,x/2))^2\,d\nu(x)\). In particular \(\ell>0\). These inputs match Q–H §1, including the normalization and the direction of the open-set bound.

## Corrections to the cyclic estimate

Sort the coordinates as \(x_1\ge x_2\ge x_3\), and work off the full diagonal. Count eligible **slots**, including both slots in a tie of the top two. The largest is always eligible, the smallest is never eligible, and the middle is eligible exactly when \(2x_2\ge x_1+x_3\).

- In Q.md line 76, use \(2x_2<x_1+x_3\) for the one-eligible case. The condition \(x_1>2x_2\) selects the subregion receiving the sector subtraction. The triple \((3/4,1/2,3/8)\) illustrates the omitted case. The displayed subadditivity bound in the draft applies to every one-eligible triple.
- In Q.md line 82, the correct comparison for \(C_*=(5^p+4^p)/(4^p+2^p)>(3/2)^p\) is \(25^{1/3}+16^{1/3}>36^{1/3}+9^{1/3}\). Equivalently, \(5^p-3^p>6^p-4^p\), because \(t\mapsto(t+2)^p-t^p\) strictly decreases for \(t>0\).
- In Q.md line 80, the strict comparison of the terms proportional to \(t^p\) applies for \(t>0\). At \(t=0\) these terms vanish.

For two eligible slots, put \(s=x_1+x_2\), \(v=x_1/s\), \(t=x_3/s\), \(A=(1+v)/2\), \(B=(2-v)/2\). Then \(1/2\le v\le(2-t)/3\le2/3\), \(0\le t\le1/2\), and \(A\ge B\ge2/3\). Concavity bounds the increment from adding \(t/2\) to \(A\) and \(B\) by \((2/3)(3/4)^{1/3}t^p\le C_*t^p\). For \(h(v)=C_*(v^p+(1-v)^p)-A^p-B^p\),
\[
 h''(v)=-\frac{2}{9}\left[C_*\big(v^{-4/3}+(1-v)^{-4/3}\big)-\frac14\big(A^{-4/3}+B^{-4/3}\big)\right]<0 .
\]
The sign uses \(0<v<A\), \(0<1-v<B\), and \(C_*>1\). At \(v=2/3\) the function is zero by definition, and at \(v=1/2\) it is positive by the corrected comparison. This proves the two-slot bound. The triple \((2/3,1/3,0)\) attains \(C_*\), with \(F\le1\) on both eligible rotations.

The sum of \(F^p\) over the eligible rotations is therefore at most \(C_*(x^p+y^p+z^p)\), with a saving of \((C_*-1)(x^p+y^p+z^p)\) on each rotated copy of \(D\). Average over the finite cube with \(\mu_n\), retaining just the high coordinate in each saving. The diagonal costs \(O(W(n)/n)\). Cyclic invariance gives three equal savings, canceling the factor \(1/3\), while \(\int(x^p+y^p+z^p)\,d\mu_n/3\) tends to \(\ell^2 M\). The function \(x^p\mathbf 1_D\) is nonnegative and lower semicontinuous. Passing to the limit and using domination under \(F\) gives
\[
 \frac{12}{5}\le \int F^p\,d\Lambda
 \le C_*\ell^2M-(C_*-1)\int_D x^p\,d\mu . \tag{2}
\]
The finite diagonal argument handles atoms in the limit.

## Lower-tail second moment

Let \(X\) have distribution \(\nu/\ell\), and put \(Z=X^{2/3}\), \(m=\mathbb E Z=M/\ell\). Fubini on the open sector and the lower tail give
\[
 \int_D x^p\,d\mu=\int x^p\nu([0,x/2))^2\,d\nu(x)
 \ge a\ell^3\mathbb E Z^2.
\]
For \(0<t\le1\), the lower tail becomes \(\Pr(Z<t)\ge\sqrt t\). For every \(0\le r\le1\), layer cake applies even with atoms and gives
\[
 \mathbb E[(r^2-Z)_+^2]
 =\int_0^{r^2}2(r^2-t)\Pr(Z<t)\,dt
 \ge \int_0^{r^2}2(r^2-t)\sqrt t\,dt=\frac{8r^5}{15}.
\]
Since \((Z-r^2)^2\ge(r^2-Z)_+^2\), we have \(\mathbb E Z^2\ge L_r(m)=2r^2m-r^4+8r^5/15\). This is sharp for the lower-tail constraint alone at mean \(m=r^2-2r^3/3\), realized by \(Z=\min(U^2,r^2)\) for \(U\) uniform on \([0,1]\). That identity also explains the choice of \(r\) near \(0.664\) when the mean cap is about \(0.245799\).

## Exact rational certificate

Suppose \(0<\ell\le e\). Equation (1) gives \(0\le m\le m_{\max}=(2/3-4/e^3)/a_{\rm lo}\), where \(0<a_{\rm lo}<a\). Choose \(1<C_{\rm lo}<C_*<C_{\rm hi}\) and let \(d=(C_{\rm lo}-1)a_{\rm lo}\). In (2) first use \(\mathbb E Z^2\ge\max(0,L_r(m))\), so replacing the negative term's coefficient by its rational lower bound is valid even at small \(m\). The resulting upper bound is \(\ell^3H(m)\), where
\[
 H(m)=C_{\rm hi}m-d\max(0,L_r(m)).
\]
Its slopes are \(C_{\rm hi}\) and \(C_{\rm hi}-2dr^2\), both positive in the certificate. As \(H(0)=0\), \(0\le\ell^3H(m)\le e^3H(m_{\max})\). The latter is strictly below \(12/5\) for both choices.

| \(r\) | \(e\) | Rational upper bound on \(e^3H(m_{\max})\) |
|---|---|---|
| \(16/25\) | \(1984442/10^6\) | \(2399986/10^6\) |
| \(83/125\) | \(1984480/10^6\) | \(2399999/10^6\) |

Replay the following Python program using exact fractions.

~~~python
from fractions import Fraction as Q

def require(condition, message):
    if not condition:
        raise ArithmeticError(message)

scale = 10**9
roots = {4: 1587401051, 16: 2519842099, 25: 2924017738}
for n, b in roots.items():
    require(b**3 < n * scale**3 < (b + 1)**3, f"cube root of {n}")

b4, b16, b25 = (roots[n] for n in (4, 16, 25))
a_lo = Q(scale, b4 + 1)
c_lo = Q(b25 + b16, b16 + b4 + 2)
c_hi = Q(b25 + b16 + 2, b16 + b4)
require(0 < a_lo and 1 < c_lo < c_hi, "coefficient signs")
d = (c_lo - 1) * a_lo

for r, e, upper in (
    (Q(16, 25), Q(1984442, 10**6), Q(2399986, 10**6)),
    (Q(83, 125), Q(1984480, 10**6), Q(2399999, 10**6)),
):
    require(0 <= r <= 1 and e > 0, "parameters")
    m_cap = (Q(2, 3) - 4 / e**3) / a_lo
    require(m_cap > 0 and c_hi - 2 * d * r**2 > 0, "cap and slopes")
    lower_second = 2 * r**2 * m_cap - r**4 + Q(8, 15) * r**5
    h_cap = c_hi * m_cap - d * max(0, lower_second)
    require(0 < e**3 * h_cap < upper < Q(12, 5), f"strict bound at {e}")

print("Both exact moment certificates passed.")
~~~

The embedded certificate passed on Hail with Python 3 in both isolated modes, with and without optimization.

## Switch counts and review scope

On an eventual outer tail, Q2 (5) gives \(w_i=(d_{i+1}-d_i)/2\). The two switch orientations alternate, so each count is \(W_*(n)/2+O(1)\), including the possible one-position endpoint shift. At a positive cut \(j\), \(F_j\) and \(G_j\) are congruent to \(-P_j^2\) and \((P_j+1)^2\) modulo \(3\), respectively. A \(0\) multiplies \(F\) by \(9\), and a \(2\) multiplies \(G\) by \(9\). Thus a \(20\) ending at \(j\) has \(v_3(F_j)=2\), and a \(02\) ending there has \(v_3(G_j)=2\). Eventual omission remains **Open**.

| Obligation | Finding |
|---|---|
| Interval counting, lower tail, and mass bound | Passed against Phase 65 Q–H §1 (2)–(7) and Q2 §4 (11). |
| One-eligible case and endpoint comparison | Failed as written. The local replacements above suffice. |
| Weighted passage to the limit and conditional switches | Passed with the finite cyclic average and Q2's tail identities. |
| Lower-tail moment and strict numerical contradiction | Passed analytically and by the rational replay. |

The smallest missing step in the submitted proof is the bound for the omitted one-eligible region, together with the incorrect endpoint comparison in the two-slot argument. The corrected argument yields the stronger constant above. The audit covers Theorem 1.1. Audited Q.md SHA-256 is B5C13F5FC2B5DCC42B858A16A52CFD7C335B4C38AC36DC579BA6E88776212969. Phase 65 references are notes/phase65/w2-ex-qh-sol.md and notes/phase65/w1-q2-ternary-quad-astra.md at 3d6cdd17fec4052534dc342a7fe4e061d44367da. This is a separate agent's internal review. Cross-model review is not independent human peer review.
