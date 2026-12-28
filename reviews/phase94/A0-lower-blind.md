# Blind lower-bound investigation: Fourier decay and simultaneous discrepancy ranges

**Base commit:** `a871c08d0b1db12933536debbfd81c385c69e1a4`

This note is a blind, problem-only derivation. The only repository sources consulted were `notes/phase93/Frontier/README.md` and `notes/phase93/Resonance/README.md` (GF-663), used for the definitions of the four ranges, the rate function \(I(\epsilon)\), and the Phase 93 baseline theorems (Lebesgue lower bound; Theorems 4.1 and 5.3; Proposition 5.4). No external directory, web source, or child investigation was used. Finite numerical checks are not offered as evidence. Cross-model review is not independent human peer review.

All logarithms are natural. Write \(\mathbb{T}=\mathbb{R}/\mathbb{Z}\), \(e(t)=\exp(2\pi i t)\), and
\[
\widehat{\mu}(h)=\int_{\mathbb{T}} e(-h x)\,d\mu(x),\qquad
T(H)=\sup_{|h|\ge H}\bigl|\widehat{\mu}(h)\bigr|
\]
for a Borel probability \(\mu\) on \(\mathbb{T}\). The sign in the exponential is immaterial below, because only \(|\widehat{\mu}|\) is used. For integer \(b\ge 2\) write \(T_b x=\{bx\}\) and \(T_b^n x=\{b^n x\}\). Extreme and star discrepancies \(D_N(x;b)\) and \(D_N^\star(x;b)\) are the half-open quantities of the Phase 93 contract. The four ranges are those of the problem statement: instantaneous extreme \(B_x(N,\epsilon)\), instantaneous star \(B_{\mathrm{star},x}(N,\epsilon)\), persistent extreme \(P_x(N,\epsilon)\), and persistent star \(P_{\mathrm{star},x}(N,\epsilon)\). If base \(2\) already fails, the range equals \(1\).

The Bernoulli divergence and its minimum are
\[
D_{\mathrm{KL}}(q\|p)=q\log\frac{q}{p}+(1-q)\log\frac{1-q}{1-p},
\qquad
I(\epsilon)=\inf_{0<p<1-\epsilon}D_{\mathrm{KL}}(p+\epsilon\|p).
\]

---

## 0. Verdicts

**Question 1 (polynomial decay).** The lower law is proved. For every Borel probability \(\mu\) on \(\mathbb{T}\) satisfying \(|\widehat{\mu}(h)|\ll |h|^{-\sigma}\) for some \(\sigma>0\), there is a single Borel set \(\Omega_\mu\) with \(\mu(\Omega_\mu)=1\) such that for every \(x\in\Omega_\mu\), every \(\epsilon\in(0,1)\), and every range \(R\in\{B,B_{\mathrm{star}},P,P_{\mathrm{star}}\}\),
\[
\liminf_{N\to\infty}\frac{\log R_x(N,\epsilon)}{N}\ge I(\epsilon).
\]
The argument never assumes independence of the orbit samples \(\{b^i x\}\). Small bases and subexponential bases are reduced to large-base exponential-moment estimates by residue-class blocking. Proposition 5.4(2) obstructs a uniform single-base tail of rate \(I(\epsilon)\) at base \(2\); that obstruction is compatible with the almost-everywhere range law, because a fixed base need only pass eventually, and because bases with \(\log b\gg 1\) have Fourier frequencies large enough for a rate strictly larger than any prescribed \(\lambda<I(\epsilon)\).

**Question 2 (weakest decay).** Write
\[
\mathrm{Stretch}(\omega):\qquad
\exists H_\omega\ge 16\ \forall H\ge H_\omega,\qquad
T(H)\le\exp\Bigl(-\omega\frac{\log H}{\log\log H}\Bigr),
\]
with the convention that the inequality holds automatically on any tail where \(T\) vanishes. The proofs below give:

- **(a) Lower law.** \(\mathrm{Stretch}(\omega)\) for *some* constant \(\omega>0\) is sufficient for \(\liminf N^{-1}\log R_x(N,\epsilon)\ge I(\epsilon)\) \(\mu\)-a.e., simultaneously for all four ranges and every \(\epsilon\in(0,1)\).
- **(b) Matching upper law.** \(\mathrm{Stretch}(\omega)\) for *every* constant \(\omega>0\) is sufficient for \(\limsup N^{-1}\log R_x(N,\epsilon)\le I(\epsilon)\) \(\mu\)-a.e., simultaneously for all four ranges and every \(\epsilon\in(0,1)\).
- **Both laws together.** The every-constant condition \(\mathrm{Stretch}(\infty):=\bigcap_{\omega>0}\mathrm{Stretch}(\omega)\) is sufficient.

Polynomial decay \(T(H)\le C H^{-\sigma}\) for some \(C<\infty\) and some \(\sigma>0\) implies \(\mathrm{Stretch}(\infty)\), because
\[
\frac{\sigma\log H-\log C}{\log H/\log\log H}=\sigma\log\log H-o(1)\to\infty.
\]
The every-constant form is strictly weaker than every polynomial class: for example \(T(H)\le\exp\bigl(-(\log H)/\sqrt{\log\log H}\bigr)\) satisfies \(\mathrm{Stretch}(\infty)\) and fails \(T(H)\ll H^{-\sigma}\) for every \(\sigma>0\).

The bottleneck for (a) is the competition, on medium bases, between the \(\ell^1\) growth \(C_0^N\) of an exponential-moment expansion and the decay of \(T\) at frequencies of size \(\exp(\Theta(N\log b))\). The bottleneck for (b) is that the sharp threshold \(I(\epsilon)\) forces the Fejér degree \(K=K(\lambda)\) to become arbitrarily large as \(\lambda\downarrow I(\epsilon)\), so a *single* stretch constant cannot absorb \((6K(\lambda))^N\).

---

## 1. Elementary comparisons and the rate function

### 1.1 Range comparisons

For every \(x\), \(b\), and \(N\), one has \(D_N^\star(x;b)\le D_N(x;b)\). Consequently, passage of extreme discrepancy implies passage of star discrepancy, and the four ranges are ordered pointwise by
\[
1\le P_x(N,\epsilon)\le B_x(N,\epsilon)\le B_{\mathrm{star},x}(N,\epsilon),
\qquad
1\le P_x(N,\epsilon)\le P_{\mathrm{star},x}(N,\epsilon)\le B_{\mathrm{star},x}(N,\epsilon).
\]
A lower bound for the persistent extreme range \(P_x\) therefore yields the same lower bound for all four ranges. An upper bound for the instantaneous star range \(B_{\mathrm{star},x}\) yields the same upper bound for all four ranges. Persistence is the infimum of the corresponding instantaneous range over later lengths, so each persistent range is nondecreasing in \(N\). Each range is nondecreasing in the tolerance \(\epsilon\).

If \(D_N(x;b)>\epsilon\), then some half-open circular arc \(A\subset\mathbb{T}\) of length \(\ell\in(0,1-\epsilon)\) contains more than \(N(\ell+\epsilon)\) of the samples \(\{b^n x\}_{0\le n<N}\). Indeed, the two complementary arcs of a half-open interval have excesses summing to zero, so the extreme discrepancy equals the supremum of positive excess over arcs.

### 1.2 Facts about \(I\)

The endpoint limits of \(p\mapsto D_{\mathrm{KL}}(p+\epsilon\|p)\) on \((0,1-\epsilon)\) are \(+\infty\) and \(-\log(1-\epsilon)\). The second derivative equals
\[
\epsilon^2\Bigl(\frac1{(p+\epsilon)p^2}+\frac1{(1-p-\epsilon)(1-p)^2}\Bigr)>0,
\]
so there is a unique interior minimizer and \(I(\epsilon)\in(0,-\log(1-\epsilon)]\). The second derivative in the first argument of \(D_{\mathrm{KL}}\) is \(1/(q(1-q))\ge 4\), and both the divergence and its first derivative vanish on the diagonal, whence \(D_{\mathrm{KL}}(p+\epsilon\|p)\ge 2\epsilon^2\) and \(I(\epsilon)\ge 2\epsilon^2>0\).

If \(0<\epsilon_1<\epsilon_2<1\) and \(p_1\) is the minimizer for \(\epsilon_1\), then for \(\epsilon_2\) close to \(\epsilon_1\) the same \(p_1\) remains admissible for \(\epsilon_2\), and
\[
I(\epsilon_2)-I(\epsilon_1)\le D_{\mathrm{KL}}(p_1+\epsilon_2\|p_1)-D_{\mathrm{KL}}(p_1+\epsilon_1\|p_1).
\]
The right-hand side tends to \(0\) as \(\epsilon_2\downarrow\epsilon_1\). The reverse comparison \(I(\epsilon_1)\le D_{\mathrm{KL}}(p_2+\epsilon_1\|p_2)<I(\epsilon_2)\) is immediate. Thus \(I\) is continuous and strictly increasing on \((0,1)\). In particular, for every \(\lambda\in(0,I(\epsilon))\) there exists \(\epsilon_1\in(0,\epsilon)\) with \(I(\epsilon_1)>\lambda\).

### 1.3 Fejér kernel

For integer \(K\ge 1\) the Fejér kernel
\[
F_K(u)=\sum_{|h|\le K}\Bigl(1-\frac{|h|}{K+1}\Bigr)e(hu)
=\frac1{K+1}\Biggl(\frac{\sin\bigl(\pi(K+1)u\bigr)}{\sin(\pi u)}\Biggr)^2
\]
is nonnegative, integrates to \(1\), and satisfies \(F_K(u)\le 1/\bigl(4(K+1)u^2\bigr)\) for \(0<|u|\le 1/2\), because \(\sin(\pi u)\ge 2u\) on that range.

---

## 2. A general exponential-moment tail

This section is the analytic engine for every lower-bound regime below. It uses Fourier decay of \(\mu\) only through the tail \(T\), and it never treats the orbit samples as independent.

### 2.1 Outer smoothing of a grid arc

Fix a grid denominator \(g\ge 4\), a taper width \(\delta\in(0,1/(4g))\), and a degree \(K\ge 1\). Let \(G=[a,a+L)\subset\mathbb{T}\) be a half-open grid arc with \(a\in g^{-1}\mathbb{Z}/\mathbb{Z}\) and \(L\in g^{-1}\{1,\dots,g-1\}\), and assume \(L+2\delta<1\). Let \(h_G:\mathbb{T}\to[0,1]\) be the outer trapezoid equal to \(1\) on the closed \(\delta/2\)-neighbourhood of the closure of \(G\), equal to \(0\) outside the open \(\delta\)-neighbourhood, and linear on the two ramps of width \(\delta/2\). Set \(\psi_G=h_G*F_K\). Then \(0\le\psi_G\le 1\), \(\psi_G\) is a trigonometric polynomial of degree at most \(K\), and
\[
\widetilde p_G:=\int_{\mathbb{T}}\psi_G=L+\tfrac32\delta.
\]
If \(t\) lies in the closure of \(G\), then \(h_G(t-u)=1\) whenever \(|u|<\delta/2\). Therefore
\begin{align*}
1-\psi_G(t)
&=\int_{\mathbb{T}}\bigl(1-h_G(t-u)\bigr)F_K(u)\,du
\le\int_{|u|\ge\delta/2}F_K(u)\,du\\
&\le 2\int_{\delta/2}^{1/2}\frac{du}{4(K+1)u^2}
<\frac1{(K+1)\delta}.
\end{align*}
Hence \(\mathbf{1}_G\le\psi_G+1/\bigl((K+1)\delta\bigr)\) everywhere on \(\mathbb{T}\). Write \(\eta_{\mathrm{leak}}:=1/\bigl((K+1)\delta\bigr)\).

### 2.2 Frequency separation

**Lemma 2.1.** Let \(K\ge 1\), let \(\beta\ge 2K+2\) be an integer, and let \(h_L,\dots,h_{M-1}\in\{-K,\dots,K\}\) not all zero. If \(i=\max\{n:h_n\neq 0\}\), then
\[
\Biggl|\sum_{n=L}^{M-1}h_n\beta^n\Biggr|
\ge\beta^i\Biggl(1-\frac{K}{\beta-1}\Biggr)
\ge\frac12\beta^i
\ge\frac12\beta^L.
\]

*Proof.* The tail bound \(\sum_{n=L}^{i-1}|h_n|\beta^n\le K(\beta^i-\beta^L)/(\beta-1)\) and \(|h_i|\ge 1\) give
\[
\Biggl|\sum_{n=L}^{M-1}h_n\beta^n\Biggr|
\ge\beta^i-\frac{K}{\beta-1}(\beta^i-\beta^L)
=\beta^i\Biggl(1-\frac{K}{\beta-1}\Biggr)+\frac{K\beta^L}{\beta-1}.
\]
The hypothesis \(\beta\ge 2K+2\) gives \(K/(\beta-1)\le K/(2K+1)<1/2\). \(\square\)

In particular the only frequency vector producing frequency \(0\) is the zero vector, so the constant term of any product expansion below is the corresponding product of means.

### 2.3 The tail lemma

**Lemma 2.2 (single-base exponential-moment tail).** Let \(\mu\) be a Borel probability on \(\mathbb{T}\). Fix \(\epsilon\in(0,1)\) and \(\epsilon_1\in(0,\epsilon)\). There exist constants \(g,\delta,K,C_0,\theta_{\max}\), depending only on \(\epsilon\) and \(\epsilon_1\), with the following property.

Let \(\beta\ge 2K+2\) be an integer, let \(M\ge 2\), and let \(0\le L<M\). Write \(M'=M-L\) and \(\alpha_{\mathrm{loss}}=L/M\). Assume
\begin{equation}
\label{eq:excess-budget}
\alpha_{\mathrm{loss}}+\frac2g+\eta_{\mathrm{leak}}+\frac32\delta\le\epsilon-\epsilon_1,
\qquad
L_G+\epsilon_1+\frac32\delta<1
\end{equation}
for every grid length \(L_G\) that can arise from a failure arc.
Assume moreover that
\begin{equation}
\label{eq:fourier-beat-strong}
C_0^{M'}\,T\Bigl(\tfrac12\beta^L\Bigr)\le\exp\bigl(-I(\epsilon_1)M'\bigr).
\end{equation}
Then
\[
\mu\bigl\{x:D_M(x;\beta)>\epsilon\bigr\}
\le 2g^2\exp\bigl(-I(\epsilon_1)M'\bigr).
\]
The same conclusion holds with \(D_M\) replaced by the discrepancy of any deterministic image sequence \(n\mapsto\{\beta^n y(x)\}\) whose law is a pushforward of \(\mu\) with Fourier tail dominated by \(T\).

*Proof.* The constants are chosen first, independently of \(\beta\), \(M\), and \(L\). Set \(\rho=\epsilon-\epsilon_1>0\). Choose \(g=\lceil 20/\rho\rceil\), \(\delta=\rho/20\), and \(K=\lceil 20/(\rho\delta)\rceil\), so that \(2/g\le\rho/5\), \(\frac32\delta\le\rho/5\), and \(\eta_{\mathrm{leak}}\le\rho/5\). Only those grid arcs with \(L_G+\epsilon_1+\frac32\delta<1\) will be used; the second half of \eqref{eq:excess-budget} records that restriction for the lengths that can arise.

Suppose \(D_M(x;\beta)>\epsilon\). Some arc \(A\) of length \(\ell<1-\epsilon\) has sample count greater than \(M(\ell+\epsilon)\). If \(A\) wraps around \(0\), lift it to a real interval of the same length before rounding. Rounding outwards to the \(1/g\)-grid produces a grid arc \(G\supset A\) of length \(L_G\le\ell+2/g<1-\epsilon+2/g\). The choice of \(g\) gives \(2/g<\epsilon\), so \(L_G<1\). The remaining \(M'\) samples, after deletion of the first \(L\) indices, still hit \(G\) more than \(M(\ell+\epsilon)-L\) times. Hence the remaining average of \(\mathbf{1}_G\) is strictly larger than \((M(\ell+\epsilon)-L)/(M-L)\). The comparison
\[
\frac{M(\ell+\epsilon)-L}{M-L}\ge\ell+\epsilon-\alpha_{\mathrm{loss}}
\]
holds because \(\alpha_{\mathrm{loss}}<\epsilon\le\ell+\epsilon\), which follows from the excess budget. Therefore the remaining average of \(\psi_G\) is strictly larger than
\[
L_G+\epsilon-\alpha_{\mathrm{loss}}-\frac2g-\eta_{\mathrm{leak}}.
\]
The budget \eqref{eq:excess-budget} therefore yields a remaining \(\psi_G\)-average strictly larger than \(\widetilde p_G+\epsilon_1\). Set \(\tau_G=\widetilde p_G+\epsilon_1\). The length restriction gives \(\widetilde p_G<\tau_G<1\).

On the event that the remaining average of \(\psi_G\) is at least \(\tau_G\), the tilt
\[
\theta_G=\log\frac{\tau_G(1-\widetilde p_G)}{\widetilde p_G(1-\tau_G)}>0
\]
and the elementary bound \(e^{\theta_G y}\le 1+(e^{\theta_G}-1)y\) for \(y\in[0,1]\) give
\[
\exp(\theta_G\tau_G M')
\le\prod_{n=L}^{M-1}\Bigl(1+(e^{\theta_G}-1)\psi_G(\beta^n x)\Bigr)
=: \mathcal{M}_{G,\beta}(x).
\]
Expand each factor as a trigonometric polynomial of degree at most \(K\). Lemma 2.1 and \(\beta\ge 2K+2\) identify the constant term as
\[
\beta_{G,0}=\bigl(1+(e^{\theta_G}-1)\widetilde p_G\bigr)^{M'}
=\exp\bigl(\theta_G\tau_G M'-M' D_{\mathrm{KL}}(\tau_G\|\widetilde p_G)\bigr).
\]
Every non-zero frequency vector produces an integer frequency of absolute value at least \(\frac12\beta^L\). The \(\ell^1\) coefficient mass of one factor is at most \(1+(e^{\theta_G}-1)(2K+1)\). Taking \(C_0\) to be the maximum of this quantity over the finitely many admissible grid arcs, and \(\theta_{\max}\) the corresponding maximum tilt, one obtains
\[
\bigl|\mathbb{E}_\mu[\mathcal{M}_{G,\beta}]-\beta_{G,0}\bigr|
\le C_0^{M'}\,T\Bigl(\tfrac12\beta^L\Bigr).
\]
On the event that the remaining average is at least \(\tau_G\), Markov's inequality gives
\[
\mu\le\exp(-\theta_G\tau_G M')\,\mathbb{E}_\mu[\mathcal{M}_{G,\beta}]
\le\exp(-\theta_G\tau_G M')\Bigl(\beta_{G,0}+C_0^{M'}T\bigl(\tfrac12\beta^L\bigr)\Bigr).
\]
The identity \(\exp(-\theta_G\tau_G M')\beta_{G,0}=\exp\bigl(-M'D_{\mathrm{KL}}(\tau_G\|\widetilde p_G)\bigr)\) and the comparison \(D_{\mathrm{KL}}(\tau_G\|\widetilde p_G)\ge I(\epsilon_1)\) bound the main term by \(\exp(-I(\epsilon_1)M')\). The Fourier hypothesis \eqref{eq:fourier-beat-strong} and the bound \(\exp(-\theta_G\tau_G M')\le 1\) make the error term at most \(\exp(-I(\epsilon_1)M')\) as well. Each admissible grid arc therefore contributes at most \(2\exp(-I(\epsilon_1)M')\). There are at most \(g^2\) grid arcs. A union bound finishes the proof.

The same expansion applies verbatim to a sequence \(\psi_G(\beta^n y)\) with \(y=y(x)\), provided every non-zero frequency of the product, read in the original variable \(x\), has absolute value at least \(\frac12\beta^L\). \(\square\)

The rest of the lower-bound arguments only check the numerical hypotheses of Lemma 2.2 and sum the resulting tails.

### 2.4 Residue-class comparison

**Lemma 2.3.** Let \(b\ge 2\), \(k\ge 1\), \(B=b^k\), and \(N\ge k\). For \(0\le r<k\) write \(N_r=\#\{0\le n<N:n\equiv r\pmod k\}\) and \(y_r=\{b^r x\}\). Then
\[
D_N(x;b)\le\max_{0\le r<k}D_{N_r}(y_r;B),
\qquad
D_N^\star(x;b)\le\max_{0\le r<k}D_{N_r}^\star(y_r;B).
\]

*Proof.* The samples with indices congruent to \(r\) are exactly \(\{B^j y_r\}_{0\le j<N_r}\). For any arc \(J\),
\[
\frac1N\sum_{n=0}^{N-1}\mathbf{1}_J(\{b^n x\})-|J|
=\sum_{r=0}^{k-1}\frac{N_r}N\Biggl(\frac1{N_r}\sum_{j=0}^{N_r-1}\mathbf{1}_J(\{B^j y_r\})-|J|\Biggr).
\]
The absolute value of the left-hand side is therefore at most \(\max_r D_{N_r}(y_r;B)\). The star statement uses initial intervals only. \(\square\)

If \(y=\{b^r x\}\) and \(\nu_r\) is the law of \(y\) under \(\mu\), then \(\widehat{\nu_r}(\xi)=\widehat{\mu}(b^r\xi)\), so the Fourier tail of \(\nu_r\) is at most the Fourier tail of \(\mu\). Equivalently, one may expand the exponential moment in the original variable \(x\): the frequency attached to a mode of \(\psi_G(B^j y_r)\) is an integer multiple of \(b^{r+jk}\), hence is at least as large as the corresponding frequency in the \(y\)-variable.

---

## 3. Question 1: lower law under polynomial Fourier decay

Assume throughout this section that \(T(H)\le C_\mu H^{-\sigma}\) for all \(H\ge 1\), with some constants \(C_\mu<\infty\) and \(\sigma>0\).

### 3.1 Parameter choice for a fixed pair \((\epsilon,\lambda)\)

Fix \(\epsilon\in(0,1)\) and \(\lambda\in(0,I(\epsilon))\). Choose \(\alpha\in(0,1/4)\) small enough that \(\lambda/(1-\alpha)<I(\epsilon)\). Choose \(\epsilon_1\in(0,\epsilon)\) with
\[
\frac{\lambda}{1-\alpha}<I(\epsilon_1)<I(\epsilon).
\]
Feed \((\epsilon,\epsilon_1)\) into Lemma 2.2 and obtain \(g,\delta,K,C_0\). The excess budget of Lemma 2.2 holds as soon as the discarded fraction is at most \(\alpha\), because the grid, taper, and leakage losses were each allocated a share of \(\epsilon-\epsilon_1\), and \(\alpha\) may be reduced so that \(\alpha\le(\epsilon-\epsilon_1)/5\).

Choose
\[
A>\frac{\log C_0+I(\epsilon_1)+1}{\sigma}
\]
and set
\[
B_*=\max\bigl(2K+2,\ \lceil\exp(A/\alpha)\rceil\bigr).
\]
For an integer base \(\beta\ge B_*\) and a length \(M\), define the discard length
\[
L(\beta,M)=\max\Bigl(1,\ \Bigl\lceil\frac{AM}{\log\beta}\Bigr\rceil\Bigr).
\]
The lower bound \(\beta\ge B_*\ge\exp(A/\alpha)\) forces \(AM/\log\beta\le\alpha M\), so \(L(\beta,M)\le\alpha M\) for every \(M\ge M_0(\alpha)\). Lemma 2.1 then gives a frequency at least \(\frac12\beta^{L(\beta,M)}\ge\frac12\exp(AM)\). Polynomial decay yields
\[
T\Bigl(\tfrac12\beta^{L(\beta,M)}\Bigr)
\le C_\mu 2^\sigma\exp(-\sigma AM).
\]
The remaining length satisfies \(M'\ge(1-\alpha)M\), so
\[
C_0^{M'}T\Bigl(\tfrac12\beta^{L(\beta,M)}\Bigr)
\le C_\mu 2^\sigma\exp\bigl(M\log C_0-\sigma AM\bigr)
\le\exp\bigl(-I(\epsilon_1)M\bigr)
\]
for all \(M\ge M_1(C_\mu,\sigma,A,C_0,\epsilon_1)\), by the choice of \(A\). The stronger comparison \eqref{eq:fourier-beat-strong} holds after increasing \(M_1\) if necessary, because \(M'\ge(1-\alpha)M\) and \(I(\epsilon_1)M'\le I(\epsilon_1)M\). Lemma 2.2 therefore supplies \(M_*\) such that for every \(M\ge M_*\) and every integer \(\beta\ge B_*\),
\begin{equation}
\label{eq:large-base-poly}
\mu\bigl\{D_M(\,\cdot\,;\beta)>\epsilon\bigr\}
\le 2g^2\exp\bigl(-I(\epsilon_1)(1-\alpha)M\bigr).
\end{equation}
The same bound holds for every pushforward \(\nu_r\) arising from a residue class, because those pushforwards have Fourier tails dominated by \(T\).

### 3.2 Small bases by blocking

Now fix an integer \(b\) with \(2\le b<B_*\). Let \(k=k(b)\) be the least integer such that \(b^k\ge B_*\), and set \(B=b^k\). Then \(k\le k_{\max}:=\lceil\log B_*/\log 2\rceil\), a constant. For \(N\ge 2k k_{\max}\) one has \(N_r\ge\lfloor N/k\rfloor\ge N/(2k)\) for every residue \(r\). If \(D_N(x;b)>\epsilon\), Lemma 2.3 produces a residue \(r\) with \(D_{N_r}(y_r;B)>\epsilon\). Applying \eqref{eq:large-base-poly} to the pushforward of \(\mu\) under \(x\mapsto\{b^r x\}\), at base \(B\ge B_*\) and length \(N_r\), gives
\begin{equation}
\label{eq:small-base-poly}
\mu\bigl\{D_N(\,\cdot\,;b)>\epsilon\bigr\}
\le 2k g^2\exp\Bigl(-I(\epsilon_1)(1-\alpha)\frac{N}{2k}\Bigr)
\end{equation}
for all large \(N\). The right-hand side is exponentially small in \(N\).

### 3.3 Union bound, persistence, and one full-measure set

The choice of \(\epsilon_1\) and \(\alpha\) gives \(c:=I(\epsilon_1)(1-\alpha)>\lambda\). Combining \eqref{eq:large-base-poly} for \(B_*\le b\le e^{\lambda N}\) with \eqref{eq:small-base-poly} for \(2\le b<B_*\),
\begin{align*}
\sum_{b=2}^{\lfloor e^{\lambda N}\rfloor}
\mu\bigl\{D_N(\,\cdot\,;b)>\epsilon\bigr\}
&\le B_*\cdot 2k_{\max}g^2\exp\Bigl(-c\frac{N}{2k_{\max}}\Bigr)
+2g^2\exp(\lambda N)\exp(-c N)\\
&\le\exp\bigl(-\tfrac12(c-\lambda)N\bigr)
\end{align*}
for all large \(N\). The series over \(N\) converges. By the first Borel--Cantelli lemma, for \(\mu\)-almost every \(x\) there exists \(N_*(x)\) such that for every \(N\ge N_*(x)\) and every integer \(b\) with \(2\le b\le e^{\lambda N}\),
\[
D_N(x;b)\le\epsilon.
\]
Fix such an \(x\) and fix \(N\ge N_*(x)\). For every \(M\ge N\) one has \(e^{\lambda N}\le e^{\lambda M}\), so every base \(b\le e^{\lambda N}\) satisfies \(D_M(x;b)\le\epsilon\). Therefore
\[
P_x(N,\epsilon)\ge\lfloor e^{\lambda N}\rfloor,
\qquad
\liminf_{N\to\infty}\frac{\log P_x(N,\epsilon)}{N}\ge\lambda.
\]
The comparison of Section 1.1 transfers the same liminf lower bound to \(B_x\), \(B_{\mathrm{star},x}\), and \(P_{\mathrm{star},x}\).

Let \(\Omega(\epsilon,\lambda)\) be the corresponding full-\(\mu\)-measure set. Define
\[
\Omega_\mu
=\bigcap_{\substack{r\in\mathbb{Q}\cap(0,1)\\ q\in\mathbb{Q}\cap(0,I(r))}}\Omega(r,q).
\]
Then \(\mu(\Omega_\mu)=1\). Let \(x\in\Omega_\mu\) and let \(\epsilon\in(0,1)\) be arbitrary. For every rational \(r\in(0,\epsilon)\) and every rational \(q\in(0,I(r))\),
\[
\liminf_{N\to\infty}\frac{\log P_x(N,\epsilon)}{N}
\ge\liminf_{N\to\infty}\frac{\log P_x(N,r)}{N}
\ge q,
\]
where the first comparison uses monotonicity of the range in the tolerance. Letting \(q\uparrow I(r)\) and then \(r\uparrow\epsilon\) and using continuity of \(I\), one obtains \(\liminf N^{-1}\log P_x(N,\epsilon)\ge I(\epsilon)\). The other three ranges follow from Section 1.1.

This proves Question 1. The set \(\Omega_\mu\) does not depend on \(\epsilon\) or on the choice of range. No independence of \(\{b^i x\}_{i<N}\) was used: Lemma 2.2 estimates the \(\mu\)-expectation of a deterministic product by its constant Fourier coefficient plus a tail controlled by \(T\).

### 3.4 Why Proposition 5.4(2) does not refute the range law

The measure \(\mu_\gamma\) of Proposition 5.4(2) satisfies \(T(H)\ll H^{-\gamma}\) and
\[
\mu_\gamma\bigl\{D_N(\,\cdot\,;2)>\epsilon\bigr\}\gg\exp\bigl(-(\gamma\log 2)N\bigr).
\]
If \(\gamma\log 2<I(\epsilon)\), no argument that uses only the global decay exponent \(\gamma\) can produce a single-base tail \(e^{-\lambda N}\) at base \(2\) for \(\lambda\in(\gamma\log 2,I(\epsilon))\). The proof above never asks for such a tail. At the fixed base \(2\) it only needs a summable failure probability, which \eqref{eq:small-base-poly} supplies. For bases \(b\ge N^{C}\) one has \(\sigma\log b\to\infty\), so the numerical obstruction \(\sigma\log b<\lambda\) is absent. Finally, \(\mu_\gamma\) is absolutely continuous, so the Lebesgue lower law already holds \(\mu_\gamma\)-almost everywhere; the example constrains a method, not the conclusion of Question 1.

---

## 4. Question 2(a): lower law under a single stretch constant

Assume \(\mathrm{Stretch}(\omega_0)\) for one fixed \(\omega_0>0\). Polynomial decay is not assumed.

### 4.1 Medium and large bases

Fix \(\epsilon\in(0,1)\) and \(\lambda\in(0,I(\epsilon))\), and choose \(\alpha\), \(\epsilon_1\), \(g\), \(\delta\), \(K\), and \(C_0\) exactly as in Section 3.1. Choose
\[
A>\frac{\log C_0+I(\epsilon_1)+2}{\omega_0}.
\]
Let \(C_{\mathrm{poly}}\) be large enough that \(A/C_{\mathrm{poly}}\le\alpha/2\), and consider an integer base \(b\ge N^{C_{\mathrm{poly}}}\) together with a length \(N\). Set
\[
L=\max\Biggl(1,\ \Biggl\lceil\frac{A N\log N}{\log b}\Biggr\rceil\Biggr).
\]
For large \(N\) one has \(b\ge 2K+2\) and \(L\le\alpha N\), because \(\log b\ge C_{\mathrm{poly}}\log N\) and \(A/C_{\mathrm{poly}}\le\alpha/2\). The surviving frequency is at least
\[
\tfrac12 b^L\ge\tfrac12\exp(A N\log N).
\]
Write \(H_N=\frac12\exp(A N\log N)\). Then \(\log H_N\sim A N\log N\) and \(\log\log H_N\sim\log N\), so \(\mathrm{Stretch}(\omega_0)\) gives, for large \(N\),
\[
\log\frac1{T(H_N)}
\ge\omega_0\frac{\log H_N}{\log\log H_N}
\ge\frac{\omega_0 A}{2}N.
\]
The choice of \(A\) yields \(C_0^N T(H_N)\le\exp(-I(\epsilon_1)N)\) for large \(N\). Lemma 2.2 therefore gives
\begin{equation}
\label{eq:medium-stretch}
\mu\bigl\{D_N(\,\cdot\,;b)>\epsilon\bigr\}
\le 2g^2\exp\bigl(-I(\epsilon_1)(1-\alpha)N\bigr)
\end{equation}
uniformly for all integers \(b\) with \(N^{C_{\mathrm{poly}}}\le b\le e^{\lambda N}\). Since \(I(\epsilon_1)(1-\alpha)>\lambda\), the sum of these tails over that range of bases is at most \(\exp\bigl(-\frac12\bigl(I(\epsilon_1)(1-\alpha)-\lambda\bigr)N\bigr)\).

The same estimate applies at every later length \(M\ge N\) after replacing \(N\) by \(M\), which is the form needed for the Borel--Cantelli union over lengths.

### 4.2 Slowly growing bases by logarithmic blocking

It remains to treat \(2\le b<N^{C_{\mathrm{poly}}}\). There are fewer than \(N^{C_{\mathrm{poly}}}\) such bases. Set
\[
k=\lceil\kappa\log N\rceil,
\]
where the constant \(\kappa\ge 1\) will be chosen in a moment, and set \(B=b^k\). For large \(N\) one has \(B\ge 2^{\kappa\log N}\ge 2K+2\). Let \(M_r\sim N/k\) be a residue-class length as in Lemma 2.3. Discard the first
\[
L_r=\lceil\alpha M_r\rceil
\]
samples of that residue class. The discarded fraction is at most \(\alpha+1/M_r\), which fits the budget of Lemma 2.2 for large \(N\) after the original choice of \(\alpha\) is reduced if necessary. The surviving frequency in the original variable \(x\) is at least \(\frac12 B^{L_r}=\frac12 b^{k L_r}\). For large \(N\),
\[
k L_r\ge\frac\alpha2 N,
\qquad
b^{k L_r}\ge 2^{(\alpha/2)N}.
\]
Thus the frequency is at least \(H_N'=\frac12\exp\bigl((\alpha\log 2/2)N\bigr)\). Stretch decay gives
\[
\log\frac1{T(H_N')}
\ge\omega_0\frac{(\alpha\log 2/2)N}{\log N+O(1)}
\ge c_1\omega_0\frac{N}{\log N}
\]
with \(c_1=\alpha\log 2/5\). The remaining subsequence length is \(M_r'\le N/k\le N/(\kappa\log N)\), so
\[
C_0^{M_r'}\le\exp\Biggl(\frac{\log C_0}{\kappa}\frac{N}{\log N}\Biggr).
\]
Choose
\[
\kappa>\frac{2\log C_0}{c_1\omega_0}.
\]
Then \(C_0^{M_r'}T(H_N')\le\exp\bigl(-I(\epsilon_1)M_r'\bigr)\) for large \(N\). Lemma 2.2, applied on each residue class, and a union over the \(k\) classes, give
\begin{equation}
\label{eq:slow-stretch}
\mu\bigl\{D_N(\,\cdot\,;b)>\epsilon\bigr\}
\le 2k g^2\exp\bigl(-c_2 N/\log N\bigr)
\end{equation}
with \(c_2=I(\epsilon_1)(1-\alpha)/(2\kappa)>0\). Summing over the fewer than \(N^{C_{\mathrm{poly}}}\) slow bases produces a quantity \(O\bigl(N^{C_{\mathrm{poly}}+1}\exp(-c_2 N/\log N)\bigr)\), which is summable in \(N\).

The same logarithmic blocking cannot be used all the way up to \(e^{\lambda N}\): the tail \(\exp(-c N/\log N)\) does not beat an exponential number of bases. That is why the threshold \(N^{C_{\mathrm{poly}}}\) is essential. For \(b\ge N^{C_{\mathrm{poly}}}\) the unblocked product has length \(\Theta(N)\) and a genuine \(e^{-c N}\) tail.

### 4.3 Conclusion for the lower law

Adding the two regimes, one obtains
\[
\sum_{N\ge 2}\sum_{b=2}^{\lfloor e^{\lambda N}\rfloor}
\mu\bigl\{D_N(\,\cdot\,;b)>\epsilon\bigr\}<\infty.
\]
The persistence and squeezing argument of Section 3.3 is unchanged. Hence \(\mathrm{Stretch}(\omega_0)\) for a single \(\omega_0>0\) implies the lower law for all four ranges and every real \(\epsilon\in(0,1)\), on one full-\(\mu\)-measure set.

The constant \(\omega_0\) may be arbitrarily small: a smaller stretch constant is compensated by a larger polynomial threshold \(C_{\mathrm{poly}}\) on the medium-base side, and by a larger blocking factor \(\kappa\) on the slow-base side. In that precise sense the lower-law proof uses *some* stretch constant, not every stretch constant.

---

## 5. Question 2(b): matching upper law under every stretch constant

Assume \(\mathrm{Stretch}(\infty)\). The argument is the resonance-variance scheme of GF-663 Theorem 5.3, with every appeal to polynomial decay replaced by a stretch estimate. Independence across bases is not assumed.

### 5.1 Inner test function and late-orbit score

Fix \(\epsilon\in(0,1)\) and \(\lambda>I(\epsilon)\). Choose the auxiliary parameters in the following order. First pick \(p\in(0,1-\epsilon)\) with \(\Phi:=D_{\mathrm{KL}}(p+\epsilon\|p)<\lambda\), and write \(\Delta=\lambda-\Phi>0\). By continuity of the divergence, pick \(\tau\in(p+\epsilon,1)\) and then \(\delta\in(0,p/3)\) so that \(\widetilde p:=p-\frac32\delta\in(p/2,p)\) satisfies
\[
\lambda_0:=D_{\mathrm{KL}}(\tau\|\widetilde p)\le\Phi+\frac\Delta3=\lambda-\frac{2\Delta}3.
\]
Set \(\sigma_0=(\tau-p-\epsilon)/2>0\) and
\[
\eta=\min\Biggl(\frac{\sigma_0}2,\ \sigma_0\exp\Bigl(-\frac{2\lambda+1}{\sigma_0}\Bigr)\Biggr).
\]
Then \(D_{\mathrm{KL}}(\sigma_0\|\eta)>2\lambda\). Finally set \(K=\lceil 1/(\delta\eta)\rceil\).

Let \(g_{\mathrm{in}}\) be the continuous \(1\)-periodic inner trapezoid equal to \(0\) on \([0,\delta/2]\cup[p-\delta/2,1]\), equal to \(1\) on \([\delta,p-\delta]\), and linear on the two ramps. Set \(f=g_{\mathrm{in}}*F_K\). Then \(0\le f\le 1\) and \(\int f=\widetilde p\). If \(t\notin[0,p)\), the distance from \(t\) to the support of \(g_{\mathrm{in}}\) is at least \(\delta/2\), so the same Fejér tail used in Section 2.1 gives \(f(t)<1/((K+1)\delta)\le\eta\).

Set \(N_0=\lfloor\log N\rfloor\), \(N'=N-N_0\), and \(m_{N'}=\lceil\tau N'\rceil\). For \(b\ge 2\) let \(W_b(x)\) be the probability that \(N'\) conditionally independent Bernoulli trials with success probabilities \(f(b^i x)\), \(N_0\le i<N\), produce at least \(m_{N'}\) successes. Then \(0\le W_b\le 1\), and
\[
W_b(x)=\sum_{h\in\{-K,\dots,K\}^{N'}}\alpha_h\,e\Biggl(x\sum_{i=N_0}^{N-1}h_i b^i\Biggr),
\]
with \(\alpha_0=\Pr\bigl(\mathrm{Bin}(N',\widetilde p)\ge m_{N'}\bigr)\) and \(\sum_h|\alpha_h|\le(6K)^{N'}\le(6K)^N\). The coefficient \(\alpha_0\) is an algebraic constant term. It is not an independence assertion about \(\mu\).

For the binomial lower bound, write \(n=N'\) and \(m=m_{N'}\), and set \(q=m/n\). In the binomial expansion of \(1\) with success probability \(q\), the modal term is the largest of \(n+1\) terms, hence at least \(1/(n+1)\). Multiplying by the likelihood ratio that converts success probability \(q\) into \(\widetilde p\) produces
\[
\alpha_0\ge\frac1{n+1}\exp\bigl(-n D_{\mathrm{KL}}(q\|\widetilde p)\bigr).
\]
Since \(q=\tau+O(1/n)\) and \(D_{\mathrm{KL}}(\,\cdot\|\widetilde p)\) is Lipschitz on a compact subinterval of \((\widetilde p,1)\), one has \(n D_{\mathrm{KL}}(q\|\widetilde p)\le n\lambda_0+O(1)\). The parameter order makes \(\lambda_0<\lambda\), so there exists \(\lambda'\in(\lambda_0,\lambda)\) with \(\alpha_0\ge e^{-\lambda' N}\) for all large \(N\).

### 5.2 Passing bases make the score small

Suppose \(D_N^\star(x;b)\le\epsilon\). The number of late indices with \(T_b^i x\in[0,p)\) is at most \(N(p+\epsilon)\). Hence the late hit-count on \([0,p)\) is at most
\[
N(p+\epsilon)=N'(p+\epsilon)+N_0(p+\epsilon).
\]
For large \(N\) one has \(N_0(p+\epsilon)/N'\le\sigma_0\), so this count is at most \(N'(p+\epsilon+\sigma_0)=N'(\tau-\sigma_0)\). If the auxiliary sum is at least \(m_{N'}\ge\tau N'\), at least \(\sigma_0 N'\) successes occur at leakage sites, where \(f\le\eta\). Coupling those trials to independent Bernoulli(\(\eta\)) variables and applying the Chernoff bound therefore yields
\[
W_b(x)\le\exp\bigl(-N'D_{\mathrm{KL}}(\sigma_0\|\eta)\bigr).
\]
The leakage cap was chosen so that \(D_{\mathrm{KL}}(\sigma_0\|\eta)>2\lambda\), hence \(W_b(x)\le e^{-\frac74\lambda N}\) for large \(N\), uniformly in \(x\) and \(b\).

### 5.3 Single-base expectation under stretch decay

Let \(H_N=\lceil e^{\lambda N}\rceil\) and let \(b\in[H_N,2H_N)\cap\mathbb{Z}\). For large \(N\) one has \(b\ge 2K+2\). If \(h\neq 0\), Lemma 2.1 gives
\[
\Biggl|\sum_{i=N_0}^{N-1}h_i b^i\Biggr|
\ge\frac12 b^{N_0}
\ge\frac12\exp\bigl(\lambda N\lfloor\log N\rfloor\bigr).
\]
Write \(H_N^{\mathrm{freq}}=\frac12\exp\bigl(\lambda N\lfloor\log N\rfloor\bigr)\). Then
\[
\bigl|\mathbb{E}_\mu[W_b]-\alpha_0\bigr|
\le(6K)^N T(H_N^{\mathrm{freq}}).
\]
Under \(\mathrm{Stretch}(\infty)\), for every \(\omega>0\) one has \(T(H_N^{\mathrm{freq}})\le\exp\bigl(-\omega\lambda N+o(N)\bigr)\), because \(\log H_N^{\mathrm{freq}}\sim\lambda N\log N\) and \(\log\log H_N^{\mathrm{freq}}\sim\log N\). Choose \(\omega>\bigl(\log(6K)+2\lambda\bigr)/\lambda\). Then
\[
(6K)^N T(H_N^{\mathrm{freq}})\le e^{-2\lambda N}\le\frac14\alpha_0
\]
for large \(N\), and therefore \(\frac34\alpha_0\le\mathbb{E}_\mu[W_b]\le\frac54\alpha_0\).

A *single* stretch constant would also suffice for this fixed-\(\lambda\) comparison. The every-constant hypothesis is used only later, when \(\lambda\downarrow I(\epsilon)\) forces \(K=K(\lambda)\to\infty\).

### 5.4 Near-cancellation and the variance

Choose a cutoff \(\Lambda_N=\exp\bigl(\frac\lambda2 N\log N\bigr)\). Call a pair \((b,c)\in[H_N,2H_N)^2\) *near-resonant* if there exist non-zero late frequency vectors \(h,k\) with
\[
\Biggl|\sum_{i=N_0}^{N-1}h_i b^i+\sum_{j=N_0}^{N-1}k_j c^j\Biggr|<\Lambda_N.
\]
If the pair is not near-resonant, every non-zero combined frequency, including those with one of \(h,k\) equal to zero, has absolute value at least \(\Lambda_N\) for large \(N\). Hence
\[
\bigl|\mathbb{E}_\mu[W_b W_c]-\alpha_0^2\bigr|
\le(6K)^{2N}T(\Lambda_N).
\]
Stretch decay with a sufficiently large constant, available under \(\mathrm{Stretch}(\infty)\), makes the right-hand side at most \(e^{-4\lambda N}\). Combined with the single-base expectation bounds,
\[
\bigl|\mathrm{Cov}_\mu(W_b,W_c)\bigr|\le C e^{-4\lambda N}
\]
for a constant \(C\) independent of \(N\).

If the pair is near-resonant, neither frequency vector can vanish: a one-sided non-zero vector produces a frequency of absolute value at least \(\frac12 H_N^{N_0}\), which exceeds \(\Lambda_N\) for large \(N\). Let \(i\) and \(j\) be the top non-zero indices, and write \(u=|h_i|\), \(v=|k_j|\). The lower-order tails are at most \(K(b^i+c^j)/(H_N-1)\), so
\[
\bigl|h_i b^i+k_j c^j\bigr|
<\Lambda_N+\frac{K}{H_N-1}(b^i+c^j).
\]
For large \(N\) one has \(\Lambda_N\le\frac12 H_N^{N_0-1}\le K(b^i+c^j)/(H_N-1)\), because \(i,j\ge N_0\) and \(b,c\ge H_N\). Thus
\[
\bigl|h_i b^i+k_j c^j\bigr|
<\frac{2K}{H_N-1}(b^i+c^j).
\]
The leading coefficients must have opposite signs: otherwise the left-hand side would be at least \(b^i+c^j\), while \(2K/(H_N-1)<1/2\). Writing \(d=\gcd(u,v)\) and \((u_0,v_0)=(u/d,v/d)\), one obtains
\[
\bigl|u_0 b^i-v_0 c^j\bigr|
<\frac{2K}{H_N-1}(b^i+c^j).
\]
Fix \(b\), \(i\), \(j\), and a coprime pair \((u_0,v_0)\). The displayed inequality confines \(v_0 c^j/(u_0 b^i)\) to an interval \([(1-\theta)/(1+\theta),(1+\theta)/(1-\theta)]\) with \(\theta=O_K(1/H_N)\). Taking logarithms, \(\log c\) lies in an interval of length \(O_K(1/(j H_N))\). Consecutive integers in \([H_N,2H_N)\) have logarithmic spacing at least \(1/(2H_N)\), so at most \(O_K(1+1/j)\) partners \(c\) arise for those data. Summing over \(i,j\in\{N_0,\dots,N-1\}\) and \(u_0,v_0\le 2K\) produces at most \(C_K N^2\) near-resonant partners of a given \(b\), including the diagonal partner \(c=b\).

On a near-resonant pair one still has \(0\le W_b W_c\le W_b\), so \(\mathrm{Cov}_\mu(W_b,W_c)\le\mathbb{E}_\mu[W_b]\le\frac54\alpha_0\).

Let \(\mathcal{B}_N=[H_N,2H_N)\cap\mathbb{Z}\) and \(S_N=\sum_{b\in\mathcal{B}_N}W_b\). Then \(\mathbb{E}_\mu[S_N]\ge\frac34 H_N\alpha_0\) and
\begin{align*}
\frac{\mathrm{Var}_\mu(S_N)}{\bigl(\mathbb{E}_\mu[S_N]\bigr)^2}
&\le O\Biggl(\frac{e^{-4\lambda N}}{\alpha_0^2}\Biggr)
+O_K\Biggl(\frac{N^2}{H_N\alpha_0}\Biggr)\\
&\le O\bigl(e^{-2\lambda N}\bigr)
+O_K\bigl(N^2 e^{-(\lambda-\lambda')N}\bigr).
\end{align*}
The right-hand side is summable in \(N\).

### 5.5 Chebyshev, Borel--Cantelli, and squeezing

Let \(E_N=\{x:D_N^\star(x;b)\le\epsilon\text{ for every }b\in\mathcal{B}_N\}\). On \(E_N\) one has \(S_N\le e^{-\frac74\lambda N}H_N\le\frac12\mathbb{E}_\mu[S_N]\) for large \(N\). Chebyshev's inequality and the variance ratio give \(\mu(E_N)\ll N^2 e^{-(\lambda-\lambda')N}\), which is summable. For \(\mu\)-almost every \(x\), every large \(N\) therefore admits a base \(b_N(x)\in[H_N,2H_N)\) with \(D_N^\star(x;b_N(x))>\epsilon\). Hence
\[
B_{\mathrm{star},x}(N,\epsilon)<2H_N\le 4e^{\lambda N},
\qquad
\limsup_{N\to\infty}\frac{\log B_{\mathrm{star},x}(N,\epsilon)}{N}\le\lambda.
\]
Section 1.1 transfers the bound to the other three ranges.

For the simultaneous statement, intersect the full-measure sets over rational tolerances \(r\in\mathbb{Q}\cap(0,1)\) and rational rates \(q\in\mathbb{Q}\cap(I(r),\infty)\). For a real \(\epsilon\in(0,1)\), squeeze the tolerance from above: if \(r\in\mathbb{Q}\cap(\epsilon,1)\) and \(q>I(r)\), then
\[
\limsup_{N\to\infty}\frac{\log B_{\mathrm{star},x}(N,\epsilon)}{N}
\le\limsup_{N\to\infty}\frac{\log B_{\mathrm{star},x}(N,r)}{N}
\le q.
\]
Let \(q\downarrow I(r)\) and \(r\downarrow\epsilon\), and use continuity of \(I\). This proves the matching upper law under \(\mathrm{Stretch}(\infty)\).

### 5.6 Why a single stretch constant does not close the matching upper law

The preceding fixed-\((\epsilon,\lambda)\) argument needs a stretch constant larger than a multiple of \(\log(6K(\lambda))/\lambda\). In the parameter order of Section 5.1, the gap \(\Delta=\lambda-I(\epsilon)\) controls the admissible taper. As \(\lambda\downarrow I(\epsilon)\) one must take \(\Delta\to 0\), otherwise the binomial rate \(\lambda_0=D_{\mathrm{KL}}(\tau\|\widetilde p)\) cannot drop below \(\lambda\). Then \(\delta\), \(\sigma_0\), and \(\eta\) tend to \(0\) and \(K(\lambda)=\lceil 1/(\delta\eta)\rceil\to\infty\). A single constant \(\omega_0\) therefore serves only those \(\lambda\) for which \(\log K(\lambda)\) remains smaller than a multiple of \(\omega_0\lambda\). The resulting limsup bound is some number strictly larger than \(I(\epsilon)\) once \(\omega_0\) is held fixed and \(\epsilon\) is small enough that \(I(\epsilon)\) is small. The matching law \(\limsup N^{-1}\log R_x(N,\epsilon)\le I(\epsilon)\) for every \(\epsilon\in(0,1)\) is the place where the proof consumes *every* stretch constant.

A fixed test function with \(\lambda\)-independent degree \(K\) would keep the passing-base score below \(e^{-c_f N}\) for a fixed \(c_f\), but the leakage and taper would stay bounded away from zero, so the binomial rate \(\lambda_0\) would stay bounded away from \(I(\epsilon)\). That variant proves a non-sharp upper bound and does not answer Question 2(b).

---

## 6. Exact quantifier and bottleneck table

| Item | Quantifiers | Decay input used by the proof | Bottleneck if the input is weakened |
| --- | --- | --- | --- |
| Question 1, lower law | \(\forall\mu\ \exists\Omega_\mu\ \mu(\Omega_\mu)=1\ \forall x\in\Omega_\mu\ \forall\epsilon\in(0,1)\ \forall R\in\{B,B_{\mathrm{star}},P,P_{\mathrm{star}}\}\) | \(\exists\sigma>0\ \exists C_\mu<\infty\ \forall H\ge 1:\ T(H)\le C_\mu H^{-\sigma}\) | Single-base tails of rate \(I(\epsilon)\) at \(b=2\) need not exist; the proof never requires them. |
| Question 2(a), lower law | Same as Question 1 | \(\exists\omega_0>0:\ \mathrm{Stretch}(\omega_0)\) | For decay slower than every stretch class, e.g. \(T(H)\le\exp\bigl(-(\log H)^\gamma\bigr)\) with \(\gamma<1\), the unblocked product still grows like \(C_0^N\), while blocking shortens the product and produces tails too weak for an exponential union over bases. |
| Question 2(b), upper law | \(\forall\mu\ \exists\Omega_\mu\ \mu(\Omega_\mu)=1\ \forall x\in\Omega_\mu\ \forall\epsilon\in(0,1)\ \forall R:\ \limsup N^{-1}\log R_x(N,\epsilon)\le I(\epsilon)\) | \(\forall\omega>0:\ \mathrm{Stretch}(\omega)\) | As \(\lambda\downarrow I(\epsilon)\) the degree \(K(\lambda)\) tends to infinity. A single stretch constant controls only \(\lambda\) bounded away from \(I(\epsilon)\). |
| Both laws | One set \(\Omega_\mu\), all four ranges, all real \(\epsilon\in(0,1)\) | \(\mathrm{Stretch}(\infty)\) | The upper-law quantifier is the stricter of the two, so the joint threshold is the every-constant stretch condition. |
| Polynomial versus stretch | Polynomial decay uses *some* exponent \(\sigma>0\) and *some* implied constant | Polynomial decay implies \(\mathrm{Stretch}(\infty)\) | Requiring *every* polynomial exponent would be a stronger hypothesis, not a weaker one. |
| Small-base obstruction | Proposition 5.4(2) | Global polynomial decay of exponent \(\gamma\) | Obstructs the inference "Fourier decay \(\Rightarrow\) tail \(e^{-\lambda N}\) at base \(2\)" when \(\gamma\log 2<\lambda\). Compatible with the almost-everywhere range law. |
| Persistence, lower side | \(\forall M\ge N\) | Summable union over lengths \(M\) and bases \(b\le e^{\lambda M}\) | Instantaneous failure probabilities must be controlled at every large length, because \(D_M\) is not monotone in \(M\). |
| Persistence, upper side | Automatic | \(P\le B\) and \(P_{\mathrm{star}}\le B_{\mathrm{star}}\) | An upper bound on an instantaneous range is inherited by the corresponding persistent range. |
| One set for all tolerances | Countable intersection over rational parameters | Continuity and monotonicity of \(I\); monotonicity of ranges in \(\epsilon\) | Lower bounds squeeze the tolerance from below; upper bounds squeeze the tolerance from above. |

---

## 7. Failed proof routes

1. **Transfer of Lebesgue digit independence to \(\mu\).** Digit cylinders are independent only under Lebesgue measure. A singular Fourier-decay measure need not make the maps \(x\mapsto\{b^n x\}\) independent, nor even equidistribute intermediate blocks in the same quantitative way. Every estimate above integrates a deterministic trigonometric polynomial against \(\mu\).

2. **Uniform single-base Borel--Cantelli tails of rate \(I(\epsilon)\).** Proposition 5.4(2) shows that global polynomial decay of exponent \(\gamma\) is compatible with \(\mu\{D_N(\,\cdot\,;2)>\epsilon\}\gg e^{-(\gamma\log 2)N}\). A proof of Question 1 that required \(\mu\{D_N(\,\cdot\,;b)>\epsilon\}\le e^{-\lambda N}\) for every \(b\ge 2\) and some \(\lambda\in(\gamma\log 2,I(\epsilon))\) would already be unavailable for \(\mu_\gamma\). The range law needs that strong tail only after \(\log b\) is large.

3. **Discarding only \(\lfloor\log N\rfloor\) samples at a fixed small base.** After that deletion the first surviving frequency at base \(2\) is only of size \(N^{O(1)}\). The coefficient mass remains exponential in \(N\), so polynomial Fourier decay does not beat the expansion. The repair is either to discard a positive fraction of a blocked orbit whose effective base is large, or to discard \(\Theta(N\log N/\log b)\) samples once \(b\ge N^{C}\).

4. **Blocking with step \(k\asymp\sqrt N\) and then unioning over \(e^{\eta N}\) bases.** The subsequence length is \(\Theta(\sqrt N)\), so the best Chernoff tail produced by Lemma 2.2 is \(\exp(-c\sqrt N)\). Multiplication by \(e^{\eta N}\) diverges. Blocking is used only while the number of bases is polynomial, or while the effective base has already been raised above a fixed threshold and the original length remains \(\Theta(N)\).

5. **Second-moment or Erdős--Turán tails for the exponential range.** Fourier decay of any of the classes considered here gives \(\int\bigl|N^{-1}\sum_{n<N}e(h b^n x)\bigr|^2\,d\mu=O(1/N)\) after a routine off-diagonal estimate. Chebyshev's inequality then yields failure probabilities of order \(1/N\), which are not summable after a union over \(e^{\lambda N}\) bases. Exponential moments are the device that produces exponential tails.

6. **A \(\lambda\)-independent Fejér degree for the sharp upper law.** Freezing \(K\) freezes the taper and the leakage, and the resulting binomial comparison rate stays strictly above \(I(\epsilon)\). Sharpness forces \(K(\lambda)\to\infty\) as \(\lambda\downarrow I(\epsilon)\).

7. **Logarithmic blocking up to \(e^{\lambda N}\) under stretch decay.** The construction of Section 4.2 gives tails \(\exp(-c N/\log N)\). Those tails beat a polynomial number of bases and fail against an exponential number of bases. Medium bases \(b\ge N^{C_{\mathrm{poly}}}\) must be treated at full length.

8. **Davenport--Erdős--LeVeque equidistribution alone.** Under a mild decay hypothesis such as \(T(H)\ll(\log H)^{-1-\delta}\), the criterion yields \(D_N(x;b)\to 0\) for \(\mu\)-almost every \(x\) at each *fixed* base \(b\). That controls every fixed initial segment of bases and does not control bases as large as \(e^{\lambda N}\) at length \(N\).

---

## 8. Scope, labels, and disclaimers

The theorems proved here are metric statements for a Fourier-decay probability \(\mu\). They give no conclusion for any individual named constant, no uniform rate over computable reals, and no assertion that a specific singular Cantor pushforward satisfies the decay hypotheses. Polynomial Fourier decay of the curved middle-thirds images mentioned in GF-663 remains an input of that earlier note; the present argument takes the decay hypothesis as given.

Evidence label for the derivations in this file: paper proof, produced in a blind problem-only investigation. No finite certificate is attached. Finite checks, if performed later, certify only the finite inputs actually evaluated. Cross-model review is not independent human peer review.

The matching two-sided law \(\lim N^{-1}\log R_x(N,\epsilon)=I(\epsilon)\) holds \(\mu\)-almost everywhere, for all four ranges and every \(\epsilon\in(0,1)\), under \(\mathrm{Stretch}(\infty)\), by combining Section 4 or Section 3 with Section 5. Under the weaker single-constant hypothesis \(\mathrm{Stretch}(\omega_0)\), the present proofs give the lower law and a possibly non-sharp upper bound.

---

## 9. Summary of the weakest achieved class

- Polynomial decay of *some* positive exponent: lower law proved; matching upper law already recorded in GF-663 Theorem 5.3.
- Stretch decay with *some* constant \(\omega_0>0\): lower law proved in Section 4.
- Stretch decay with *every* constant \(\omega>0\): matching upper law proved in Section 5, and therefore both laws.
- The exact stopping point of the lower-law argument is the medium-base comparison \(C_0^N T\bigl(\exp(\Theta(N\log b))\bigr)\). The exact stopping point of the matching upper-law argument is the limit \(K(\lambda)\to\infty\) as \(\lambda\downarrow I(\epsilon)\).
