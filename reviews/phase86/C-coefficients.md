# Phase 86 · C · Independent audit of the coefficient bound at ln 2

*Review target `97fb279d95f580856269c115cfb5b9875f09cdb3`. The supplied subtree at `890b004a6879e80ba8224e41dacbca3d5e2555c8` and the target both have `notes/phase86/Separation` tree `18827eb169460c0947d5c9a8863dcd98d130fcd8`. This is an AI mathematical review, not independent human peer review. Finite computations below certify only the stated finite controls. The evidence label remains **Paper proof**, not kernel-verified.*

Sources audited in full: [Log.md](../../notes/phase86/Separation/Log.md), with its call sites and parameter definitions in [README.md](../../notes/phase86/Separation/README.md), and the finite controls in [checker.py](../../notes/phase86/Separation/checker.py). The governing instructions were [AGENTS.md](../../AGENTS.md) and [dispatch §C and Execution and review](../../docs/phase86-dispatch.md).

## Verdict

**Accept. No mathematical error or missing degree/height hypothesis was found.** The Hermite argument gives a self-contained, explicit lower bound for every nonzero integer polynomial at $L=\ln2$, including actual degree below the declared cap, zero roots, repeated roots and nonreal roots. Its interface to the degree recursion is sound in both modes. No numerical enclosure or search at the value being separated is used.

Two optional editorial clarifications would make the proof easier to audit; neither changes a statement or constant:

1. In §2, make explicit the slightly stronger degree computation $\deg f\le(m+1)p-1\le n-1$. It immediately yields $\sum_{j=0}^{\deg f}j!\le n!$, which is the cleanest justification of $|F(0)|\le n!V^n$. The current text only displays $\deg f\le n$ before giving the bound.
2. The phrase “with an additional factor $s^j$” after saying that $f^{(j)}(x)/j!$ is an integer polynomial in $sx$ is redundant and potentially confusing. Writing $\Phi(y)$ for $f(x)$ as a polynomial in $y=sx$, one has $f^{(j)}(x)/j!=s^j\Phi^{(j)}(y)/j!$, and $\Phi^{(j)}(y)/j!$ already has integer coefficients. Either formulation proves the required symmetry and integrality.

## 1. Independent derivation and all parameters

Let $P$ have actual degree $k\ge1$, leading coefficient $s>0$ after an overall sign change, and maximum absolute coefficient at most $H$. Thus $1\le k\le D$, $1\le s\le H$. The case $D=0$ is a nonzero integer constant and has absolute value at least one.

| Parameter | Independent check |
| --- | --- |
| $R=D(H+1)$ | Cauchy's comparison gives $|\alpha_i|\le1+H$. Hence $|\gamma_S|\le k(1+H)\le R$ and $0<L<R$. |
| $m=2^D$ | There are $2^k\le m$ subsets and at most $m-1$ nonzero subset sums. |
| $V=(2HR)^{m+1}$ | Every factor $sx-s\gamma_S$ has coefficient one-norm and supremum on $|x|\le R$ at most $2HR$. The extra exponent margin also gives $|A(0)|\le V$. |
| $C=R3^{D+R}$ | The integration length is at most $R$, $\sum_S|c_S|=3^k\le3^D$, and $|e^{\gamma-x}|\le e^R\le3^R$. |
| $t=4CV^2$ | This is a positive integer chosen to make the factorial remainder less than $1/2$. |
| $p=1+2t|sA(0)c_0|$ | Both $A(0)$ and $c_0$ are nonzero integers, so $p$ is a positive odd integer and $\gcd(p,sA(0)c_0)=1$. Compositeness causes no problem. |
| $n=(m+1)(1+2tHV3^D)$ | Since $s|A(0)c_0|\le HV3^D$, one has $(m+1)p\le n$. More precisely $\deg f\le(m+1)p-1\le n-1$. |
| $\mathcal L$ | The factorial expression is a positive integer. The alternative exponent follows from $n!\le n^n$ and $\operatorname{bl}(u)\ge\log_2u$. |

### 1.1 The distinguished integer and the auxiliary polynomial

Expanding $\prod_i(2e^{-\alpha_i}-1)$ gives the stated $c_S$ and $\gamma_S=-\sum_{i\in S}\alpha_i$. Every nonempty subset has even $c_S$, while the empty subset has coefficient $(-1)^k$. Therefore $c_0$ is odd even when many subset sums collide at zero.

The numbers $s\alpha_i$ are all roots of the monic integer polynomial $s^{k-1}P(y/s)$. The full subset product is symmetric in these algebraic integers; its coefficients are rational by conjugation invariance and algebraic integers by the integral symmetric-polynomial theorem, hence integers. Removing the full zero power preserves integrality and leaves $A(0)\ne0$. No individual nonreal root is asserted to give an integer value.

For $r=\#\{\gamma_S\ne0\}\le m-1$,
$$\deg f=p-1+pr=(m+1)p-1-(m-1-r)p\le(m+1)p-1.$$
The coefficient one-norm and the disk supremum of $f$ are at most $(2HR)^{(m+1)p}=V^p$. Since $V^p\le V^n$ and $\deg f\le n-1$,
$$|F(0)|\le V^p\sum_{j=0}^{n-1}j!\le n!V^n.$$
This uses no size estimate for $P(L)$.

### 1.2 Congruence

For $j<p-1$, every listed derivative vanishes at every $\gamma_S$: the factor $(sx)^{p-1}$ does this at zero and $A(sx)^p$ does it at every nonzero $\gamma_S$. At order $p-1$, only zero contributes, giving $c_0s^{p-1}A(0)^p$ after division by $(p-1)!$.

For $j\ge p$, $f^{(j)}(x)/j!$ evaluated on the full weighted subset list is an integral symmetric polynomial in the $s\alpha_i$. Also $p\mid j!/(p-1)!$. Consequently $J$ is an integer and
$$J\equiv c_0s^{p-1}A(0)^p\pmod p.$$
The residue is coprime to $p$, so it is nonzero modulo $p$ even if $p$ is composite; therefore $|J|\ge1$. This is the full nonvanishing step, not a numerical heuristic.

### 1.3 Remainder and final rounding

The identity $F'-F=-f$ gives the displayed integral formula. Summing its absolute weighted errors yields
$$\left|\frac{\Pi F(0)}{(p-1)!}-J\right|\le\frac{CV^p}{(p-1)!}.$$
With $h=(p-1)/2=t|sA(0)c_0|\ge t$, the last $h$ factors of $(p-1)!$ give $(p-1)!\ge h^h\ge(4CV^2)^h$. Since $p=2h+1$, the error is at most $CV/(4C)^h$. Finally $C\ge1$, $h\ge4V^2$, and $4^h>2V$ imply that this is below $1/2$. Thus $|\Pi F(0)|\ge(p-1)!/2$.

For each root, integration of the derivative of $2e^{-x}$ on the segment from $L$ to $\alpha_i$ gives
$$|2e^{-\alpha_i}-1|\le2e^R|L-\alpha_i|\le3^{R+1}|L-\alpha_i|.$$
Here $2e^{-L}=1$ is essential. Multiplication yields $|\Pi|\le3^{(R+1)D}|P(L)|/s$. Writing $X=n!V^n3^{(R+1)D}$, the previous inequalities imply $|P(L)|\ge1/(2X)$. For every positive integer $Y$, $2^{\operatorname{bl}(Y)}\le2Y$; taking $Y=2X$ gives $2^{-\operatorname{bl}(2X)}\ge1/(4X)$, which is weaker than the proved lower bound. The displayed default therefore follows. The alternative exponent $E$ satisfies $2^E\ge4X$, so it is also sufficient.

## 2. Interface to the main recurrence

The call in README §3 uses the bound only for a nonzero integer polynomial in the formal variable $z$. The expanded polynomial degree cap and a coefficient-height upper bound are supplied; no approximate value of $L$ is needed.

* **Constant-on-the-chart case.** If $R(z,t)$ is independent of $t$ and nonzero, then $R(z,0)$ is that same nonzero polynomial. Its coefficient one-norm is at most $SA^D$, hence its height is also at most $SA^D$. Applying $\mathcal L(D,SA^D)$ is valid, including when its actual degree is smaller than $D$.
* **Mode zero.** With zero anchor and no $z$ in $P$, independence of $t$ reduces to a nonzero integer $P(0,0)$, so $E_c=0$ suffices. Rank zero is included.
* **Derivative step.** Otherwise a coordinate derivative restricted to the chart is nonzero. The corresponding ambient directional derivative has total degree at most $D-1$ and height at most $2AdDH$. These are exactly the induction parameters $D-1,H'$. In the identity chart, the sharper $DH$ bound is valid.
* **Cutoff conversion.** Setting $Y=2^{E(D-1,H')}$ supplies the derivative gap assumed by the Fourier estimate. The separation of the previous-degree derivative, not an unknown separation of $P(L,X)$, chooses the shell. The final $2^{-M-2}$ phase argument therefore does not circularly condition the completion law.
* **Coefficient-field inputs.** Clearing products of formally nonzero polynomial denominators produces expanded integer polynomials, whose actual degree and height must be recomputed as README §1 requires. The extra $\operatorname{bl}(\|C\|_1)$ accounts for division by $|C(L)|$. Log.md certifies nonvanishing only after this symbolic nonzero check; it is not itself a zero detector.
* **Base cases and caps.** $E(0,H)=0$ is correct. For $d=0$, $B=0$ covers nonzero integers and $B_L=\mathcal L(D,H)$ covers nonzero polynomials in $L$ alone. Using a degree cap larger than actual degree is permitted throughout.

The enormous constants are explicit primitive-recursive majorants. They improve on termination by enclosure search by providing a predetermined bound; they do not provide a practical algorithm or a normality result.

## 3. Controls and what they do not prove

### Supplied exact replay

I extracted `checker.py` and `expected_output.txt` as blobs from the target commit, copied only those files to a fresh private Hail temporary directory, and ran the documented Python 3.14.4 commands under both normal and optimized isolated interpreters. Both outputs matched the expected 608 bytes and each other. SHA-256 values were:

* checker: `bad589db7d54e26182f2d46bf66b14d0406808443367cb131e557d45838c958e`;
* each output: `d21c0a85c5cb8e875ab52b4d7fdc754e77d5c0c747c5888c45ecfb56a4fc2615`.

Using checkout files directly introduced CRLF bytes in this Windows worktree; replaying the Git blobs avoided that transfer artifact and reproduced the committed LF hashes exactly. The temporary remote directory was removed.

The two congruence fixtures use composite $p$, and collectively include zero and repeated roots. The cutoff and quotient calculations are exact rational/integer checks. They do **not** test the asymptotic Hermite remainder, prove the infinite selector, or establish normality.

### Independent adversarial controls

A separate SymPy 1.14.0 exact calculation, not importing the supplied checker, formed all subset sums and both subset products for $z^2-2$, $z(z^2-2)$, $(z^2-2)^2$, $z^2-z-1$, and $z^3-z$. This includes irrational conjugate roots, zero roots and repeated roots. In every case the full and zero-reduced products had integer coefficients, $c_0$ was odd, and $|A(0)|\le V$. The respective $(A(0),c_0)$ values were $(-2,5)$, $(4,5)$, $(-128,33)$, $(-1,1)$, and $(1,5)$.

Separate exact integer checks verified $\sum_{j=0}^{(m+1)p-1}j!\le((m+1)p)!$ for $m\in\{1,2,4,8\}$ and $p\in\{1,2,3,5,9\}$; $2CV<(4C)^{4V^2}$ for $1\le V\le25$, $1\le C\le8$; and the final bit-length rounding for 1,087 integers including both sides of powers of two. These are finite consistency checks, not substitutes for the symbolic proof above.

## 4. Nearest literature and scope

The construction is the classical Hermite auxiliary-polynomial mechanism: high-order vanishing, a derivative sum, a congruence and an exponentially small integral remainder. Hermite's 1873 memoir on the exponential function is the method's historical source; Lindemann's later theorem supplies the familiar qualitative transcendence context. The new note's particular parity choice $2e^{-\alpha_i}-1$ and fully displayed elementary majorants make this ln 2 specialization reproducible without quoting a transcendence-measure theorem.

The nearest published quantitative context is the literature on transcendence measures for exponentials and logarithms, particularly M. Waldschmidt, “Transcendence measures for exponentials and logarithms,” *J. Austral. Math. Soc. A* **25** (1978), 445–465, and Nesterenko–Waldschmidt, arXiv:math/0002047 (1996), whose recorded scope includes measures for $\log2$. These references were located in the repository's Phase 82 literature audit; their primary theorem statements and constants were not re-read in this review, so no sharpness or priority comparison is asserted. Log.md expressly claims neither novelty nor optimality, and its factorial-scale bound should not be presented as an improvement on published measures.

## 5. Remaining hypotheses and boundaries

* The coefficient lemma itself needs no unproved numerical premise. It is a paper proof using standard algebra and real/complex elementary analysis; it has not been Lean-checked here.
* The main separation theorem still depends on the fixed LS-44 deterministic selector, its proved prefix/Weyl estimates, and the symbolic nonvanishing/chart hypotheses stated in README and LS-49. This audit validates the coefficient-bound API, not those external proofs.
* Formal nonzero denominators and nonzero chart restrictions must be supplied by the symbolic algorithm. A numerically small value is never used as evidence of formal nonvanishing.
* The finite checks do not certify the asymptotic remainder, the selector, practical extraction time, or any infinite digit statement.
* Nothing here changes a benchmark, settles normality or digit frequencies for unchanged $\ln2$, or classifies every irrational element of $\mathbb Q(\ln2)$ as normal.
