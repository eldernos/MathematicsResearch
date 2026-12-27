# Phase 93 · Blind Reviewer 1 · Typical growth of the base range

**Verdict.** For each fixed tolerance \(\varepsilon\in(0,1)\), Lebesgue-almost every \(x\in[0,1)\) satisfies
\[
\liminf_{N\to\infty}\frac{\ln B_x(N,\varepsilon)}{N}\ge I(\varepsilon),
\]
and the same lower bound holds for the persistent range \(B_x^*(N,\varepsilon)\). The constant \(I(\varepsilon)\) is the minimal Bernoulli relative entropy for a frequency deviation of size \(\varepsilon\), written with natural logarithms in (4.1) below. The matching upper bound
\[
\limsup_{N\to\infty}\frac{\ln B_x(N,\varepsilon)}{N}\le I(\varepsilon)
\]
is reduced to one cross-base joint-tail estimate, stated as Lemma \(\mathrm{J}\) in Section 7. That estimate is the first unsupplied premise. Unconditionally, the structural identities in Section 2 hold, the extreme discrepancy satisfies \(\sup_{b\ge 2}D_N(x;b)=1\), and the star discrepancy does not.

| Question | Conclusion | Status |
| --- | --- | --- |
| \(B_x^*(N,\varepsilon)=\inf_{M\ge N}B_x(M,\varepsilon)\) | Holds for every \(x,N,\varepsilon\) | Proved |
| Absolute normality \(\iff B_x(N,\varepsilon)\to\infty\) for every rational \(\varepsilon\in(0,1)\) | Equivalent, and likewise for \(B_x^*\) | Proved |
| \(\sup_{b\ge 2}D_N(x;b)=1\) | Holds for every \(x\) and every finite \(N\ge 1\) | Proved |
| \(\sup_{b\ge 2}D_N^*(x;b)=1\) | Holds for \(x=0\); fails for every \(x\in(0,1)\) | Proved |
| Typical scale of \(B_x(N,\varepsilon)\) | At least exponential, with \(\liminf(\ln B_x)/N\ge I(\varepsilon)\) | Proved |
| Matching upper rate \(I(\varepsilon)\) | Follows from Lemma \(\mathrm{J}\) | Conditional |
| Star versus extreme discrepancy | Same exponential constant \(I(\varepsilon)\) | Proved for the lower rate; same reduction for the upper rate |

**Provenance.** Blind derivation from the definitions in the review assignment. No dispatch text and no Phase 93 notes were used. Cross-model review is not independent human peer review. The arguments below are paper proofs. Classical inputs are named where they are used: Weyl equidistribution for polynomial phases, and the Chernoff–Cramér bound for binomial tails.

## 1. Definitions and elementary comparisons

Fix \(x\in[0,1)\) and an integer base \(b\ge 2\). Write \(T_b^n x=\{b^n x\}\), using the canonical terminating expansion at \(b\)-adic rationals. For \(N\ge 1\),
\[
D_N(x;b)=\sup_{0\le u\le v\le 1}\Biggl|\frac1N\#\{0\le n<N:T_b^n x\in[u,v)\}-(v-u)\Biggr|,
\]
\[
D_N^*(x;b)=\sup_{0\le v\le 1}\Biggl|\frac1N\#\{0\le n<N:T_b^n x\in[0,v)\}-v\Biggr|.
\]
The empty interval \(u=v\) contributes \(0\). Both discrepancies take values in \([0,1]\). The star discrepancy uses only initial segments, so
\[
D_N^*(x;b)\le D_N(x;b).
\]
Conversely, \([u,v)=[0,v)\setminus[0,u)\), and therefore
\[
D_N(x;b)\le 2D_N^*(x;b).
\]
The factor \(2\) is sharp for the comparison of the two suprema, but it does not double the large-deviation constant derived in Section 4. The cheapest deviation of size \(\varepsilon\) for either discrepancy is a one-interval frequency bias of size \(\varepsilon\).

For \(\varepsilon\in(0,1)\) and \(N\ge 1\),
\[
B_x(N,\varepsilon)=\sup\bigl\{B\in\mathbb N:B\ge 1,\ D_N(x;b)\le\varepsilon\text{ for every }2\le b\le B\bigr\},
\]
\[
B_x^*(N,\varepsilon)=\sup\bigl\{B\in\mathbb N:B\ge 1,\ D_M(x;b)\le\varepsilon\text{ for every }M\ge N\text{ and every }2\le b\le B\bigr\}.
\]
The star on \(B_x^*\) means persistence in the cutoff. It does not mean that \(D_N\) has been replaced by \(D_N^*\). The value \(B=1\) is admitted: the range \(2\le b\le 1\) is empty, so the defining condition holds vacuously. The value \(+\infty\) is admitted when the condition holds for every finite \(B\).

The defining condition is monotone in the upper base. Consequently, for every finite \(B\ge 1\),
\begin{equation}
B_x(N,\varepsilon)\ge B\quad\Longleftrightarrow\quad D_N(x;b)\le\varepsilon\text{ for all }2\le b\le B,
\tag{1.1}
\end{equation}
and
\begin{equation}
B_x^*(N,\varepsilon)\ge B\quad\Longleftrightarrow\quad D_M(x;b)\le\varepsilon\text{ for all }M\ge N\text{ and all }2\le b\le B.
\tag{1.2}
\end{equation}
The same equivalences hold with \(B=+\infty\) if the right-hand sides are read as holding for every finite \(B\).

Two monotonicities are immediate. The range \(B_x(N,\varepsilon)\) is nonincreasing in \(\varepsilon\). The persistent range \(B_x^*(N,\varepsilon)\) is nondecreasing in \(N\), and
\[
B_x^*(N,\varepsilon)\le B_x(N,\varepsilon).
\]
The instantaneous range need not be monotone in \(N\). A single late cutoff can fail in one base after earlier cutoffs succeeded.

A number \(x\) is normal in base \(b\) when \(D_N(x;b)\to 0\). It is absolutely normal when it is normal in every integer base \(b\ge 2\). Equivalently, \(D_N^*(x;b)\to 0\) in each base, by the comparison \(D_N^*\le D_N\le 2D_N^*\).

## 2. Structural identities

### 2.1 Persistence is the infimum of the instantaneous range

**Proposition 2.1.** For every \(x\in[0,1)\), every \(N\ge 1\), and every \(\varepsilon\in(0,1)\),
\[
B_x^*(N,\varepsilon)=\inf_{M\ge N}B_x(M,\varepsilon).
\]
The identity includes the value \(+\infty\).

**Proof.** Write \(I=\inf_{M\ge N}B_x(M,\varepsilon)\). Let \(B\ge 1\) be finite. By (1.2), \(B_x^*(N,\varepsilon)\ge B\) if and only if \(B_x(M,\varepsilon)\ge B\) for every \(M\ge N\), by (1.1). The latter holds if and only if \(I\ge B\). Thus the two extended integers \(B_x^*(N,\varepsilon)\) and \(I\) dominate exactly the same finite integers, so they are equal. \(\square\)

### 2.2 Absolute normality is divergence of the base range

**Proposition 2.2.** The following are equivalent.

1. \(x\) is absolutely normal.
2. \(B_x(N,\varepsilon)\to\infty\) as \(N\to\infty\), for every rational \(\varepsilon\in(0,1)\).
3. \(B_x^*(N,\varepsilon)\to\infty\) as \(N\to\infty\), for every rational \(\varepsilon\in(0,1)\).

**Proof.** Assume absolute normality, and fix a rational \(\varepsilon\in(0,1)\). For each base \(b\ge 2\) there is \(N_b\) such that \(D_M(x;b)\le\varepsilon\) for every \(M\ge N_b\). Given a finite target \(B\ge 2\), put \(N_*=\max_{2\le b\le B}N_b\). Then \(B_x^*(N,\varepsilon)\ge B\) for every \(N\ge N_*\). Hence \(B_x^*\to\infty\), and therefore \(B_x\to\infty\).

Conversely, assume \(B_x(N,\varepsilon)\to\infty\) for every rational \(\varepsilon\in(0,1)\). Fix a base \(b\ge 2\) and a rational \(\varepsilon\in(0,1)\). For all sufficiently large \(N\) one has \(B_x(N,\varepsilon)\ge b\), hence \(D_N(x;b)\le\varepsilon\). Since \(\varepsilon\) is an arbitrary positive rational, \(D_N(x;b)\to 0\). Thus \(x\) is normal in base \(b\). The base was arbitrary, so \(x\) is absolutely normal.

The same converse works with \(B_x^*\) in place of \(B_x\), because \(B_x^*\le B_x\). \(\square\)

Divergence for one fixed \(\varepsilon\) is weaker than normality. It yields only \(\limsup_N D_N(x;b)\le\varepsilon\) in each base \(b\). Rational tolerances are enough for the equivalence, because every positive real tolerance dominates a positive rational tolerance.

### 2.3 The extreme discrepancy reaches \(1\) in some base

**Proposition 2.3.** For every \(x\in[0,1)\) and every finite \(N\ge 1\),
\[
\sup_{b\ge 2}D_N(x;b)=1.
\]
In particular \(B_x(N,\varepsilon)<+\infty\) and \(B_x^*(N,\varepsilon)<+\infty\) whenever \(\varepsilon<1\).

**Proof.** The upper bound \(D_N\le 1\) is immediate. It remains to produce bases with discrepancy arbitrarily close to \(1\).

First suppose \(x=p/q\) is rational, written in lowest terms, and \(x\in[0,1)\). For every integer \(k\ge 1\), the base \(b=1+kq\) satisfies \(bx=x+kp\), hence \(\{bx\}=x\). The orbit is constantly equal to \(x\). For \(0<\eta<1\), the interval \([x,x+\eta)\), truncated at \(1\) if needed, has empirical frequency \(1\) and length at most \(\eta\). Letting \(\eta\to 0\) gives \(D_N(x;b)=1\).

Now suppose \(x\) is irrational. For \(k\ge 1\) put \(p_k(t)=(t+1)^k-1\). These polynomials have distinct degrees and leading coefficient \(1\), so they are linearly independent. For integers \(h_1,\ldots,h_{N-1}\), not all zero, the combination \(R(t)=\sum_{k=1}^{N-1}h_k p_k(t)\) is a non-zero polynomial with integer coefficients and with zero constant term. Since \(x\) is irrational, the polynomial \(x R(t)\) has at least one irrational non-constant coefficient. Weyl's criterion therefore yields equidistribution of
\[
n\longmapsto\bigl(\{p_1(n)x\},\ldots,\{p_{N-1}(n)x\}\bigr)
\]
in \(\mathbb T^{N-1}\). In particular, for every \(\eta\in(0,1/4)\) there are infinitely many integers \(n\ge 1\) such that
\[
\bigl\|(b^k-1)x\bigr\|<\eta\qquad\text{for all }1\le k<N,
\]
where \(b=n+1\) and \(\|\cdot\|\) is distance to the nearest integer. For each such base, every orbit point \(T_b^k x\) lies at circle distance less than \(\eta\) from \(x\).

If the circle arc of radius \(\eta\) about \(x\) does not meet \(\{0\}\), all \(N\) orbit points lie in an ordinary interval of length \(2\eta\). The empirical frequency of that interval is \(1\), so \(D_N(x;b)\ge 1-2\eta\). If the arc meets \(\{0\}\), then \(x\) itself lies within \(\eta\) of \(0\) or of \(1\), and every orbit point lies in \([0,2\eta)\cup(1-2\eta,1)\). The interval \([2\eta,1-2\eta)\) is then empty and has length \(1-4\eta\), so \(D_N(x;b)\ge 1-4\eta\). In both cases the discrepancy is arbitrarily close to \(1\). \(\square\)

The same clustering produces extreme discrepancy close to \(1\) because a short ordinary interval, or a short neighbourhood of the two endpoints, is enough. Star discrepancy is different, and is treated next.

### 2.4 Star discrepancy does not reach \(1\) for \(x\in(0,1)\)

**Proposition 2.4.** If \(x=0\), then \(D_N^*(0;b)=1\) for every \(b\ge 2\) and every \(N\ge 1\). If \(x\in(0,1)\), then for every \(b\ge 2\) and every \(N\ge 1\),
\[
D_N^*(x;b)\le 1-\min\bigl(x,1-x,1/N\bigr)<1.
\]
Hence \(\sup_{b\ge 2}D_N^*(x;b)<1\) for every \(x\in(0,1)\).

**Proof.** If \(x=0\), every orbit point is \(0\). For \(0<v\le 1\) the initial segment \([0,v)\) contains all \(N\) points, so \(|1-v|\) tends to \(1\) as \(v\to 0\). Thus \(D_N^*=1\).

Now let \(x\in(0,1)\), and write \(F(v)=N^{-1}\#\{n<N:T_b^n x\in[0,v)\}\). The sample contains the point \(x\). Fix \(\eta<\min(x,1-x,1/N)\). If \(0\le v\le\eta\), then \(x\notin[0,v)\), so \(F(v)\le(N-1)/N\). Therefore
\[
\bigl|F(v)-v\bigr|\le\max\bigl(v,(N-1)/N\bigr)\le 1-1/N\le 1-\eta,
\]
where the last comparison uses \(\eta<1/N\). If \(1-\eta\le v\le 1\), then \(x\in[0,v)\), so \(F(v)\ge 1/N\). Therefore
\[
\bigl|F(v)-v\bigr|\le\max\bigl(1-v,v-1/N\bigr)\le 1-1/N\le 1-\eta.
\]
If \(\eta<v<1-\eta\), then \(|F(v)-v|\le\max(v,1-v)<1-\eta\). Hence \(D_N^*(x;b)\le 1-\eta\). Letting \(\eta\) increase to \(\min(x,1-x,1/N)\) gives the stated bound. \(\square\)

For \(N=1\), the star discrepancy equals \(\max(x,1-x)\). For \(N>1\) the presence of the single point \(x\) does not force \(D_N^*\) to stay above \(\max(x,1-x)\), because later orbit points may fill the complementary interval. The uniform upper bound in Proposition 2.4 is the statement needed here: star discrepancy remains bounded away from \(1\) for each fixed \(x\in(0,1)\), uniformly in the base.

## 3. Almost every \(x\) is absolutely normal, so both ranges diverge

Lebesgue measure is invariant under each map \(T_b\), and the base-\(b\) digits of a uniform point are independent and uniformly distributed on \(\{0,\ldots,b-1\}\). The strong law, applied to cylinder indicators and then passed to discrepancy by a finite mesh, yields \(D_N(x;b)\to 0\) for Lebesgue-almost every \(x\). A countable intersection over \(b\ge 2\) yields a single full-measure set of absolutely normal numbers. Proposition 2.2 therefore gives, for every rational \(\varepsilon\in(0,1)\) and Lebesgue-almost every \(x\),
\[
B_x(N,\varepsilon)\to\infty,\qquad B_x^*(N,\varepsilon)\to\infty.
\]
The rest of the review determines the speed of this divergence. Finite digit counts for one named constant are not used. The conclusions of Sections 4 through 6 are almost-everywhere statements.

## 4. The one-base large-deviation constant

### 4.1 The constant

For \(\varepsilon\in(0,1)\) define
\begin{equation}
I(\varepsilon)=\min_{0<p<1-\varepsilon}\Biggl[(p+\varepsilon)\ln\frac{p+\varepsilon}{p}+(1-p-\varepsilon)\ln\frac{1-p-\varepsilon}{1-p}\Biggr].
\tag{4.1}
\end{equation}
The expression in brackets is the relative entropy, in natural logarithms, of the Bernoulli law of parameter \(p+\varepsilon\) with respect to the Bernoulli law of parameter \(p\). The minimum is attained at an interior point. Indeed, the bracket tends to \(+\infty\) as \(p\to 0^+\), and it remains finite as \(p\to(1-\varepsilon)^-\). A direct differentiation gives the critical-point equation
\begin{equation}
\ln\frac{(p+\varepsilon)(1-p)}{p(1-p-\varepsilon)}=\frac{\varepsilon}{p(1-p)}.
\tag{4.2}
\end{equation}
The same minimum is obtained for a downward deviation of size \(\varepsilon\), by the substitution \(p\mapsto 1-p-\varepsilon\).

Hoeffding's inequality, or Pinsker's inequality, yields the quadratic lower bound
\[
I(\varepsilon)\ge 2\varepsilon^2.
\]
As \(\varepsilon\to 0\), one has \(I(\varepsilon)\sim 2\varepsilon^2\). As \(\varepsilon\to 1^-\), one has \(I(\varepsilon)\to+\infty\).

The constant \(I(\varepsilon)\) is the large-deviation rate for a binomial frequency. If \(S\sim\mathrm{Bin}(N,p)\) and \(p+\varepsilon\le 1\), Chernoff's bound gives
\begin{equation}
\mathbb P\bigl(S/N\ge p+\varepsilon\bigr)\le\exp\bigl(-N\,\mathrm{KL}(p+\varepsilon\|p)\bigr),
\tag{4.3}
\end{equation}
where \(\mathrm{KL}\) denotes the bracket in (4.1). The matching lower bound, from Stirling's formula, is
\begin{equation}
\mathbb P\bigl(S/N\ge p+\varepsilon\bigr)\ge\exp\bigl(-N\,\mathrm{KL}(p+\varepsilon\|p)-C\log N\bigr)
\tag{4.4}
\end{equation}
for a constant \(C\) independent of \(N\), once \(N\) is large enough that the target frequency is admissible. The same pair of estimates holds for the lower tail.

### 4.2 Mesh control of both discrepancies

**Lemma 4.1.** Let \(y_0,\ldots,y_{N-1}\in[0,1)\), and let \(F(t)=N^{-1}\#\{n:y_n<t\}\). Let \(0=t_0<t_1<\cdots<t_m=1\) be a mesh with \(t_j-t_{j-1}\le\delta\). If \(|F(t_j)-t_j|\le\eta\) for every \(j\), then the star discrepancy of the sample is at most \(\eta+\delta\), and the extreme discrepancy is at most \(2\eta+2\delta\).

**Proof.** For \(t\in[t_{j-1},t_j]\) one has \(F(t_{j-1})\le F(t)\le F(t_j)\), hence
\[
F(t)-t\le F(t_j)-t_{j-1}\le\eta+\delta,\qquad t-F(t)\le t_j-F(t_{j-1})\le\eta+\delta.
\]
This controls star discrepancy. For an arbitrary interval \([u,v)\), choose mesh points with \(t_{j-1}\le u\le t_j\) and \(t_{k-1}\le v\le t_k\). The empirical frequency of \([u,v)\) differs from \(F(t_k)-F(t_{j-1})\) by at most the contributions of the two mesh cells, and each of those contributions is at most the corresponding length error after the mesh frequencies are inserted. A direct estimate gives frequency error at most \(2\eta+2\delta\). \(\square\)

The precise constants in the extreme-discrepancy estimate are immaterial below. What matters is that a mesh of width \(\delta\) and anchored errors \(\eta\) controls \(D_N\) by a quantity that tends to \(0\) with \(\eta+\delta\).

### 4.3 Large bases: leading digits are independent

Fix \(\varepsilon\in(0,1)\) and \(\delta\in(0,\varepsilon)\). Choose an integer \(b_0=b_0(\varepsilon,\delta)\) large enough that \(1/b_0<\delta/8\), and large enough that every interval length appearing in the mesh below can be approximated by a multiple of \(1/b\) to within \(\delta/8\), for every \(b\ge b_0\).

Let \(b\ge b_0\), and let \(x\) be uniform on \([0,1)\). The first \(N\) base-\(b\) digits of \(x\) are independent and uniform on \(\{0,\ldots,b-1\}\). The leading digit of \(T_b^n x\) is exactly the \((n+1)\)-st digit of \(x\). Consequently, for every integer \(k\in\{0,\ldots,b\}\), the frequency
\[
F_N(k/b)=N^{-1}\#\{0\le n<N:T_b^n x<k/b\}
\]
is exactly \(N^{-1}\) times a binomial random variable of parameters \(N\) and \(k/b\). Orbit overlap does not enter this identity. Consecutive leading digits are consecutive digits of \(x\), and those digits are independent.

Choose a mesh of width at most \(\delta/4\), with \(O(1/\delta)\) endpoints, and replace each endpoint by a neighbouring multiple of \(1/b\). Lemma 4.1, with an error budget \(\delta\), shows that
\[
D_N(x;b)>\varepsilon
\]
forces at least one of those \(O(1/\delta)\) binomial frequencies to deviate from its mean by more than \(\varepsilon-\delta\). Each deviation probability is at most \(\exp\bigl(-N\,I(\varepsilon-\delta)+o(N)\bigr)\), by (4.3) and the minimality of \(I\). The number of mesh points depends only on \(\delta\). Therefore there exists \(N_0=N_0(\varepsilon,\delta)\) such that, for every \(b\ge b_0\) and every \(N\ge N_0\),
\begin{equation}
\bigl|\{x:D_N(x;b)>\varepsilon\}\bigr|\le\exp\bigl(-N\bigl(I(\varepsilon-\delta)-\delta\bigr)\bigr).
\tag{4.5}
\end{equation}
The same argument with star discrepancy in place of extreme discrepancy yields the identical rate, because the anchored frequencies \(F_N(k/b)\) already control \(D_N^*\).

For the matching probability lower bound, choose \(p_*\) attaining the minimum in (4.1) for the tolerance \(\varepsilon+\delta\), and choose a multiple \(k/b\) within \(\delta/8\) of \(p_*\). The binomial lower tail (4.4) produces a set of measure at least \(\exp\bigl(-N\,I(\varepsilon+\delta)-C\log N\bigr)\) on which \(F_N(k/b)\ge k/b+\varepsilon+\delta/2\). On that set, \(D_N^*(x;b)>\varepsilon\) and hence \(D_N(x;b)>\varepsilon\). Thus, for every \(b\ge b_0\) and all large \(N\),
\begin{equation}
\bigl|\{x:D_N(x;b)>\varepsilon\}\bigr|\ge\exp\bigl(-N\bigl(I(\varepsilon+\delta)+\delta\bigr)\bigr).
\tag{4.6}
\end{equation}

### 4.4 Small bases: a uniform exponential bound

Only finitely many bases satisfy \(2\le b<b_0\). For each such base, discrepancy is controlled by frequencies of depth-\(L\) cylinders, with \(b^{-L}<\delta/8\). Split the \(N\) orbit positions into residue classes modulo \(L\). Within one residue class, the depth-\(L\) blocks occupy disjoint digit ranges and are independent. Hoeffding's inequality on each class, followed by a union bound over the \(L\) classes and over the \(O(b^L)\) cylinder endpoints, yields
\begin{equation}
\bigl|\{x:D_N(x;b)>\varepsilon\}\bigr|\le C_{\varepsilon,b}\exp\bigl(-c_{\varepsilon,b}N\bigr)
\tag{4.7}
\end{equation}
with \(c_{\varepsilon,b}>0\). The constants may depend on the fixed small base. Finitely many such bases will be absorbed into the union bound of Section 5.

The distinction in this section is the distinction between leading digits and the full orbit. For a large base, one digit already resolves the circle to width less than \(\delta\), and the leading-digit frequencies are exactly binomial. For a small base, several digits are required, the blocks overlap, and the proof uses independence only along residue classes. The exponential decay remains uniform in the small base, but the sharp constant \(I(\varepsilon)\) is read off from the large bases.

## 5. Almost-everywhere lower rate

**Theorem 5.1.** Fix \(\varepsilon\in(0,1)\). For Lebesgue-almost every \(x\in[0,1)\),
\[
\liminf_{N\to\infty}\frac{\ln B_x(N,\varepsilon)}{N}\ge I(\varepsilon),
\]
and
\[
\liminf_{N\to\infty}\frac{\ln B_x^*(N,\varepsilon)}{N}\ge I(\varepsilon).
\]

**Proof.** Fix \(\delta\in(0,I(\varepsilon)/4)\), small enough that \(I(\varepsilon-\delta)-\delta>I(\varepsilon)-2\delta\). Let \(b_0\) and \(N_0\) be as in Section 4.3, and put
\[
B_N=\bigl\lfloor\exp\bigl((I(\varepsilon)-3\delta)N\bigr)\bigr\rfloor.
\]
The union bound and (4.5), (4.7) give
\begin{align*}
\bigl|\{x:B_x(N,\varepsilon)<B_N\}\bigr|
&\le\sum_{2\le b<b_0}\bigl|\{D_N(\,\cdot\,;b)>\varepsilon\}\bigr|
+\sum_{b_0\le b\le B_N}\bigl|\{D_N(\,\cdot\,;b)>\varepsilon\}\bigr|\\
&\le C\exp(-cN)+B_N\exp\bigl(-N(I(\varepsilon)-2\delta)\bigr)\\
&\le C\exp(-cN)+\exp(-\delta N)
\end{align*}
for all large \(N\). The right-hand side is summable. The first Borel–Cantelli lemma yields, for almost every \(x\), \(B_x(N,\varepsilon)\ge B_N\) for every sufficiently large \(N\). Hence
\[
\liminf_{N\to\infty}\frac{\ln B_x(N,\varepsilon)}{N}\ge I(\varepsilon)-3\delta.
\]
The tolerance \(\delta>0\) is arbitrary, so the liminf is at least \(I(\varepsilon)\).

For the persistent range, the same estimates give
\[
\sum_{M\ge N}\bigl|\{x:B_x(M,\varepsilon)<B_N\}\bigr|\le C'\exp(-c'N),
\]
because \(B_N\le B_M\) for \(M\ge N\) and the failure probabilities decay geometrically in the cutoff. Thus, for almost every \(x\), one has \(B_x(M,\varepsilon)\ge B_N\) for every \(M\ge N\), once \(N\) is large. Proposition 2.1 then yields \(B_x^*(N,\varepsilon)\ge B_N\). The liminf for \(B_x^*\) follows as before. \(\square\)

The union bound does not require independence of the failure events in different bases. Positive or negative cross-base correlation can only decrease the measure of the union relative to the sum of the measures, and the argument uses the sum as an upper bound.

## 6. The matching upper rate, conditional on a joint tail estimate

The probability lower bound (4.6) shows that a single large base fails only with exponentially small probability. A typical \(x\) therefore survives any prescribed large base. Failure of the range \(B_N=\lfloor\exp((I(\varepsilon)+\delta)N)\rfloor\) requires some base below \(B_N\) to fail, and the expected number of failing bases is of order \(\exp(\delta N)\) once (4.6) is summed over \(b\le B_N\). Passing from a large expectation to an almost-everywhere failure needs a bound on correlations.

**Lemma \(\mathrm{J}\)** (cross-base joint tail). Fix \(\varepsilon\in(0,1)\) and \(\delta>0\). There exist \(b_1\), \(N_1\), and a sequence \(\eta_N\to 0\) with \(\sum_N\eta_N<\infty\), such that for all \(N\ge N_1\) and all bases \(b,c\) with \(b_1\le b<c\le\exp((I(\varepsilon)+\delta)N)\),
\begin{equation}
\bigl|\{x:D_N(x;b)>\varepsilon\text{ and }D_N(x;c)>\varepsilon\}\bigr|
\le(1+\eta_N)\,
\bigl|\{D_N(\,\cdot\,;b)>\varepsilon\}\bigr|\,
\bigl|\{D_N(\,\cdot\,;c)>\varepsilon\}\bigr|.
\tag{6.1}
\end{equation}
The same estimate is required with \(N\) replaced by each later cutoff \(M\ge N\), uniformly in \(M\).

Lemma \(\mathrm{J}\) is not proved in this review. The obstruction is recorded in Section 7.

**Theorem 6.1.** Fix \(\varepsilon\in(0,1)\), and assume Lemma \(\mathrm{J}\). Then for Lebesgue-almost every \(x\),
\[
\lim_{N\to\infty}\frac{\ln B_x(N,\varepsilon)}{N}
=\lim_{N\to\infty}\frac{\ln B_x^*(N,\varepsilon)}{N}
=I(\varepsilon).
\]

**Proof of the upper bound, assuming Lemma \(\mathrm{J}\).** Fix \(\delta>0\). Let \(A_b=\{x:D_N(x;b)>\varepsilon\}\), and let \(S_N=\sum_{b_1\le b\le B_N}\mathbf 1_{A_b}\) with \(B_N=\lfloor\exp((I(\varepsilon)+\delta)N)\rfloor\). By (4.6), \(\mathbb E[S_N]\ge\exp((\delta/2)N)\) for large \(N\). Lemma \(\mathrm{J}\) gives
\[
\mathbb E[S_N^2]\le\mathbb E[S_N]+(1+\eta_N)(\mathbb E[S_N])^2,
\]
and therefore
\[
\mathrm{Var}(S_N)\le\eta_N(\mathbb E[S_N])^2+\mathbb E[S_N].
\]
Chebyshev's inequality yields
\[
\mathbb P(S_N=0)\le\frac{\mathrm{Var}(S_N)}{(\mathbb E[S_N])^2}\le\eta_N+\frac1{\mathbb E[S_N]}.
\]
The right-hand side is summable. Hence, for almost every \(x\) and every large \(N\), some base \(b\le B_N\) satisfies \(D_N(x;b)>\varepsilon\), so \(B_x(N,\varepsilon)<B_N\). Therefore
\[
\limsup_{N\to\infty}\frac{\ln B_x(N,\varepsilon)}{N}\le I(\varepsilon)+\delta.
\]
The tolerance \(\delta\) is arbitrary. Combined with Theorem 5.1, this gives the limit for \(B_x\).

For the persistent range, \(B_x^*(N,\varepsilon)\le B_x(N,\varepsilon)\), so the limsup upper bound for \(B_x\) passes to \(B_x^*\). The liminf lower bound for \(B_x^*\) is Theorem 5.1. \(\square\)

The essential input is the relative bound (6.1), with a summable error \(\eta_N\). A joint estimate that captures only the exponential rate, and leaves a factor \(\exp(o(N))\) in the ratio to the product measure, does not force \(\mathbb P(S_N=0)\) to be summable.

## 7. The first unsupplied premise

The first missing premise is Lemma \(\mathrm{J}\).

For a single large base, the failure event \(\{D_N(\,\cdot\,;b)>\varepsilon\}\) is controlled by binomial frequencies of leading digits. For two bases, the same reduction produces two digit-count constraints on the same point \(x\). Those constraints are functions of two different expansions of \(x\). They are not independent by construction.

Three weaker substitutes do not close the upper bound.

1. **A single base per cutoff.** The lower bound (4.6) makes failure in one prescribed base exponentially rare. Borel–Cantelli then says that almost every \(x\) succeeds in that base for all large \(N\).
2. **A sparse set of bases.** There are only \(O(N)\) bases below \(\exp(O(N))\) in a geometric progression with fixed ratio. The expected number of failures in such a sparse set tends to \(0\).
3. **A logarithmic joint large-deviation rate.** An estimate \(\mathbb P(A_b\cap A_c)=\exp(-2I(\varepsilon)N+o(N))\) permits a factor \(\exp(o(N))\) in the ratio to the product measure. That factor is larger than every power of \(N\), and the second-moment ratio need not tend to \(1\).

The natural sufficient statement is relative asymptotic independence of the leading-digit tail events in two large bases, uniform for \(b,c\le\exp(O(N))\), with a summable error. Multiplicatively dependent pairs, such as \(b\) and \(b^2\), are a separate source of correlation. Restricting the second-moment sum to prime bases leaves \(\gg B/\log B\) terms and does not by itself remove the need for (6.1).

Until Lemma \(\mathrm{J}\) is proved, the unconditional conclusions of this review are the lower rate in Theorem 5.1, the structural propositions of Section 2, and the comparison of star and extreme discrepancy. The exact typical limit, if Lemma \(\mathrm{J}\) holds, is \(I(\varepsilon)\).

## 8. Star discrepancy, extreme discrepancy, and the factor \(2\)

The range \(B_x(N,\varepsilon)\) is defined with extreme discrepancy. Define auxiliary ranges \(B_x^{\mathrm{star}}(N,\varepsilon)\) and \(B_x^{*,\mathrm{star}}(N,\varepsilon)\) by the same formulae with \(D_N\) replaced by \(D_N^*\). The comparison \(D_N^*\le D_N\le 2D_N^*\) gives
\[
B_x(N,\varepsilon)\le B_x^{\mathrm{star}}(N,\varepsilon)\le B_x(N,\varepsilon/2)
\]
whenever the displayed tolerances lie in \((0,1)\). The same comparison holds for the persistent ranges.

Section 4 shows that both discrepancies have one-base large-deviation rate \(I(\varepsilon)\) in every sufficiently large base. The factor \(2\) changes the tolerance, and \(I(\varepsilon/2)\) is strictly smaller than \(I(\varepsilon)\), but the star range at tolerance \(\varepsilon\) is still governed by \(I(\varepsilon)\). The factor \(2\) is a finite comparison of suprema. It is not the large-deviation constant.

Proposition 2.3 and Proposition 2.4 separate the two discrepancies at the opposite extreme. Extreme discrepancy reaches \(1\) in some base, for every \(x\) and every finite \(N\). Star discrepancy reaches \(1\) only for the orbit of \(0\).

## 9. Almost every \(x\), individual \(x\), and computable \(x\)

Every statement in Theorems 5.1 and 6.1 is an almost-everywhere statement. The exceptional null set may depend on \(\varepsilon\). A countable intersection over rational \(\varepsilon\) produces one full-measure set on which the lower rate holds for every rational tolerance.

No rate is claimed for an individual named constant. Absolute normality of a specific \(x\) implies \(B_x(N,\varepsilon)\to\infty\) for every \(\varepsilon\), by Proposition 2.2, and implies nothing about \((\ln B_x(N,\varepsilon))/N\). The almost-everywhere lower bound is compatible with a much slower divergence along a thin set of absolutely normal numbers. In particular, the present argument does not decide whether a computable absolutely normal number can satisfy
\[
\liminf_{N\to\infty}\frac{\ln B_x(N,\varepsilon)}{N}=0
\]
for one fixed rational \(\varepsilon\).

For every individual \(x\) and every \(\varepsilon<1\), Proposition 2.3 gives a finite first failing base at each cutoff. The location of that base is a property of the finite digit prefixes of \(x\) in all bases up to the failure. It is not determined by normality in any fixed finite set of bases.

A finite computation of \(D_N(x;b)\) for \(b\le B\) and \(N\le N_0\) is a finite measurement. It does not establish the limit \(I(\varepsilon)\), and it does not change the almost-everywhere theorem.

## 10. Pitfalls

**Cross-base non-independence.** The digits of \(x\) in base \(b\) determine \(x\), hence determine the digits in every other base. Failure events in different bases are correlated. The lower rate uses only a union bound and is insensitive to that correlation. The upper rate is not.

**Multiplicatively dependent bases.** If \(c=b^k\), normality in base \(b\) is equivalent to normality in base \(c\), but the finite discrepancies \(D_N(x;b)\) and \(D_N(x;c)\) are different functions. A joint tail estimate must treat dependent pairs separately from coprime pairs.

**Orbit overlap versus leading digits.** The points \(T_b^n x\) and \(T_b^{n+1}x\) share all but one digit. Frequencies of arbitrary intervals inherit that dependence. Frequencies of leading digits do not: the leading digits of the first \(N\) orbit points are exactly the first \(N\) digits of \(x\). The sharp one-base rate for large \(b\) uses this identity. A blocking argument that splits the orbit into residue classes recovers exponential decay for small \(b\), with a weaker constant.

**The factor \(2\) between \(D_N\) and \(D_N^*\).** Replacing extreme discrepancy by star discrepancy changes the range by at most a change of tolerance from \(\varepsilon\) to \(\varepsilon/2\). It does not replace \(I(\varepsilon)\) by \(I(\varepsilon)/2\) or by \(2I(\varepsilon)\).

**Persistence versus a single cutoff.** The instantaneous range \(B_x(N,\varepsilon)\) may drop at isolated cutoffs. The persistent range is the infimum of the later instantaneous ranges. An almost-everywhere lower bound for \(B_x\) passes to \(B_x^*\) only after the failure probabilities are summed over all later cutoffs. Exponential decay makes that sum harmless.

**Endpoint conventions.** The intervals in both discrepancies are half-open. At a \(b\)-adic rational the canonical expansion avoids an infinite tail of digits \(b-1\). The leading-digit identities in Section 4.3 use that convention. A discrepancy difference of order \(1/N\) does not affect the exponential rate, but it does affect any claim of an exact finite-\(N\) threshold.

**Rational tolerances.** Proposition 2.2 is stated for rational \(\varepsilon\) because the assignment asks for that form. The same proof works for every real \(\varepsilon\in(0,1)\).

## 11. Summary of rates

For fixed \(\varepsilon\in(0,1)\), with natural logarithms, Lebesgue-almost every \(x\) satisfies
\[
\liminf_{N\to\infty}\frac{\ln B_x(N,\varepsilon)}{N}\ge I(\varepsilon),
\qquad
\liminf_{N\to\infty}\frac{\ln B_x^*(N,\varepsilon)}{N}\ge I(\varepsilon),
\]
where \(I(\varepsilon)\) is the minimum (4.1). The growth is therefore at least exponential on a set of full measure. Under Lemma \(\mathrm{J}\), both liminfima are limits and both equal \(I(\varepsilon)\). The first unsupplied premise is Lemma \(\mathrm{J}\), the relative joint-tail bound (6.1) for failure events in two large bases, with a summable error.
