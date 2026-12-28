# Blind index investigation: first discrepancy failure along an arbitrary base list

**Base commit:** `d0402daebb20ddb8d9c2e33dbdec30315055187f`

**Head commit:** `9891ba75ada78ece07e112081a88dc48ce1ebffc` is the first commit of this note. The present file records that hash; a following commit of the same file updates only this line.

This note is a blind, problem-only derivation. The only repository sources consulted were `notes/phase94/Fourier/Lower/README.md`, `notes/phase94/Fourier/Upper/README.md` (together GF-674) and `notes/phase94/FirstFailure/README.md` (GF-678). No other directory, web source, or child investigation was used. The two finite discrepancy evaluations in §2 are exact rational checks of the stated samples; they are not evidence for any limiting assertion. Cross-model review is not independent human peer review.

**Evidence label:** `Paper proof`. Nothing here is kernel-verified or independently human peer-reviewed.

All logarithms are natural. Write \(\mathbb T=\mathbb R/\mathbb Z\), represented by \([0,1)\), and \(e(y)=\exp(2\pi i y)\). For a Borel probability \(\mu\) on \(\mathbb T\) put \(\widehat\mu(h)=\int e(-hx)\,d\mu(x)\) and
\[
T(H)=\sup_{|h|\ge H}\bigl|\widehat\mu(h)\bigr|.
\]
Lebesgue measure has \(T\equiv 0\), hence satisfies every decay hypothesis used below.

---

## 0. Verdict

Let \(\mathcal L=(b_j)_{j\ge 1}\) be a fixed infinite injective list of integer bases \(b_j\ge 2\). No shell-count, monotonicity, or upper growth bound is assumed. For a tolerance \(\varepsilon\in(0,1)\) write \(J_{\mathcal L,x}(N,\varepsilon)\) for the least index \(j\) at which the chosen discrepancy test fails strictly, and \(+\infty\) if no listed base fails. The four variants are instantaneous star, instantaneous extreme, persistent star, and persistent extreme.

**Order is visible in the exact index and invisible in the leading rate.** The exact integer \(J\) depends on the order of \(\mathcal L\). The leading term does not. The precise statement is Theorem 1.

**Theorem 1.** Let \(\mu\) be Lebesgue measure, or any Borel probability on \(\mathbb T\) such that for every \(A>0\) one has \(T(H)\le\exp(-A\sqrt{\log H})\) for all sufficiently large \(H\). Fix an infinite injective list \(\mathcal L\). There is a Borel set \(\Omega_{\mu,\mathcal L}\) with \(\mu(\Omega_{\mu,\mathcal L})=1\) such that for every \(x\in\Omega_{\mu,\mathcal L}\), every real \(\varepsilon\in(0,1)\), and each of the four indices \(J\),
\[
J_x(N,\varepsilon)<\infty
\quad\text{for all sufficiently large }N,
\qquad
\lim_{N\to\infty}\frac{\log J_x(N,\varepsilon)}{N}=I(\varepsilon).
\]
Here \(I(\varepsilon)=\inf_{0<p<1-\varepsilon}D_{\mathrm{KL}}(p+\varepsilon\|p)\) is the Bernoulli entropy rate of GF-674. In particular the leading index is \(\exp\bigl(I(\varepsilon)N+o(N)\bigr)\).

**Exceptional-set quantifiers.**

- The list \(\mathcal L\) is fixed before \(x\) is drawn. The null set may depend on \(\mu\) and on \(\mathcal L\).
- One full-measure set works simultaneously for all four variants and every real tolerance in \((0,1)\).
- The onset \(N_*\) may depend on \(x\), \(\mathcal L\), \(\varepsilon\), and the variant.
- There is no single null set for all lists at once: there are uncountably many injective lists. For any predetermined countable family of lists, the corresponding full-measure sets may be intersected.
- A list chosen after seeing \(x\) is outside the theorem. Such a list can place a currently failing base at index \(1\).

The same rate holds for every such list, including lists with empty dyadic shells, unbounded successive ratios, dense clusters, and non-monotone order. GF-678's shell hypothesis \(H^{\theta+o(1)}\) is not required for the index rate. It remains necessary for the base-value rate \(I(\varepsilon)/\theta\) in that note, which is a different statistic.

No finer window of the form \(\log J=I(\varepsilon)N+O_{\mathrm{Pr}}(1)\) is claimed here. Under Lebesgue measure the unrestricted base location has that finer scale in GF-678, but the present argument identifies only the leading term of the index.

---

## 1. Definitions

Sample \(y_i=\{b^i x\}\) for \(0\le i<N\), with fractional part \(0\) at integers. Thus radix endpoints use the terminating expansion. Intervals are half-open. Extreme discrepancy \(D_N(x;b)\) is the supremum of the absolute sample-minus-length error over ordinary intervals \(0\le u\le v\le 1\). Star discrepancy \(D_N^\star(x;b)\) uses only initial intervals \([0,v)\). Both are Borel, by rational approximation of the endpoints from below. A test passes at error \(\le\varepsilon\) and fails at error \(>\varepsilon\). Equality therefore passes.

For the list \(\mathcal L\) and a fixed test, the instantaneous index \(J(N,\varepsilon)\) is the least \(j\) such that base \(b_j\) fails at length \(N\). The persistent index replaces failure at length \(N\) by failure at some length \(n\ge N\), at the same tolerance. Equivalently, the persistent index at \(N\) is the infimum of the corresponding instantaneous indices over lengths \(n\ge N\). Indeed, if index \(j\) fails at some \(n\ge N\), then the instantaneous index at that length is at most \(j\); conversely, if the instantaneous index at some \(n\ge N\) equals \(j_0\), then that same index fails persistently at \(N\).

Since \(D_N^\star\le D_N\), a star failure is an extreme failure. An upper bound proved by producing a star failure therefore applies to all four variants. A lower bound proved by passage of extreme discrepancy applies to all four variants. Persistence is controlled by the instantaneous statements at all later lengths.

The entropy rate \(I\) is finite, continuous, and nondecreasing on \((0,1)\), with \(I(\varepsilon)\ge 2\varepsilon^2>0\), by GF-674, Fourier lower note, §1.

Injectivity forces \(b_j\to\infty\). For each \(X\) only finitely many integers lie in \([2,X]\), hence only finitely many indices have \(b_j\le X\).

---

## 2. Counterexamples to order invariance of the exact index

The exact index is not a function of the underlying set of bases.

Take \(x=1/5\), \(N=2\), and \(\varepsilon=1/2\). The samples and discrepancies are
\[
\begin{array}{c|c|c|c}
b & \text{samples} & D_2^\star & D_2\\
\hline
2 & 1/5,\ 2/5 & 3/5 & 4/5\\
3 & 1/5,\ 3/5 & 2/5 & 3/5
\end{array}
\]
These values follow from the sorted-sample formulae: for \(z_1\le\cdots\le z_N\),
\[
U=\max_i\bigl(i/N-z_i\bigr),\qquad
V=\max_i\bigl(z_i-(i-1)/N\bigr),
\]
with star discrepancy \(\max(U,V)\) and extreme discrepancy \(U+V\). At tolerance \(1/2\), base \(2\) fails the star test and base \(3\) passes it. The increasing list \(2,3,4,\ldots\) therefore has instantaneous star index \(1\), while the list \(3,2,4,5,\ldots\) has instantaneous star index \(2\).

The same lengths separate the extreme test. Take \(x=1/4\), \(N=2\), and \(\varepsilon=1/2\). Then base \(2\) has samples \(1/4,1/2\) and extreme discrepancy \(3/4>1/2\), while base \(3\) has samples \(1/4,3/4\) and extreme discrepancy \(1/2\), hence passes. The two lists again give extreme indices \(1\) and \(2\).

These are finite evaluations at one point. They refute order invariance of the exact index. They do not refute order invariance of the leading rate. The rest of the note proves that the leading rate is order-invariant, and more strongly that it is the same for every fixed infinite injective list.

Two further lists show why a shell count cannot be inserted silently. The list \(b_j=2^j\) occupies at most one base in each dyadic shell, so GF-678 Theorem 1 does not apply to its set of values. The list \(b_j=2^{2^j}\) has unbounded successive ratios. Theorem 1 nevertheless gives index rate \(I(\varepsilon)\) in both cases. The first failing *base value* on those lists is a different quantity: for powers of one integer, GF-678 Theorem 2 places the first failing exponent at rate \(I(\varepsilon)\), hence the base value itself is doubly exponential.

A last elementary obstruction rules out filling a long prefix with safe bases. At length \(N\), every integer base at most \(\exp(\lambda N)\) will eventually pass, for each fixed \(\lambda<I(\varepsilon)\). There are fewer than \(\exp(\lambda N)\) such integers altogether. In any injective list, a prefix of length \(\exp(\lambda' N)\) with \(\lambda'>\lambda\) therefore contains at least \(\exp(\lambda' N)-\exp(\lambda N)\) bases larger than \(\exp(\lambda N)\). Reordering cannot hide those large bases beyond every index of size \(\exp(\lambda' N)\).

---

## 3. A partner bound for unrestricted pairs

The upper bound needs a second-moment estimate for an arbitrary finite set of large bases. The missing input, relative to GF-674, is a partner count that does not assume a common dyadic shell.

Fix an integer \(K\ge 1\) and a real \(\delta\in(0,1)\). Let \(N\) be large, and put \(s=\lfloor\delta N\rfloor\). Let \(R\) be an integer satisfying \(R>2/\delta+3\). Let \(H\ge\max(4K+2,e)\) be large enough that the estimates below hold, and put \(L=H^{s-1}\).

Let \(\mathrm{BD}(b,K)\) be the set of integers of the form \(\sum_{k\ge 0}e_k b^k\) with finitely many nonzero coefficients and \(|e_k|\le K\). If \(b>2K\), this signed expansion is unique.

**Definition.** Let \(b,c\ge H\) be integers. The ordered pair \((b,c)\) is *near* if there exist nonzero integer rows \((h_i)_{s\le i<N}\) and \((l_i)_{s\le i<N}\), with \(|h_i|\le K\) and \(|l_i|\le K\), such that
\[
\Biggl|\sum_{i=s}^{N-1}h_i b^i+\sum_{i=s}^{N-1}l_i c^i\Biggr|<L.
\]
Otherwise the pair is *far*. The diagonal \(b=c\) is near, by taking the second row to be the negative of the first.

Write \(\xi_b(h)=\sum_{i=s}^{N-1}h_i b^i\). If \(b>2K\) and the row is nonzero, the lowest occupied index \(\ell\) gives \(\xi_b(h)/b^\ell\equiv h_\ell\pmod b\) with \(0<|h_\ell|<b\). Hence \(\xi_b(h)\ne 0\) and \(|\xi_b(h)|\ge b^s/2\). The same holds for \(c\).

**Lemma 2 (partner count).** There exist \(N_0=N_0(K,\delta)\) and \(C=C(K,\delta)\) such that the following holds for every \(N\ge N_0\), every \(H\ge\max(4K+2,N)\), and every integer \(b\ge H\). The number of integers \(c\ge H\) with \(c\ne b\) for which \((b,c)\) is near is at most \(C N^2\).

**Proof.** First, every near partner satisfies \(c<b^R\). Indeed, if a nonzero \(c\)-row witnesses nearness, then \(|\xi_c|\ge c^s/2\). The matching \(b\)-frequency has absolute value at most \(2K b^{N-1}\) for \(b\ge 2\), and the residual is less than \(L\le H^{s-1}\le b^{s-1}\). Thus \(c^s\le 4K b^{N-1}+2b^{s-1}\le 5K b^{N-1}\) for large \(b\). For \(N\ge 2/\delta\) one has \(s\ge\delta N/2\), hence \(N/s\le 2/\delta\) and
\[
c\le(5K)^{1/s}b^{(N-1)/s}\le 2\,b^{2/\delta}
\]
once \(b\ge 5K\). The choice of \(R\) gives \(c<b^R\).

Now fix a near partner \(c\), and fix witnessing rows. The \(c\)-row is nonzero: otherwise \(|\xi_b|<L\), while \(|\xi_b|\ge b^s/2\ge H^s/2>L\). Let \(j\in[s,N)\) be its highest occupied index and let \(v=|l_j|\in[1,K]\). The lower terms of that row have absolute value at most
\[
K\sum_{m=s}^{j-1}c^m\le K\frac{c^j-c^s}{c-1}\le 2K c^{j-1},
\]
the sum being empty if \(j=s\). Writing \(\tau=\xi_c\), one therefore has \(\bigl||\tau|-v c^j\bigr|\le 2K c^{j-1}\). Nearness gives \(\bigl||\tau|-|\xi_b|\bigr|<L\), so
\[
\bigl|v c^j-|\xi_b|\bigr|<L+2K c^{j-1}.
\]
The integer \(A:=|\xi_b|\) belongs to \(\mathrm{BD}(b,K)\). Also \(A\ge|\tau|-L\ge c^s/2-L\ge H^s/4>1\) for large \(H\), and \(A\le 2K b^{N-1}\). Let \(M=\lfloor\log_b A\rfloor\), so \(0\le M<N\) for \(b>2K\).

Let \(t=R+2\), and let \(\sigma_{\mathrm{top}}\) be the truncation of the signed expansion of \(A\) to digit positions \(M,M-1,\ldots,M-t+1\), or to all positions if \(M<t\). Each of those digits lies in \([-K,K]\), so there are at most \((2K+1)^t\) possible truncations for each \(M\). The discarded tail has absolute value at most
\[
K\sum_{k=0}^{M-t}b^k<2K b^{M-t}
\]
when \(M\ge t\), and equals \(0\) otherwise. Consequently
\[
\bigl|v c^j-\sigma_{\mathrm{top}}\bigr|
<\Delta,
\qquad
\Delta:=L+2K c^{j-1}+2K b^{M-t},
\]
with the last summand omitted when \(M<t\).

The quantity \(\Delta\) still depends on the unknown partner. For a fixed tuple \((j,v,M,\sigma_{\mathrm{top}})\) one first localizes \(c\), then replaces \(\Delta\) by a uniform bound on that range.

The truncation determines \(M\) and \(\sigma_{\mathrm{top}}\), while \(A\) itself may still vary inside the discarded tail. When \(M\ge t\), one has \(|A-\sigma_{\mathrm{top}}|<2K b^{M-t}\). Since \(A\ge b^M\) and \(b>4K\), this tail is smaller than \(A/2\), so \(\sigma_{\mathrm{top}}\ge A/2\ge b^M/2\). When \(M<t\), one has \(\sigma_{\mathrm{top}}=A\). Combined with \(|v c^j-A|<L+2K c^{j-1}\), every compatible \(c\) therefore satisfies
\[
\bigl|v c^j-\sigma_{\mathrm{top}}\bigr|
<L+2K c^{j-1}+2K b^{M-t}.
\]
For large \(H\) the right-hand side is smaller than \(\sigma_{\mathrm{top}}/2\), because \(c^{j-1}=o(c^j)\) and \(b^{M-t}=o(b^M)\). Hence \(v c^j\) is comparable to \(\sigma_{\mathrm{top}}\), and every compatible \(c\) lies in
\[
c_-\le c\le c_+,
\qquad
c_-:=\bigl(\sigma_{\mathrm{top}}/(4v)\bigr)^{1/j},
\qquad
c_+:=\bigl(4\sigma_{\mathrm{top}}/v\bigr)^{1/j}.
\]
The ratio \(c_+/c_-\) is bounded by an absolute constant. On this range one has \(L\le c^{j-1}\). For the truncation error, \(A\le 2v c^j\) and \(c\ge H\) give \(M/j\le\log_b c+1\) for large \(H\). Since every near partner satisfies \(c<b^R\), one has \(M/j<R+1\), hence \(M-t<M-R-1\) and
\[
b^{M-t}\le b^{M-M/j}\cdot b^{M/j-t}< c^{j-1}\,b^{R+1-t}\le c^{j-1},
\]
using \(t=R+2\) and \(c^{j-1}\ge b^{M(j-1)/j}/C_0\). Thus \(\Delta\le C_1 K\, c_+^{j-1}\) uniformly on the localized range.

The function \(t\mapsto v t^j\) is strictly increasing on \([H,\infty)\), and
\[
v\bigl((c+1)^j-c^j\bigr)\ge j c^{j-1}.
\]
On the localized range the gap is at least \(j c_-^{j-1}\). The interval of admissible values of \(v c^j\) has length at most \(2C_1 K\, c_+^{j-1}\), so it contains at most
\[
1+\frac{2C_1 K\, c_+^{j-1}}{j c_-^{j-1}}
\le 1+C_2 K
\]
admissible integers \(c\), because \(c_+/c_-\) is bounded.

The partner \(c\) determines some admissible tuple. Summing over \(j<N\), \(v\le K\), \(M<N\), and at most \((2K+1)^{R+2}\) truncations therefore bounds the number of near partners by
\[
N\cdot K\cdot N\cdot(2K+1)^{R+2}\cdot(1+C_2 K).
\]
The exponent \(R+2\) depends only on \(\delta\). This is at most \(C(K,\delta)N^2\). \(\square\)

The same count applies with the threshold \(L\) replaced by any smaller positive number, since nearness becomes more restrictive. It is used below only as an upper bound on the number of exceptional partners.

---

## 4. Lower bound: every subcritical prefix eventually passes

Fix \(\varepsilon\in(0,1)\) and \(0<\lambda<I(\varepsilon)\). The goal is to show that, almost surely, for every sufficiently large \(N\) and every length \(n\ge N\), every index \(j\le\exp(\lambda n)\) passes the extreme test at length \(n\).

Make the auxiliary choices of GF-674, Fourier lower note, §3: a displacement \(d\in(0,\varepsilon)\), a rate \(\rho\in(\lambda,I(d))\), a discarded fraction \(\delta\in(0,\varepsilon-d)\) with \((1-\delta)\rho>\lambda\), and a grid denominator \(g\) with \(2/g<\varepsilon-\delta-d\). Let \(K\) and \(C\) be the resulting degree and coefficient bounds. These choices depend on \(\varepsilon\) and \(\lambda\), and not on the list.

### 4.1. Small bases

Let \(\mathcal S=\{2,\ldots,K\}\). This set is finite. Under the standing Fourier hypothesis, GF-674 Lemma 1 applies already with some positive decay constant, because the every-\(A\) condition includes the existence of one such constant. GF-674 Lemma 5 therefore supplies, for every large integer \(R\), a bound \(U_{\mathcal S}(R)\) tending to \(0\) as \(R\to\infty\) for the probability that some base in \(\mathcal S\) fails the extreme test at some length at least \(R^2\). Choose \(R\) so that this probability is small, and later send \(R\) to infinity. On the complementary event, every base in \(\mathcal S\) passes at every length \(n\ge R^2\).

The indices of those bases in \(\mathcal L\) form a finite set, because the list is injective. They cause no difficulty for the rate: the argument below is applied at lengths large enough that every base in \(\mathcal S\) has already entered its passage regime.

### 4.2. One large base, uniformly in the base

It remains to treat bases \(b>K\). The estimate must be uniform in \(b\), with no upper bound on \(b\).

Fix a length \(n\ge 2/\delta\), and write \(s=\lfloor\delta n\rfloor\) and \(M=n-s\). GF-674 Lemma 2 reduces a strict extreme failure at tolerance \(\varepsilon\) to a strict excess, on the retained block of length \(M\), for one of at most \(g^2\) grid arcs. It is therefore enough to bound the probability of such a block excess.

Choose \(\Lambda>1\) large enough that the two regimes below cover every \(b>K\). The constant \(\Lambda\) will be fixed after \(T_0\) is chosen, and the Fourier constant \(A\) will be chosen after \(\Lambda\).

**Regime \(\log b\le\Lambda n\).** Use the block decomposition of GF-674 Theorem 2. Fix \(T_0>0\) with \(\rho T_0>5\), and put \(u=\log b+\log n\) and \(m_0=\lceil T_0 u\rceil\). If \(M\le m_0\), retain the whole block. If \(M>m_0\), split into blocks of length \(m_0\), appending the remainder to the last block, so every block length lies in \([m_0,2m_0)\). A retained excess forces an excess on some block.

The comparison
\[
\frac{u}{\sqrt{s\log b}}
\le\sqrt{\frac{2}{\delta}}\Biggl(\sqrt{\Lambda}+\frac1{\sqrt{\log 2}}\Biggr)
\]
holds for \(n\ge 2/\delta\) and \(2\le b\le\exp(\Lambda n)\), by the same rearrangement as in GF-674 Theorem 2, with \(\lambda\) replaced by \(\Lambda\). Every block length is at most \(2(T_0+1)u\). Choose one constant
\[
A\ge L_\Lambda\bigl(2(T_0+1)\log C+5\bigr),
\]
where \(L_\Lambda\) is the displayed upper bound. The every-\(A\) hypothesis supplies a threshold \(H_A\). For all large \(n\), one has \(2^s\ge H_A\), hence \(b^s\ge H_A\) for every \(b\ge 2\). The coefficient estimate of GF-674 Theorem 2 then yields, for each block of length \(m\),
\[
C^m T(b^s)\le(bn)^{-5}.
\]
In the split case the entropy term is at most \(e^{-\rho T_0 u}\le(bn)^{-5}\) as well. In the unsplit case the entropy term is \(e^{-\rho M}\). There are at most \(n\) blocks and at most \(g^2\) arcs, so the failure probability of this base is at most
\[
g^2\Bigl(e^{-\rho(1-\delta)n}+2n(bn)^{-5}\Bigr)
\]
in the unsplit case, and at most \(g^2\cdot 2n\cdot 2(bn)^{-5}\) in the split case. In all, for every base with \(K<b\le\exp(\Lambda n)\),
\[
\mu\bigl(D_n(\,\cdot\,;b)>\varepsilon\bigr)
\le C_1\Bigl(e^{-(1-\delta)\rho n}+n^{-4}b^{-5}\Bigr)
\]
with \(C_1\) independent of \(b\) and \(n\).

**Regime \(\log b>\Lambda n\).** Here the same \(T_0\) gives \(m_0\ge T_0\Lambda n\). Choose \(\Lambda>1/T_0\). Then \(m_0>n\ge M\), so the retained sample is a single block. GF-674 Lemma 4 gives failure probability at most
\[
g^2\bigl(e^{-\rho M}+C^M T(b^s)\bigr)
\le g^2\bigl(e^{-(1-\delta)\rho n}+C^n T(b^s)\bigr).
\]
The elementary bound \(\log(b^s)=s\log b>(\delta n/2)\Lambda n\) yields \(\sqrt{\log(b^s)}\ge n\sqrt{\delta\Lambda/2}\). Choose the same Fourier constant \(A\), or a larger one, so that
\[
A\sqrt{\delta\Lambda/2}>\log C+(1-\delta)\rho+1.
\]
For large \(n\) one has \(b^s\ge H_A\), and therefore \(C^n T(b^s)\le e^{-(1-\delta)\rho n}e^{-n}\). Every base with \(\log b>\Lambda n\) consequently satisfies
\[
\mu\bigl(D_n(\,\cdot\,;b)>\varepsilon\bigr)
\le 2g^2 e^{-(1-\delta)\rho n}.
\]
The point of the split is that a short block is unnecessary once \(\log b\) is large: the frequency \(b^s\) is then so large that even the crude coefficient factor \(C^n\) is absorbed by Fourier decay. For bounded \(b\) the same one-block comparison would fail, because \(C^n\) grows exponentially while \(T(2^s)\) decays only like \(\exp(-c\sqrt n)\). Those bases are already in the regime \(\log b\le\Lambda n\), or in the finite set \(\mathcal S\).

### 4.3. Union over a growing prefix

Let \(F_{\mathcal S}\) be the event that some base in \(\mathcal S\) fails the extreme test at infinitely many lengths. Lemma 5 gives \(\mu(F_{\mathcal S})=0\), by sending the cutoff \(R\) to infinity. Off \(F_{\mathcal S}\), every base in \(\mathcal S\) passes at every sufficiently large length.

Let \(E_n\) be the event that some index \(j\le\exp(\lambda n)\) with \(b_j>K\) fails the extreme test at length \(n\). There are at most \(\exp(\lambda n)\) such indices, and the estimates of §4.2 apply to each corresponding base, with no upper bound on its size. Therefore, for large \(n\),
\begin{align*}
\mu(E_n)
&\le C_1 e^{\lambda n}e^{-(1-\delta)\rho n}
+C_1 n^{-4}\sum_{b\ge 2}b^{-5}
+2g^2 e^{\lambda n}e^{-(1-\delta)\rho n}.
\end{align*}
Since \((1-\delta)\rho>\lambda\), the sum \(\sum_n\mu(E_n)\) converges.

By the first Borel–Cantelli lemma, almost surely only finitely many events \(E_n\) occur. Combined with the complement of \(F_{\mathcal S}\), this gives a set of full measure on which there exists \(N_*(x)\) such that for every \(n\ge N_*(x)\), every index \(j\le\exp(\lambda n)\) passes the extreme test at length \(n\). In particular, for every \(n\ge N\ge N_*(x)\), the first \(\lfloor\exp(\lambda N)\rfloor\) indices pass at length \(n\). Both the instantaneous extreme index and the persistent extreme index are therefore larger than \(\exp(\lambda N)\). The same lower bound follows for the two star indices.

This holds for each fixed pair \((\varepsilon,\lambda)\) with \(\lambda<I(\varepsilon)\), off a null set which may depend on that pair, on \(\mu\), and on \(\mathcal L\).

---

## 5. Upper bound: every supercritical prefix eventually fails

Fix \(\varepsilon\in(0,1)\) and \(\lambda>I(\varepsilon)\). The goal is to show that, almost surely, for every sufficiently large \(N\) some index \(j\le\exp(\lambda N)\) fails the star test at length \(N\).

### 5.1. The auxiliary test

Import the tapered trial of GF-674, Fourier upper note, §§2–3, with entropy budget \(\lambda\). Thus there is a trigonometric polynomial \(f\) of some fixed degree \(K\), with values in \([0,1]\), and parameters \(\delta,\tau,\sigma,\eta\), such that the following hold for all large \(N\). Write \(s=\lfloor\delta N\rfloor\) and \(m=N-s\). For each base \(b>K\), let \(W_b(x)\) be the auxiliary probability of at least \(k=\lceil\tau m\rceil\) successes on the retained coordinates. Then \(0\le W_b\le 1\), and star passage at tolerance \(\varepsilon\) implies \(W_b\le e^{-2\lambda N}\). The constant term in the Fourier expansion of \(W_b\) is a binomial probability \(a=a_N\) satisfying \(a\ge e^{-\lambda' N}\) for a fixed \(\lambda'\) with \(I(\varepsilon)<\lambda'<\lambda\). The \(\ell^1\) coefficient norm of \(W_b\) is at most \((6K)^N\).

None of this uses the range of bases. The only base restriction in the construction is \(b>K\), which makes the zero row the unique zero frequency for a single base.

### 5.2. A large threshold inside the prefix

The test cannot be applied usefully to bases that are large in index but only moderately large in value, because the Fourier error is controlled by \(T(b^s)\). Choose \(\gamma\in(0,\lambda)\) small enough that the threshold below is meaningful, and set \(H=\lceil\exp(\gamma N)\rceil\). After the test parameters, including \(K\) and \(\delta\), have been fixed, the Fourier estimates will dictate a lower bound on \(\gamma\) only through the choice of the decay constant \(A\). Any fixed \(\gamma\in(0,\lambda)\) is admissible for the counting step, and \(A\) can then be chosen to match it.

Let \(\mathcal P_N\) be the set of bases \(b_j\) with \(j\le\exp(\lambda N)\) and \(b_j\ge H\). The integers in \([2,H)\) number fewer than \(H\le\exp(\gamma N)+1\). Since the list is injective,
\[
|\mathcal P_N|\ge\exp(\lambda N)-\exp(\gamma N)-1
\ge\tfrac12\exp(\lambda N)
\]
for all large \(N\). Every base in \(\mathcal P_N\) is larger than \(K\) for large \(N\).

### 5.3. Frequencies, far pairs, and near pairs

For \(b\in\mathcal P_N\) and a nonzero row, \(|\xi_b|\ge b^s/2\ge H^s/2\). Put \(L=H^{s-1}\). Then every nonzero single-base frequency is larger than \(L\). Declare a pair from \(\mathcal P_N\) near or far by the definition in §3, with this \(H\) and this \(L\). Lemma 2 applies once \(N\) is large enough that \(H\ge N\), and gives at most \(C(K,\delta)N^2\) near partners for each base, uniformly in the base.

If \(b\ne c\) and the pair is far, every pair of rows other than the double zero row has frequency of absolute value at least \(L\). Indeed, a single nonzero row already has absolute value at least \(H^s/2>L\), and two nonzero rows are covered by the definition of far.

### 5.4. Fourier errors

It is enough to arrange
\[
(6K)^{2N}T(L)\le E_N,
\qquad E_N=e^{-4\lambda N}.
\]
Under Lebesgue measure, \(T\equiv 0\), and the inequality is immediate.

Under the every-\(A\) hypothesis, \(\log L=(s-1)\log H=\delta\gamma N^2+O(N)\). After the test has been fixed, choose one constant \(A\) with
\[
A\sqrt{\delta\gamma}>2\log(6K)+4\lambda.
\]
The hypothesis supplies an onset for this \(A\). For large \(N\) one has \(L\) beyond that onset, and the required comparison follows exactly as in GF-674, Fourier upper note, §5, with the shell parameter \(\lambda\) in that estimate replaced by the present threshold \(\gamma\).

Integrating the expansions, one obtains for every \(b\in\mathcal P_N\)
\[
\bigl|\mathbb E W_b-a\bigr|\le E_N,
\]
and for every far pair
\[
\bigl|\mathbb E(W_b W_c)-a^2\bigr|\le E_N.
\]
The proofs are the triangle inequality and the coefficient bound, as in GF-674. No shell restriction enters those two lines. The shell restriction in GF-674 was used only to count near partners, and Lemma 2 replaces that count.

### 5.5. Variance and a star failure

Let \(S=\sum_{b\in\mathcal P_N}W_b\) and \(M=|\mathcal P_N|\). Then \(\mathbb E S\ge M(a-E_N)\). For large \(N\), \(E_N\le a/4\), so \(\mathbb E S\ge 3Ma/4\).

For a near pair, including the diagonal, \(0\le W_b W_c\le W_b\), hence \(\mathbb E(W_b W_c)\le\mathbb E W_b\le 5a/4\). For a far pair, the covariance differs from \(0\) by at most \(3E_N\), after replacing \(a^2\) by the product of the means at cost \(2E_N\). Lemma 2 bounds the number of ordered near pairs by \(M\bigl(1+C(K,\delta)N^2\bigr)\). Therefore
\[
\mathrm{Var}(S)
\le\tfrac54 M\bigl(1+C(K,\delta)N^2\bigr)a+3M^2 E_N
\]
and
\[
\frac{\mathrm{Var}(S)}{(\mathbb E S)^2}
\le\frac{C_2 N^2}{M a}+\frac{C_2 E_N}{a^2}.
\]
The second term is at most \(C_2\exp\bigl(-(4\lambda-2\lambda')N\bigr)\). The first is at most \(C_2 N^2\exp\bigl(-(\lambda-\lambda')N\bigr)\), because \(M\ge\tfrac12\exp(\lambda N)\) and \(a\ge\exp(-\lambda' N)\). Both series converge.

If every base in \(\mathcal P_N\) passed the star test, then \(S\le M e^{-2\lambda N}<Ma/2\) for large \(N\), hence \(S<\tfrac23\mathbb E S\). Chebyshev's inequality bounds that event by nine times the displayed variance ratio. The first Borel–Cantelli lemma therefore yields, almost surely, that for every large \(N\) at least one base in \(\mathcal P_N\) fails the star test at length \(N\). The corresponding index is at most \(\exp(\lambda N)\).

Thus the instantaneous star index is at most \(\exp(\lambda N)\) for all large \(N\). The instantaneous extreme index is no larger. A star failure at length \(N\) is a persistent star failure at every earlier length, so both persistent indices satisfy the same upper bound at the length \(N\).

Again the null set may depend on \(\varepsilon\), \(\lambda\), \(\mu\), and \(\mathcal L\).

---

## 6. One full-measure set, and the limit

The preceding two sections give, for each fixed rational tolerance \(r\in(0,1)\) and each rational rate on either side of \(I(r)\), a full-measure set on which the corresponding prefix passage or prefix failure holds for all large \(N\). Intersect over the countable collection of rational tolerances, rational rates, and the four variants. The resulting set \(\Omega_{\mu,\mathcal L}\) still has full measure.

Let \(x\in\Omega_{\mu,\mathcal L}\) and let \(\varepsilon\in(0,1)\) be real. Fix \(\eta>0\) small. Continuity of \(I\) gives a rational \(r\in(0,\varepsilon)\) with \(I(r)>I(\varepsilon)-\eta\), and a rational \(\lambda\) with \(I(\varepsilon)-\eta<\lambda<I(r)\). Passage at tolerance \(r\) implies passage at tolerance \(\varepsilon\). On the good set, the extreme prefix of length \(\exp(\lambda n)\) eventually passes at every length \(n\ge N\). Hence
\[
\liminf_{N\to\infty}\frac{\log J_x(N,\varepsilon)}{N}\ge\lambda>I(\varepsilon)-\eta.
\]
For the matching upper bound, choose a rational \(r>\varepsilon\) close enough that \(I(r)<I(\varepsilon)+\eta\), and a rational \(\lambda\) with \(I(r)<\lambda<I(\varepsilon)+\eta\). Failure at tolerance \(r\) implies failure at tolerance \(\varepsilon\). On the good set, some index at most \(\exp(\lambda N)\) eventually fails the star test at tolerance \(r\), hence at tolerance \(\varepsilon\). Therefore
\[
\limsup_{N\to\infty}\frac{\log J_x(N,\varepsilon)}{N}\le\lambda<I(\varepsilon)+\eta.
\]
Letting \(\eta\downarrow 0\) gives the limit \(I(\varepsilon)\). The same comparison of passage and failure under a change of tolerance applies to each of the four variants.

In particular \(J_x(N,\varepsilon)\) is finite for large \(N\), and \(J_x(N,\varepsilon)\to\infty\). The divergence of the index also follows from a softer fact: every fixed finite prefix consists of fixed bases, and GF-674 Lemma 1 gives \(D_n(x;b)\to 0\) for each fixed base, so every fixed prefix eventually passes. The rate statement is stronger, because the prefix length grows with \(N\).

This proves Theorem 1.

---

## 7. What the argument uses from each source

| Source | Role in the present proof |
| --- | --- |
| GF-674, lower note, §§1–4 | Sampling conventions, entropy rate, grid reduction, one-block Fourier bound, and eventual passage of each fixed finite set of bases. |
| GF-674, lower note, Theorem 2 | Short-block estimates when \(\log b=O(N)\). The present lower bound adds a separate one-block estimate for \(\log b\gg N\), and sums over an arbitrary prefix rather than over an initial segment of integers. |
| GF-674, upper note, §§2–5 | Tapered trials, leakage on star passage, the constant term \(a\), and the variance comparison. The shell partner count is replaced by Lemma 2. |
| GF-678, §§1–3 | The distinction between a first failing base value and a first failing index, and the fact that restricted sets need a shell hypothesis when the statistic is the base value. The index needs a count of trials, not a count of values in a shell. |

The finer Lebesgue fluctuations in GF-678 §§4–7 are not inputs. They concern the first failing base among a shell-regular set, and they use exact annihilation of nonzero frequencies by Lebesgue measure at polynomially growing degree. No such claim is made for the index.

---

## 8. Scope

The theorem is an almost-everywhere statement for a fixed list and a fixed measure in the two classes named above. It gives no computable onset, no assertion at a tolerance depending on \(N\), and no conclusion for an individual real number. Finite searches can illustrate order dependence of the exact index, as in §2, and cannot establish the limit.

The leading term \(\log J\sim I(\varepsilon)N\) is compatible with many different base values at the first failure. On the increasing list of all integers \(\ge 2\), the index and the base value differ by one. On the list of successive powers of two, the index is the first failing exponent, while the base value is \(2\) raised to that exponent. Theorem 1 identifies the index in both cases, and in every other fixed injective list.

Cross-model review is not independent human peer review.
