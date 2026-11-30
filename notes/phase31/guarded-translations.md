# Entropy and protected words in translated normal orbits

Let \(y\) be normal in base \(b\ge2\). Let \(z\) be a second real, possibly chosen using \(y\). A block of \(r\) guard digits can prevent a carry from \(z\) from reaching a target word of \(y\). We give finite count inequalities, apply them to actual Lambert series, and bound the entropy of the resulting sum and difference. All digits use the canonical expansion and a start at shift \(n\) reads digit \(n+1\).

## 1. A finite guard

Write \(W_L(t,n)=\lfloor b^{n+L}t\rfloor-b^L\lfloor b^nt\rfloor\); write \(C_N(t,w)\) for the number of occurrences of a given word \(w\) at the \(N\) starts \(0,\ldots,N-1\). For \(\sigma=+1\) let \(e=b-1\); for \(\sigma=-1\) let \(e=0\).

**Theorem 1 (kernel-verified).** For every \(q\)-letter word \(w\) and guard length \(r\ge1\),

\[
 C_N(y+\sigma z,w)\ \ge\ C_N(y,w)-C_N(y,we^r)+C_N(z,0^{q+r})-N.
\]

Here \(we^r\) appends \(r\) copies of one digit. All four counts are over the same starts. For a finite delivered prefix one must either read \(q+r-1\) extra symbols or remove the incomplete starts.

**Proof.** Let \(c_n=\lfloor b^n(y+\sigma z)\rfloor-\lfloor b^ny\rfloor-\sigma\lfloor b^nz\rfloor\). For addition \(c_n=0,1\); for subtraction \(c_n=-1,0\). At both endpoints of a block the exact identity is
\[
 W_L(y+\sigma z,n)=W_L(y,n)+\sigma W_L(z,n)+c_{n+L}-b^Lc_n.
\]
Suppose the perturbation has \(q+r\) zero digits. In addition, a carry into the first \(q\) digits would require an all-maximal final \(r\)-digit suffix of \(y\). In subtraction a borrow would require an all-zero suffix there. Otherwise the \(q\)-word is preserved, including at terminating endpoints. Count the source occurrences, discard the blocked suffixes and charge at most one further loss to each failed zero guard. [Lean addition and subtraction bounds](../../NormalityChecker/GuardedTranslations.lean)

**Corollary.** Write \(\ell_m(z)=\liminf_N C_N(z,0^m)/N\). Then
\[
 \liminf_N f_N(y\pm z,w)\ \ge\ b^{-q}(1-b^{-r})+\ell_{q+r}(z)-1.
\]
More generally if the upper density of nonzero digits of \(z\) is at most \(p\), then the upper total variation distance between the empirical \(q\)-word law of \(y\pm z\) and the uniform \(q\)-word law is at most \(\min(1,(q+r)p+b^{-r})\). Indeed an aligned pair of \(q\)-words can differ only at a start having a nonzero perturbation within the \(q+r\) positions or a blocked guard in the normal source. The finite union bound incurs at most \(O((q+r)^2/N)\) when replacing the offset nonzero frequencies by the initial-prefix frequency. The empirical aligned pairs are a coupling, so total variation is bounded by the mismatch fraction. These bounds use only marginal arithmetic estimates.

## 2. An information bound for all limiting distributions

Let \(V_b(t)\) be the set of weak limits of empirical measures of the symbolic digit sequence of \(t\), and \(h(\mu)\) the entropy per digit, in nats, of an invariant measure \(\mu\). All word cylinders are clopen. For each \(\mu\in V_b(y\pm z)\), choose a further subsequence along which the joint digit measures of \(y,z,y\pm z\) converge. Its \(z\)-marginal \(\nu\) belongs to \(V_b(z)\); its \(y\)-marginal is uniform Bernoulli by normality. Stationarity follows from the vanishing endpoint difference on cylinder tests.

**Theorem 2 (paper proof).** For this joining,
\[
 h(\mu)+h(\nu)\ \ge\ \log b .
\]
For length \(L\) and a given pair of output and perturbation words, the finite prefix identity determines the source word modulo \(b^L\) up to the two end-carry possibilities. Hence its conditional entropy is at most \(\log2\). The chain rule gives \(H(Y^L)\le H(X^L)+H(Z^L)+\log2\) on every finite sample, with \(X=y\pm z\). Take the subsequential limit at **fixed** \(L\), then divide by \(L\) and let \(L\) tend to infinity. No independence is used. Bergelson and Downarowicz already use this joining inequality in the proof of Proposition 4.9(a), with symbolic coding in Proposition 4.1. Our finite two-carry proof gives the guard estimates and arithmetic applications below. [Primary source, §4](https://arxiv.org/html/2506.12929v1#S4) [Prior literature and scope](../phase20/literature.md)

Two arithmetic ways to use the inequality are:

1. **Biased perturbation.** In binary, if the upper one-frequency of \(z\) is at most \(p<1/2\), then \(h(\nu)\le H_2(p)\), giving \(h(\mu)\ge\log2-H_2(p)>0\). For every such \(\mu\) its transition probability \(\tau\) obeys \(H_2(\tau)\ge h(\mu)\): the first digit and the successive binary change indicators determine the word. This gives a positive lower transition density on the actual orbit.
2. **Discrepancy without a specified biased word.** If \(D^-(z;b)\ge\delta>0\), then for every \(m\),
   \[
      h(\mu)\ge \frac{2}{m}(\delta-2b^{-m})_+^2 .
   \]
   Indeed bracket each tested interval by unions of \(b\)-adic cells of length \(b^{-m}\) from inside and outside. This bounds its empirical excess or deficit by the \(m\)-word total variation distance plus \(2b^{-m}\). Pinsker's inequality then gives a relative entropy deficit of at least \(2(\delta-2b^{-m})_+^2\) for the \(m\)-word law of \(\nu\). Stationarity gives \(h(\nu)\le H_\nu(Z^m)/m\). In particular the output bound is positive for sufficiently large \(m\). The earlier discrepancy translation identity already bounds discrepancy in terms of the perturbation deficit. The present conclusion is a lower bound on entropy for **every** empirical limit. Positive Shannon entropy does not in general give the corresponding collision-entropy lower bound. [Discrepancy translation theorem GF-05](../../docs/results.md#gf-05)

## 3. Actual arithmetic inputs

Take \(z=E(2^k)=\sum_{j\ge1}(2^{kj}-1)^{-1}\), the ordinary Erdős–Borwein value. GF-36 proves upper binary one-frequency at most \(C/k\), with \(C\le1.339116\). Thus for **every** binary normal \(y\) and every \(k\ge3\) the lower entropy bound applies to \(y+E(2^k)\) and \(y-E(2^k)\). For \(k=3,6,32\) the rigorous lower bounds in nats per digit are respectively \(0.005763,\ 0.162236,\ 0.519375\) rounded down. Examples include \(y=\alpha(2,3)\) and its nonconstant rational polynomial images under ST-11. These statements require no arithmetic independence between the Stoneham and Lambert series. For fixed \(q\), the \(q\)-word laws of the translates approach the uniform law as \(k\to\infty\), in the order \(\lim_{k\to\infty}\limsup_{N\to\infty}\): choose a growing guard with \(r/k\to0\).

For a small-stretch signed example, GF-44 gives upper mass at most \(2(937/3000)\) in the four-bit interval \([3/16,13/16)\) for \(E_+(8)\). The uniform mass is \(5/8\); the deficit is at least \(1/3000\). Directly using this clopen event, Pinsker and Theorem 2 give \(h(\mu)\ge1/18000000\) for every limit law of \(y\pm E_+(8)\). The result concerns the **translated** numbers. Strict binary upper discrepancy for the unshifted signed number remains open.

**Explicit two-bit word law.** GF-93 supplies, for \(k\ge6\),
\(\ell_4(E(2^k))\ge1-(4C-3/(16\pi^2))/k\). Apply Theorem 1 with \(q=r=2\). Every word \(w\in\{00,01,10,11\}\) in every \(y\pm E(2^k)\) has lower frequency at least
\[
   \frac3{16}-\frac{4C-3/(16\pi^2)}{k}.
\]
At \(k=32\) this is **strictly greater than \(331143/16000000=0.0206964375\)**, using \(\pi^2<10\). The numerator estimate and the normal guard frequency are established arithmetic inputs. Normality of \(y\) alone would allow the perturbation \(-y\) for the sum; the zero-word bound on \(z\) alone would allow both summands to be zero. Neither input separately forces all four pairs. The conclusion is a positive frequency bound for the translates, not their normality. [GF-36 transfer](../phase24/dense-digit-mass-and-lambert.md) · [GF-93 estimate](../phase30/arithmetic-applications.md) · [Stoneham polynomial theorem](../../docs/results.md#st-11)

**Using the improved Phase 31 Lambert input.** The all-alignment estimate gives $\ell_{q+r}(E(2^k))\ge1-(q+r+0.436088)/k$ for $k\ge q+r+1$. The same finite guard therefore gives the lower bound $2^{-q}(1-2^{-r})-(q+r+0.436088)/k$ for every length-$q$ word of either translate. For $q=r=2$ this is positive for $k\ge24$ and equals $0.04887225$ at $k=32$. This improvement uses only the stronger zero-word input. [All-alignment theorem](lambert-reciprocal.md)

**Exact checks.** The companion script checks 36,480 signed window identities, including 4,382 guard-preserved occurrences. It computes certified prefixes of the actual positive and negative translates using independent enclosures of the summands, and tests the empirical inequalities at 128, 512 and 2,048 starts. The entropy lower bounds use outward rational logarithms. The asymptotic claims follow from the proofs, independently of the displayed finite counts. [Reproduce](../../scripts/phase31_guarded_translations.py)
