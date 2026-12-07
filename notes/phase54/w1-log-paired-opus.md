# Phase 54 W1-Log · Paired ln 2 heads: the three-node prefix L_q against the Legendre approximants

**Revision R1.** This version repairs every finding of [R1-Log-Astra](r1-log-review-astra.md): `C1`, `M1`–`M6`, all minor items and the nit. The changes are listed one by one in [§11](#11-repair-log-for-r1-log-astra). The headline changes are as follows:

- Proposition 5 is withdrawn and replaced by the correct invariance statement, Proposition 5′.
- The size-only steering test is replaced by an admissible sieve.
- The executed promotion rule now enforces every published clause.
- The verifier digests have changed.

**Lane header.**

1. **Quantified goal.** For infinitely many levels \(m\) (\(q=3^m\)), find a shift \(n\in J_m\cap I_p\) at which the core and remainder words satisfy \((u_n+v_n)\bmod 16\in\{0,1,2,3\}\). This forces a base-4 zero of \(x=\ln 2\) at position \(n+1\) or \(n+2\). Alternatively, find an escape from each of the six two-digit alphabets on arbitrarily late windows, or prove a joint constraint on the whole remainder \(R=x-\alpha_{2,3}\).
2. **Strongest prior result.** Phase 53 W1-L1 / W2-Ex-Log and `BA-243`. The common offset \(\Delta=Pj/M\), with \(M\) squarefree on \((q/10,q]\), preserves every reduced denominator, every pairwise head difference, every exact tail, the fresh-prime lift and \(v_3(Z_q+2)=m+1\). It can still realise any prescribed base-4 string on two-prime bands. A literal head with its actual tail does pin the phase. [W1-L1 §4](../phase53/w1-l1-log2-engine-sol.md#4-a-common-translation-obstruction-with-the-full-denominators) · [W2-Ex-Log §2](../phase53/w2-ex-log-3node-carry-astra.md#2-a-designated-twist-obstruction-for-all-six-alphabets)
3. **First missing implication.** An anchored statement that survives both the full-denominator projection and the carry. A small \(\gcd(d_1,d_2)\) supplies no digit location by itself.
4. **Proposed new input.** Pair \(L_q\) with the Legendre approximant \(S_n\) (`legendre-window`, `linear_legendre(1,2,n)`) at the same shifts, for \(n\in\{q-1,q,q+1,2q\}\). The inputs are the exact 3-adic arithmetic of the central Delannoy numbers \(D_n=P_n(3)\), the Fermat/Lucas band residues of both heads, and the opposite signs of the two errors.
5. **Closest counterexample.** At \(q=27\), the order-\(q\) partner \(S_{27}\) still admits anchored translates \(x+c/54675\) that keep both denominators and whose window digits all lie in a two-letter alphabet (§6). Without anchoring, the pair \((L_{81},S_{80})\) admits exact proxies onto the digits of both \(2/5\) and the `BA-243` irrational control (§5).
6. **Smallest worthwhile success.** A uniform exclusion of the universal-steering translation countermodel across a growing family of windows, together with an implementable engine objective that rejects a former top-ranked card. Both are delivered below (Theorem A and §7). **No new digit inequality for \(\ln 2\) itself on infinitely many levels is proved. `OB-12` and the third recurrent digit remain Open.**

**Evidence key.** Each claim carries one of the labels `Kernel-verified`, `Lean-supported paper proof`, `Paper proof`, `Finite certificate`, `Conditional`, `External input` or `Open`. No claim here is `Kernel-verified` or `Lean-supported paper proof`. Claims also have one of three types:

- type (a): a finite failure of one proxy, which is a finite certificate on one window;
- type (b): a uniform exclusion of a family of proxies, which is a paper proof;
- type (c): an inequality for \(\ln 2\) itself. Only the elementary two-sided bracket qualifies here.

This lane received self-review and one cross-model review (R1-Log-Astra). Neither self-review nor cross-model review is independent human peer review.

---

## 1. The two heads and the coordinator table

Write \(x=\ln 2\), \(q=3^m\), \(\ell_N(z)=\sum_{j\le N}(-1)^{j-1}z^j/j\) and \(L_q=-\ell_q(-1/9)-2\ell_q(-2/27)+4\ell_q(1/9)\) (Phase 53). For the Legendre head put \(b_k=\binom nk\binom{n+k}k\) and \(h_k=\sum_{j\le k}(-1)^{j-1}/j\), and set
\[
D_n=\sum_k b_k=\sum_k\binom nk^2 2^k=P_n(3),\qquad
S_n=\frac{N_n}{D_n},\quad N_n=\sum_{k=0}^n b_k h_k .
\]
**Paper proof (classical).** Integrating the shifted Legendre polynomial against \(1/(1+s)\) gives \(D_n x-N_n=\int_0^1 s^n(1-s)^n(1+s)^{-n-1}\,ds>0\), so \(S_n<x\). By Phase 53, \(L_q>x\). The two heads therefore **bracket \(\ln 2\) from opposite sides**: \(S_n<x<L_q\). This is an inequality of type (c) for \(\ln 2\) itself, but it is elementary. Christoffel's formula \(W_{n-1}(3)=\sum_{k=1}^n D_{k-1}D_{n-k}/k\) gives the equivalent form \(S_n=2W_{n-1}(3)/D_n\), and with it \(\sum_n N_nt^n=2A(t)\int_0^tA(u)\,du\), where \(A(t)=(1-6t+t^2)^{-1/2}\) (**External input**, classical). **Finite certificate.** \(S_n\) equals the engine's `linear_legendre(1,2,n)` for \(n\le40\) and \(n=80,81,82,162\). It equals the Christoffel form for \(n\le40\). Also \(S_n<x\) for \(n<120\).

**Finite certificate (coordinator table, independently reproduced).** The values of \(\gcd(\operatorname{den}L_q,\operatorname{den}S_n)\) for \(n=q-1,q,q+1,2q\) are:

| \(q\) | \(n=q-1\) | \(n=q\) | \(n=q+1\) | \(n=2q\) |
|---|---|---|---|---|
| 9 | 140 | 34020 = 140·3⁵ | 3780 = 140·3³ | 280 = 140·2 |
| 27 | 78278200 | 171194423400 = ·3⁷ | 19021602600 = ·3⁵ | 156556400 = ·2 |
| 81 | 105 bits | ·3⁹ | ·3⁷ | ·2/13 |
| 243 | 340 bits | ·3¹¹ | ·3⁹/13 | ·2/131 |

Here \(78278200=2^3\cdot5^2\cdot7\cdot11\cdot13\cdot17\cdot23\). The prime 19 is missing because \([19L_{27}]_{19}=19/27\equiv0\), so \(L_{27}\) has no pole at 19. The divisor entries have two different origins:

- At \((81,2q)\) and \((243,2q)\) the cancellation is complete: \(13\nmid\operatorname{den}S_{162}\) and \(131\nmid\operatorname{den}S_{486}\).
- At \((243,q+1)\) the cancellation is partial. The prime 13 **does** divide \(\operatorname{den}S_{244}\), but its exponent falls from \(v_{13}(\operatorname{den}S_{242})=2\) to \(v_{13}(\operatorname{den}S_{244})=1\), while \(v_{13}(\operatorname{den}L_{243})=2\).

The verifier checks all three valuations.

## 2. The exact prime-power arithmetic behind the table

The gcd always has the form \(2^{a_n}\,3^{e_n}\,B_q\) divided by sporadic factors, and \(B_q\) involves only primes \(5\le\ell\le q\).

**Primes above \(q\) never occur.** Every prime in \(\operatorname{den}L_q\) other than 2 and 3 is \(\le q\). The primes in \((q,2q]\) do appear in \(\operatorname{den}S_{2q}\) (counts 3, 7, 15, 39 for \(q=9,27,81,243\)), and so do the large Delannoy primes dividing \(D_n\). Neither kind is ever in the gcd. **Only these primes are excluded automatically.** Raising the order to \(2q\) can still *increase* the gcd through the 2-part (\(280>140\) at \(q=9\)), and it can decrease it through sporadic cancellations.

**The 2-part.** Every \(D_n\) is odd, so the 2-part comes from the lcm of the \(h_k\). R1-Log-Astra derives \(v_2(\operatorname{den}S_n)=\max(0,\lfloor\log_2n\rfloor-1)\) (Paper proof, attributed to R1). Order \(2q\) therefore gains one factor of 2 over order \(q-1\). The 2-part does not affect the phase after any shift \(k>\log_2 q\).

**The 3-part is governed by the base-3 digits of \(n\).**

**Proposition 1 (Paper proof; Lucas congruence).** \(D_n\equiv\prod_i D_{n_i}\pmod 3\), where \(n_i\) runs over the base-3 digits of \(n\), and \(D_0=1,D_1=3,D_2=13\). Hence \(3\mid D_n\) if and only if \(n\) has a digit 1. Otherwise \(D_n\equiv1\pmod 3\).
*Proof.* \(D_n\) is the constant term of \(\Lambda^n\), where \(\Lambda=x^{-1}+3+2x\). Over \(\mathbb F_3\), \(\Lambda(x)^3=\Lambda(x^3)\), so \(\Lambda^{3a+r}\equiv\Lambda(x^3)^a\Lambda(x)^r\). For \(r\le2\) the exponents of \(\Lambda^r\) lie in \([-2,2]\), and only the exponent 0 is a multiple of 3. ∎

**Proposition 2 (Paper proof).** For every \(m\ge0\), \(v_3(D_{3^m})=m+1\). For \(m\ge1\), \(v_3(D_{3^m+1})=m\). The proof expands \(2^k=(3-1)^k\). It is unchanged from the reviewed version and is confirmed by R1-Log-Astra's derivation. Both values are also special cases of Shen's theorem below.

**Ternary digit law for \(v_3(D_n)\) (External input).** Let the base-3 digits equal to 1 sit at positions \(s_1<\dots<s_r\). Then
\[
v_3(D_n)=\sum_{i=1}^r(-1)^{r-i}(s_i+1).
\]
This is Zhao Shen's Theorem 2, stated for \(a(n)=\sum_k\binom nk\binom{n+k}k=P_n(3)=D_n\). [Shen, *On a conjecture of J. Shallit about Apéry-like numbers*, arXiv:2112.11135, Theorem 2](https://arxiv.org/abs/2112.11135) · [published version, as cited by R1-Log-Astra: IMRN, doi:10.1093/imrn/rnac047](https://doi.org/10.1093/imrn/rnac047). The top-down pairing rule of the reviewed version is the same formula: a pair contributes \(s_i-s_{i-1}\), and an unpaired lowest 1 contributes \(s_1+1\). The verifier checks that the two forms agree for \(n\le2187\). The reviewed version listed this law as an open conjecture. **It is a published theorem, and the conjecture label is withdrawn.**

**Proposition 3 (Paper proof).** The 3-adic depths of the Legendre denominators are as follows:

- \(v_3(\operatorname{den}S_q)=2m+1\);
- \(v_3(\operatorname{den}S_{q+1})=2m-1\) for every \(m\ge1\) (new: exact);
- \(v_3(\operatorname{den}S_{q-1})\le m-1\) and \(v_3(\operatorname{den}S_{2q})\le m\).

Since \(v_3(\operatorname{den}L_q)=3q+m\) is larger, these are also the 3-exponents of the paired gcds.

*Proof.* \(N_q=\sum_j\frac{(-1)^{j-1}}j\sum_{k\ge j}b_k\). Only \(j=q\) has \(v_3(j)=m\), and its coefficient \(b_q=\binom{2q}q\) is a 3-unit, so \(v_3(N_q)=-m\). For the bounds, use \(v_3(N_n)\ge-\max_{j\le n}v_3(j)\) together with Propositions 1 and 2.

*Order \(q+1\) via Christoffel's recurrence.* Differentiating \(\sum N_nt^n=2A(t)\int_0^tA\) and using \((1-6t+t^2)A'=(3-t)A\) gives the three-term recurrence shared by \(D_n\) and \(N_n\):
\[
(n+1)N_{n+1}=3(2n+1)N_n-nN_{n-1}.
\]
At \(n=q\):

- the first summand has valuation \(1+0+v_3(N_q)=1-m\);
- the second has valuation \(m+v_3(N_{q-1})\ge m-(m-1)=1\), since \(\max_{j\le q-1}v_3(j)=m-1\).

Because \(1-m<1\) for \(m\ge1\) and \(q+1\) is a 3-unit, \(v_3(N_{q+1})=1-m\). Proposition 2 then gives \(v_3(\operatorname{den}S_{q+1})=v_3(D_{q+1})-v_3(N_{q+1})=m-(1-m)=2m-1\). ∎ (This proof is from R1-Log-Astra. The verifier checks the recurrence for \(n<400\) and both summand valuations for \(m\le6\).)

**Finite certificate.** For \(m\le6\), the 3-exponents of \(\operatorname{den}S_n\) at \(n=q-1,q,q+1,2q\) are exactly \(0,\ 2m+1,\ 2m-1,\ 0\). The relation \(v_3(\operatorname{den}S_n)=2v_3(D_n)-1\) when \(3\mid D_n\), and \(0\) otherwise, holds for \(n\le160\). Shen's theorem concerns \(D_n\) and does not give this denominator law. The exact values \(0\) at \(q-1\) and \(2q\) for general \(m\), and the denominator law, remain **Open** (finite support only).

## 3. Band residue laws, including two Legendre laws

Throughout, \([\ell R]_\ell\) is defined only after checking that \(R\) is \(\ell\)-integral after multiplication by \(\ell\), that is, \(v_\ell(\operatorname{den}R)\le1\). It is set to \(0\) when \(\ell\nmid\operatorname{den}R\).

**Paper proof (Phase 53 law, replayed).** For primes \(\ell\in(q/2,q]\) with \(\ell\ge5\), \([\ell L_q]_\ell\equiv19/27\pmod\ell\). This includes residue zero at \(\ell=19\), where \(L_q\) has no pole.

**Proposition 4 (Paper proof).** Let \(\ell\ge5\) be prime.

1. If \(2n/3<\ell\le n\) and \(\ell\nmid D_{n-\ell}\), then \(v_\ell(\operatorname{den}S_n)=1\) and \([\ell S_n]_\ell=2/3\).
2. If \(4q/5<\ell\le q\), \(\ell\ne13\) and \(\ell\nmid D_{2q-2\ell}\), then \([\ell S_{2q}]_\ell=9/13\).
3. **Under the same Delannoy-unit hypotheses**, the pair differences satisfy the following:
   - \([\ell(L_q-S_n)]_\ell=1/27\) for primes \(\ell\in(\max(q/2,2n/3),q]\) with \(\ell\nmid D_{n-\ell}\), where \(n\in\{q-1,q,q+1\}\);
   - \([\ell(L_q-S_{2q})]_\ell=4/351\) for primes \(\ell\in(4q/5,q]\) with \(\ell\ne13\) and \(\ell\nmid D_{2q-2\ell}\).

*Proof.* Lucas's theorem with two base-\(\ell\) digits gives \(\sum_{k\ge\ell}b_k\equiv2D_{n_0}\) and \(D_n\equiv3D_{n_0}\), where \(n=\ell+n_0\). For \(2q=2\ell+n_0\) the digit-1 and digit-2 blocks contribute \(6D_{n_0}\) each, and \(D_{2q}\equiv13D_{n_0}\). Division requires \(D_{n_0}\) to be a unit and, in the second case, \(\ell\ne13\). Finally \(19/27-2/3=1/27\) and \(19/27-9/13=4/351\). ∎ For \(q=3^m\) the prime 13 never lies in \((4q/5,q]\), so no small-prime exception is needed there.

**The hypotheses cannot be dropped (Finite certificate, `M1`).** Without \(\ell\nmid D_{n-\ell}\) the difference law fails at two simple-pole cases:

- \((q,n,\ell)=(27,28,19)\): \(19\mid D_9\); the difference residue is \(1\), while \(1/27\equiv12\pmod{19}\);
- \((243,244,163)\): \(163\mid D_{81}\); the residue is \(152\), while \(1/27\equiv157\pmod{163}\).

Excluding the prime 19 alone does not repair the unhypothesised statement. Every CRT application below uses only primes that satisfy the hypotheses.

**Finite certificate.** For \(q=27,81,243\) the verifier checked the five laws, under their hypotheses and with 19 skipped in the checks, at 35, 110, 14, 68 and 14 instances respectively. The only two primes failing \(\ell\nmid D_{n-\ell}\) are the two listed above. Whether infinitely many band primes divide \(D_{n-\ell}\) is not controlled, which is why the asymptotic survival statement in §5 is **Conditional**.

The *difference* laws \(1/27\) and \(4/351\) are invariant under a common translation. Only the *absolute* laws can detect a translation (§5).

## 4. Matched shifts: both heads at the same Phase 53 shifts

Throughout \(k=2n\) and \(n\in J_m\cap I_p\). For each head \(R\) the verifier records:

- the reduced odd denominator and the actual numerator \(a\) of \(\{2^kR\}=a/d\);
- the signed error \(4^n(R-x)\), using an exact enclosure of \(x\) to \(2^{-1588}\);
- the distance of \(\{2^kR\}\) to \(\tfrac1{16}\mathbb Z\);
- the margin, equal to that distance minus \(|4^n(R-x)|\).

**Finite certificate, \((q,p)=(9,11)\), all 25 matched pairs.** The odd gcds at every shift are \(35,8505,945,35\) for \(S_8,S_9,S_{10},S_{18}\). The column \(t=\lfloor\log_2(1/E)\rfloor\) is the **floor** for the certified upper error bound \(E\), so \(|4^n(R-x)|\le E\le2^{-t}\). The reviewed version printed a ceiling here, which was wrong. "dist" is \(\lfloor2^{32}\cdot\)distance\(\rfloor\).

| n | head | den | num | word | sign | \(t\) | dist |
|---|---|---|---|---|---|---|---|
| 6 | L | 2402063207770905 | 314314451286977 | 2 | + | 21 | 25133570 |
| 6 | S₈ | 9300515 | 1216987 | 2 | − | 28 | 25132306 |
| 6 | S₉ | 460707345 | 60284281 | 2 | − | 33 | 25132316 |
| 6 | S₁₀ | 121461795 | 15893467 | 2 | − | 38 | 25132316 |
| 6 | S₁₈ | 687428691868783865 | 89951126024815777 | 2 | − | 79 | 25132316 |
| 7 | L | ″ | 1257257805147908 | 8 | + | 19 | 100534280 |
| 7 | S₈ | ″ | 4867948 | 8 | − | 26 | 100529226 |
| 7 | S₉ | ″ | 241137124 | 8 | − | 31 | 100529266 |
| 7 | S₁₀ | ″ | 63573868 | 8 | − | 36 | 100529267 |
| 7 | S₁₈ | ″ | 359804504099263108 | 8 | − | 77 | 100529267 |
| 8 | L | ″ | 224904805049822 | 1 | + | 17 | 133701664 |
| 8 | S₈ | ″ | 870762 | 1 | − | 24 | 133681449 |
| 8 | S₉ | ″ | 43133806 | 1 | − | 29 | 133681610 |
| 8 | S₁₀ | ″ | 11371882 | 1 | − | 34 | 133681615 |
| 8 | S₁₈ | ″ | 64360632659484702 | 1 | − | 75 | 133681615 |
| 9 | L | ″ | 899619220199288 | 5 | + | 15 | 2064252 |
| 9 | S₈ | ″ | 3483048 | 5 | − | 22 | 2145113 |
| 9 | S₉ | ″ | 172535224 | 5 | − | 27 | 2144469 |
| 9 | S₁₀ | ″ | 45487528 | 5 | − | 32 | 2144450 |
| 9 | S₁₈ | ″ | 257442530637938808 | 5 | − | 73 | 2144450 |
| 10 | L | ″ | 1196413673026247 | 7 | + | 13 | 8257010 |
| 10 | S₈ | ″ | 4631677 | 7 | − | 20 | 8580453 |
| 10 | S₉ | ″ | 229433551 | 7 | − | 25 | 8577878 |
| 10 | S₁₀ | ″ | 60488317 | 7 | − | 30 | 8577802 |
| 10 | S₁₈ | ″ | 342341430682971367 | 7 | − | 71 | 8577800 |

The core and remainder words \((u,v)\) are \((8,9),(3,4),(14,3),(8,13),(3,4)\). The protected zero shifts are \(n=6,8\). At \(n=6\) the word is \(02_4\), so \(\ln 2\) has a base-4 zero at position 7.

**Finite certificate, \((27,29)\), \((81,83)\) and now \((243,251)\).** At every shift the word of each head equals the word of \(x\). The minimum values of \(\lfloor2^{32}M\rfloor\) over the window are:

- \((27,29)\): 8,803,382 for each of the five heads;
- \((81,83)\): 1,035,226 for each of the five heads;
- \((243,251)\): 4,935,774 for \(L_{243}\) and \(S_{242}\).

These agree **only after taking the floor of \(2^{32}M\)**. The exact margins of \(L_q\) and \(S_{q-1}\) differ, because their errors differ. The protected zero shifts are \(\{18,21\}\) at \(q=27\) and twelve shifts \(\{42,49,50,54,64,67,70,72,73,74,76,82\}\) at \(q=81\). The counts \(2,2,12\) are **Finite certificate**. Each head alone already certifies every word on these windows. The pairing contributes no new digit information there.

## 5. Which countermodels survive

Let \(\mathcal P\) be a packet of heads and \(G\) the odd part of \(\gcd_i\operatorname{den}R_i\). A **translation proxy** is \(y^\sharp=x+\Delta\), with every \(R_i\) replaced by \(R_i+\Delta\).

**Lemma (Paper proof; corrected).**

1. If a proxy keeps the exact tail \(R_1-x\) of one head, then that head moves by exactly \(\Delta=y^\sharp-x\).
2. Every other head moves by the same \(\Delta\) if its tail, or its difference to the first head, is also kept.
3. If in addition every reduced denominator is kept, then \(\operatorname{den}\Delta\) divides \(\operatorname{den}R_i\) for each \(i\), because \(\Delta=(R_i+\Delta)-R_i\). Hence it divides the **full** gcd \(\gcd_i\operatorname{den}R_i\), including its 2- and 3-parts.
4. The 2-part of \(\Delta\) does not affect phases at shifts \(s>\log_2 q\). The window phases of admissible proxies therefore lie in a **subset** of the odd grid \(\{2^sx\}+\tfrac1G\mathbb Z\). They do not fill it.

For example, \(1/9784775\), with \(9784775=5^2\cdot7\cdot11\cdot13\cdot17\cdot23\), cancels the whole \(5^2\) of \(\operatorname{den}S_{26}\) and the factor 11 of \(\operatorname{den}L_{27}\). Adding a dyadic rational cannot restore these odd poles (Finite certificate). The subset bound suffices for Theorem A.

**Proposition 5 is withdrawn (`C1`).** The reviewed version claimed that any rule depending on denominators, gcds, differences, tails, margins *or distinct-word counts* takes the same value on every admissible proxy. That claim is false for the phase-dependent statistics.

**Counterexample (Finite certificate).** Take the pair \((L_{27},S_{26})\), the 14 shifts \(n=15,\dots,28\), and \(\Delta=2/9784775\). Both reduced denominators, the gcd, the difference and both exact tails are preserved. However:

- the number of distinct two-digit base-4 words of the target drops from **11 to 8**;
- at \(n=15\), \(\lfloor2^{32}\operatorname{dist}(\{2^{30}L_{27}\},\tfrac1{16}\mathbb Z)\rfloor\) falls from **74,702,442 to 45,772,075**, while the subtracted error is identical, so the margin changes too.

At \(q=81\), the two steered proxies below reduce the 14 distinct words of \(x\) to **2** (rational control) and **4** (irrational control).

**Proposition 5′ (Paper proof; corrected translation invariance).** The following quantities take the same value on \(x\) and on every admissible proxy:

- the reduced denominators and their gcd;
- every pairwise head difference, including the pair laws \(1/27\) and \(4/351\);
- every exact signed tail \(R_i-x\);
- every statistic computed from these alone. An example is the catalogue clearing margin of the `legendre-window` adapter, which is the precision floor minus the clearing shift: the precision floor is fixed by the denominator and the error.

A rule that depends only on these quantities cannot prove a digit statement that some admissible proxy violates.

Phase-dependent statistics are **not** invariant. These include distinct-word counts, word sets, and distances or margins to digit boundaries. For a rule that uses them, the statistic must be checked on the specific witness proxy. Such statistics can still fail to separate \(x\) from a proxy, as the card in §7 shows.

**Finite certificate (failures of the unanchored pair packet, type (a)).**

- At \(q=27\), take \((L_{27},S_{26})\) and \(M=5\cdot7\cdot11\cdot13\cdot17\cdot23=1956955\). The scan over all of \(M\) is **exhaustive**. It finds \(46,25,58,53,50,60\) admissible nonzero translates whose 15 window digits (\(n=15..28\)) are **contained in** \(\{0,1\},\{0,2\},\{0,3\},\{1,2\},\{1,3\},\{2,3\}\) respectively. Each translate keeps both denominators, and each was re-verified with independent fractions.
- At \(q=81\), for \((L_{81},S_{80})\), steering produced explicit proxies whose digits 43–84 equal those of \(2/5\), and another whose digits equal those of the `BA-243` irrational control. Both keep both denominators, all tails and the difference. Each changes the anchored band residues at 16 primes and fails the literal bracket \(S_{80}<y<L_{81}\).
- At \(q=243\), for \((L_{243},S_{242})\): the odd gcd \(G\) has 334 bits and 50 prime factors. The size-only test of the reviewed version is withdrawn (§7). The rejection is supported instead by an **admissible sieve**, recorded next.

**Finite certificate (fifth-order Bonferroni steering for the unanchored \(q=243\) pair, `M4`).** The ingredients are:

- Each 252-bit cylinder contains at least \(H=\lfloor G/2^{252}\rfloor=3431667939656944756121798\) consecutive phase indices.
- For each prime \(\ell\mid G\), a head of depth exactly \(v_\ell(G)\) forbids one offset class modulo \(\ell\). A deeper head forbids none.
- The number \(r_\ell\) of distinct forbidden classes is \(1\) at \(\ell=19,31\) and \(2\) at the other 48 primes.
- Write \(e_j\) for the elementary symmetric polynomials.

Truncating inclusion–exclusion after the negative fifth-order term gives a lower bound. Each congruence count differs from its length divided by its modulus by less than one per class, so
\[
\#\{\text{admissible indices in the cylinder}\}\ \ge\ \Big\lfloor H\sum_{j=0}^5(-1)^je_j\big((r_\ell/\ell)_\ell\big)\Big\rfloor-\sum_{j=1}^5e_j\big((r_\ell)_\ell\big)
=181051928194749238899299-64705475>1 .
\]
Every 252-bit string is therefore realised by a nonzero admissible offset: **the unanchored \(q=243\) pair steers universally**. The explicit offsets for the two controls are \(c=2^{-252}(h+j)\bmod G\) with \(h=\lfloor G((T+\tfrac12)/4^{126}-2^{252}x)\rfloor\). The least admissible \(j\) is **19 for \(2/5\) and 16 for the irrational control**. Both reproduce the exact control word. Here \(\sum_{\ell\mid G}1/\ell>1/2\), so Phase 53's reciprocal-sum sieve for two heads gives no conclusion. The Bonferroni bound is a separate finite argument for this one pair.

**Conditional (asymptotic survival for the unanchored pair).** Suppose that for all large \(m\), the band primes of \((q/10,q]\) dividing both denominators to depth one carry log-mass greater than \((\ln2+\varepsilon)(p+1)\), and that their reciprocal sum satisfies Phase 53's sieve hypothesis. Then W1-L1's construction carries over to \((L_q,S_{q-1})\). The hypotheses need \(\ell\nmid D_{n-\ell}\) for enough band primes, which is unproved. This statement stays **Conditional**.

**Proposition 6 (Paper proof; a single head is not enough).** Keep only \(L_q\) with Phase 53's anchored data: the reduced denominator, every band residue, and \(Z_q\bmod 3^{m+6}\). The 3-adic proxies \(\Delta=c/3^{3q-6}\) preserve all of this data and steer any window string. *Finite certificate:* an explicit proxy at \(q=81\) realises the \(2/5\) digits 43–84. Its partner \(S_{80}+\Delta\) acquires \(3^{237}\) in its denominator, while \(v_3(\operatorname{den}S_{80})=0\).

## 6. Theorem A: anchored pairs exclude the universal-steering countermodel

**Anchors (corrected, `M2`).** A prime \(\ell\ge5\) dividing the paired gcd is **anchored** if \(\ell^2>\max(q,n)\). Theorem A uses **only the absolute residue \([\ell L_q]_\ell\)** at anchored primes. Because \(\ell^2>q\), every \(j\le q\) with \(\ell\mid j\) satisfies \(v_\ell(j)=1\), so \(v_\ell(\operatorname{den}L_q)\le1\). This makes \([\ell L_q]_\ell\) well defined, and the engine must check this integrality before taking the residue. The partner need not have a simple pole: at \((q,n,\ell)=(27,26,7)\), \(7^2>27\), yet \(v_7(D_{26})=3\), \(v_7(\operatorname{den}S_{26})=4\) and \(v_7(\operatorname{den}L_{27})=1\). There \([7S_{26}]_7\) is undefined and is never used. Put \(G_{\rm free}=3^{v_3(G)}\prod_{5\le\ell,\ \ell^2\le\max(q,n)}\ell^{v_\ell(G)}\).

**Theorem A (Paper proof; uniform exclusion of the universal-steering family, type (b)).** Let \(m\ge3\) and let \(p\) be a prime with \(q<p<4q/3\). The window \(J_m\cap I_p\) then has \((p-1)/2\) shifts, \(n=(p+1)/2,\dots,p-1\). Their overlapping two-digit words cover \((p+1)/2\) digits, that is, \(p+1\) bits.

Consider any \(\Delta\) that keeps both reduced denominators of \((L_q,S_{q-1})\) and every anchored residue \([\ell L_q]_\ell\). Then \(\operatorname{odd}(\operatorname{den}\Delta)\mid G_{\rm free}\), and
\[
G_{\rm free}\le 3^{m-1}\prod_{5\le\ell\le\sqrt q}\ell^{\lfloor\log_\ell q\rfloor}<2^{q+1}\le2^{p+1}.
\]
So the proxies realise fewer window strings than there are cylinders, and universal steering fails on every such window.

The same holds for the partners \(S_q\), \(S_{q+1}\) and \(S_{2q}\). There \(3^{m-1}\) is replaced by \(3^{2m+1}\), by \(3^{2m-1}\) (exact, Proposition 3) and by \(3^m\) respectively, and the threshold becomes \(\max(q,n)\).

*Proof.* By the Lemma, \(\operatorname{den}\Delta\) divides the full gcd. At an anchored \(\ell\), \(v_\ell(G)\le v_\ell(\operatorname{den}L_q)\le1\). A simple \(\ell\)-pole in \(\Delta\) would either change \([\ell L_q]_\ell\) or cancel the pole and change the denominator. So \(\Delta\) is \(\ell\)-integral. The 3-exponent is at most \(m-1\) by Proposition 3, and the 2-part clears at the first shift. For the bound, \(\ell^{v_\ell(G)}\le q\) and there are at most \(\sqrt q/2\) such primes, so \(\log_2G_{\rm free}\le(m-1)\log_23+(\sqrt q/2+1)\log_2q<q+1\). This is checked exactly for \(m=3,\dots,8\). For \(m\ge9\) it follows from \(\log_2q<\sqrt q/4\). ∎

With bit length defined as in the verifier, \(G_{\rm free}<2^{\rm span}\) is equivalent to \(\kappa\ge0\). **Pigeonholing gives no criterion necessary for all contained-in-\(A\) offsets to be absent**, so \(\kappa\) is neither necessary nor sufficient for exhaustive exclusion. Theorem A excludes *steering of every string*. Excluding *each* two-letter alphabet at all large levels remains **Open**.

**Finite certificate (exhaustive exclusion of every anchored proxy on nine displayed pairs).** A DFS over the phase index, run exactly for all six alphabets with no ambiguous leaves, counts the nonzero translates whose window digits are **contained in** \(A\):

| pair | window digits | \(G_{\rm free}\) | translates contained in some \(A\) (6 alphabets) |
|---|---|---|---|
| \(L_{27},S_{26}\) | 15 | 25 | 0 0 0 0 0 0 |
| \(L_{27},S_{27}\) | 15 | 54675 = 25·3⁷ | **2 1 3 2 2 3** (denominator-preserving: 2 1 1 2 1 2) |
| \(L_{27},S_{28}\) | 15 | 6075 | 0 |
| \(L_{27},S_{54}\) | 15 | 175 | 0 |
| \(L_{81},S_{80}\) | 42 | 1225 | 0 |
| \(L_{81},S_{81}\) | 42 | 24111675 | 0 |
| \(L_{81},S_{82}\) | 42 | 2679075 | 0 |
| \(L_{81},S_{162}\) | 42 | 13475 | 0 |
| \(L_{243},S_{242}\) | 126 | 125250125 = 5³7²11²13² | 0 |

R1-Log-Astra independently confirmed the \(q=243\) row by enumerating all 125,250,125 phase classes. **Neither exact control word is realised by a denominator-preserving anchored translate on these nine displayed pairs.** The verifier also counts the literal control cylinders directly. No claim is made for other levels. That *every* nonzero anchored translate escapes every alphabet at every level is **not** proved.

## 7. Engine objective for W1-Hail (Wave II), repaired

**Fields** (all exact):

- `heads`, each with an identity and schedule id. `window` is \((q,p,n_0,n_1)\), with \(s=2n_0\) and `span_bits` equal to the number of window bits.
- `den_i`, and `gcd_odd`.
- `anchors`: the primes \(\ell\ge5\), \(\ell\mid\)`gcd_odd`, \(\ell^2>\max(q,n)\), at which \([\ell L_q]_\ell\) is used, recorded **after** an \(\ell\)-integrality check of \(\ell L_q\).
- `free_modulus`, `free_bits`, and \(\kappa=\)`span_bits`\(-\)`free_bits`.
- `steering_certified` (**replaces** the withdrawn size test \(G\ge48V2^{\rm span}\)). This is the fifth-order Bonferroni lower bound of §5, computed from the forbidden classes \(r_\ell\) of the actual heads. It is true when \(\lfloor H\sum_{j\le5}(-1)^je_j(r_\ell/\ell)\rfloor-\sum_{1\le j\le5}e_j(r_\ell)>1\).
- `avoiding_proxies[A]`: the exhaustive DFS count of admissible nonzero translates whose window digits are contained in \(A\).
- `controls_realized`: the literal control words of \(2/5\) and of the `BA-243` control. These are counted by the exact cylinder-class count, followed by the denominator test.
- `heads_certified`: a positive margin at **every** window shift.

**Why the size test is withdrawn (`M4`, Finite certificate).** Take \(G=3\cdot5\cdot7\cdot11\cdot13\cdot17=255255\) and 16 unit heads \(a_i/G\) whose numerator classes cover every nonzero class modulo each prime. Then \(V=194\) and \(G>48V2^4\). Yet every nonzero \(c\bmod G\) cancels a pole of some head, so no admissible offset exists at all.

**Countermodel-rejection predicate.**

- **REJECT** if any of the following holds: a verified admissible proxy has window digits contained in a two-letter alphabet or equal to a control word; `steering_certified` holds; or `anchors` is empty and \(\kappa\le0\) (the empty-anchor branch).
- **PROMOTE** if all of the following hold: `anchors` is nonempty, \(\kappa\ge8\), all six `avoiding_proxies` are 0, no literal control word is realised, and `heads_certified` holds.
- **UNDECIDED** otherwise.

PROMOTE means "translation countermodel excluded on this window". It is not a digit theorem. **The verifier now executes exactly this predicate (`M5`).** It computes \(\kappa\), the six exhaustive counts, the empty-anchor branch, the literal control cylinders and the margins at every shift through \(q=243\), and it requires the verdict column below.

**Demonstration (Finite certificate).**

| candidate | anchors | free bits | span | κ | decisive clause | verdict |
|---|---|---|---|---|---|---|
| `legendre-window` card `ab002c1f…` (n=18) | none | 60 | 88 | 28 | verified \(\{1,2\}\) proxy | **REJECT** |
| \(L_{81}\) alone, Phase 53 anchors | band | 386 | 84 | −302 | explicit 3-adic proxy (Prop. 6) | REJECT |
| \((L_{81},S_{80})\) unanchored | none | 100 | 84 | −16 | empty-anchor branch; proxies onto both controls | REJECT |
| \((L_{243},S_{242})\) unanchored | none | 334 | 252 | −82 | Bonferroni certificate; empty-anchor branch; control proxies \(j=19,16\) | REJECT |
| \((L_{27},S_{27})\) anchored | yes | 16 | 30 | 14 | admissible contained-in-\(A\) translates (2 1 1 2 1 2) | REJECT |
| \((L_{81},S_{80})\) anchored | yes | 11 | 84 | 73 | six zeros, controls 0, min margin 1,035,226/2³² | **PROMOTE** |
| \((L_{243},S_{242})\) anchored | yes | 27 | 252 | 225 | six zeros, controls 0, min margin 4,935,774/2³² | **PROMOTE** |

**What the card proxy preserves (`M6`, Finite certificate).** The adapter at \(n=18\) with target \(\ln2\) returns the following card:

- \(S_{18}=3811914076838871501/5499429534950270920\);
- clearing shift 3;
- odd denominator \(g=687428691868783865\);
- precision floor 91;
- 28 distinct width-61 words on bits 4–91.

The witness is
\[
\Delta=\frac{440082329556020601}{687428691868783865}.
\]
It preserves the reduced denominator, the signed error \(S_{18}-x\), the precision margin (floor 91, clearing 3) and the **count** of 28 distinct words. The word set changes completely: the two lists of 28 words are disjoint, and their first words are 1257093599134185899 and 1537228672876243557. Digits 2–46 of \(x+\Delta\) are

~~~text
111111111111111112111111222121121211111112111
~~~

They lie in \(\{1,2\}\) and cover bits 3–92, which includes the card's whole span. The witness therefore defeats any ranking by denominator, error, precision margin and word count. It does not touch the card's own certificate of finite digit separation, which remains valid. The adapter stores the actual word list, the approximation and the target enclosure.

The sharper test uses the literal controls on the card's 88 bits over the full cleared grid \(g\). The rational control's bits have exactly one phase class, \(c=228125149560644524\). That class changes \(\operatorname{den}S_{18}\) and has only 4 distinct words. The irrational control's bits have **zero** classes. The exhibited witness uses the same two-letter alphabet but matches neither literal control word.

## 8. Anchored numerator, carry and whole-remainder constraints for ln 2 itself

**CRT decomposition (Paper proof).** For a band prime \(\ell\in(q/2,q]\) with a simple pole, the CRT component of \(\{2^kL_q\}\) at \(\ell\) is \(c_\ell/\ell\), where \(c_\ell=2^k\cdot19\cdot27^{-1}\bmod\ell\). So
\[
\{2^kL_q\}=\Big\{\sum_{\ell}\frac{c_\ell}{\ell}+T^{(3)}_k+T^{\rm small}_k\Big\}.
\]
Here \(T^{(3)}_k\) is the \(3^{3q+m}\)-component, of which only \(m+6\) ternary digits are anchored, and \(T^{\rm small}_k\) collects the primes \(\le q/2\).

For \(S_{q-1}\), the band component is \(2^k\cdot2/3\) only at primes \(\ell\in(2q/3,q]\) with \(\ell\nmid D_{q-1-\ell}\). **The unknown part of \(S_{q-1}\) is not confined to Delannoy primes above \(q\)** (corrected, `M2`). It also contains the small Delannoy prime factors of \(D_{q-1}\), for example \(7,13\mid D_{26}\) and \(7,13,23,31\mid D_{80}\), together with any band prime that violates the unit hypothesis.

The pair satisfies the exact identity
\[
\{2^kL_q\}-\{2^kS_{q-1}\}\equiv2^k(L_q-S_{q-1})\pmod1,\qquad 0<2^k(L_q-S_{q-1})<2^k(E_L+E_S).
\]
The size of \(D_{q-1}\) gives **no** lower bound on any particular *reduced* unknown CRT component, and the reviewed version's claim of such a bound is withdrawn. Phase 53's protected interval suffices once the **whole** phase is located. An equivalence for a single component would need control of all the remaining components. **No new anchored numerator identity, residue restriction or joint carry inequality for \(\ln 2\) itself on infinitely many levels is obtained. This remains Open.** Wave II takes this up in [w2-ex-log-carry-opus.md](w2-ex-log-carry-opus.md).

**Controls (mandatory; every rule tested on \(2/5\) and the `BA-243` control).**

| rule | 2/5 | `BA-243` irrational control | type |
|---|---|---|---|
| invariant data of Prop. 5′ (denominators, gcd, differences, tails, clearing margin) | realised by an explicit proxy at \(q=81\) | realised by an explicit proxy at \(q=81\) | cannot be a digit theorem |
| phase statistics (distinct-word count, boundary margins) | can change under proxies (§5); separation must be checked per witness | same | not invariant; no digit theorem |
| absolute \([\ell L_q]_\ell\) at anchored primes + 3-shallow partner (Theorem A) | not realised on the nine displayed pairs | not realised on the nine displayed pairs | (b) uniform exclusion of universal steering; (a) finite |
| literal two-sided bracket \(S_n<y<L_q\) | excluded (\(2/5<2/3=S_1<S_n\)) | excluded (control \(\le2/3\)) | (c), elementary |
| Prop. 6 single-head 3-adic anchors | realised (explicit 3-adic proxy) | same construction | insufficient alone |

The finite protected shifts in §4 (\(2+2+12\)) are finite measurements and change no benchmark status.

## 9. Open gaps

1. The exact values \(v_3(\operatorname{den}S_{q-1})=0\) and \(v_3(\operatorname{den}S_{2q})=0\) for general \(m\) (finite support for \(m\le6\)). Order \(q+1\) is now proved (\(2m-1\)).
2. The denominator law \(v_3(\operatorname{den}S_n)=2v_3(D_n)-1\). The digit law for \(v_3(D_n)\) is Shen's theorem (External input).
3. Control of band primes with \(\ell\mid D_{n-\ell}\), which the asymptotic unanchored survival statement needs (Conditional).
4. Exhaustive anchored exclusion at all levels. This is not a pigeonhole statement and needs digit information on \(x\).
5. Anchored location of the whole phase at one shift per level. This is equivalent to the Phase 53 conditional, and `OB-12` remains **Open**.

## 10. Exact replay

**Finite certificate.** The [standalone verifier](../../scripts/phase54_w1_log_opus.py) uses only the standard library with exact `int` and `Fraction`. Its embedded AST audit rejects `float` and `complex` literals and constructors, `ast.Div`, `ast.Pow` (and with it every negative-exponent `**`), `assert`, and unsafe names and imports. Its self-test rejects eleven invalid snippets. The \(\ln2\) enclosure was raised to \(2^{-1588}\) so that the signed errors of \(S_{242}\) can be certified at every \(q=243\) shift. Output is ASCII with LF line endings, written through `sys.stdout.buffer`.

~~~sh
python -I -B scripts/phase54_w1_log_opus.py
python -I -B -O scripts/phase54_w1_log_opus.py
~~~

Replay environment: base revision `7e0812e972c416fdc47b9e98d7b6292c8d66d113`, with the verifier as an untracked file, on Windows 11 AMD64 with CPython 3.13.13. Both modes exited 0 with empty stderr and byte-identical stdout: 18,181 bytes, 97 LF lines, no CR. Each run takes about 2 s.

- Script SHA-256 `69dd8c38238b664f7c9a135bd8af024af6c424900c11ae503ff5b5579ab45507`
- Stdout SHA-256 (both modes) `40024806b7c5f39e90125c623f77b555d034cccfdf8e639f6a872c47ee8c8c3f`
- Stderr SHA-256 (both modes, empty) `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855`

The infinite statements are paper arguments: Propositions 1–4, 5′ and 6, and Theorem A. The replay establishes the finite checks within their stated domains. No Hail run, Lean build or engine catalogue query was performed in this lane. The engine card was replicated from the adapter's formula.

## 11. Repair log for R1-Log-Astra

| finding | repair | where |
|---|---|---|
| **C1** Prop. 5 false; lemma imprecise | Prop. 5 withdrawn; Prop. 5′ separates invariant data from phase statistics; \(q=27\) counterexample (11→8 words, 74,702,442→45,772,075) and \(q=81\) (14→2, 14→4) in the verifier; lemma now has full gcd, subset of the odd grid, explicit tail/difference condition, \(1/9784775\) example | §5; verifier `[7]` |
| **M1** Prop. 4(3) lacked unit hypotheses | hypotheses restored in (3) and in the CRT use; failures \((27,28,19)\): 1 vs 12, \((243,244,163)\): 152 vs 157 | §3; `[3]` |
| **M2** partner pole; §8 overstatement | Theorem A anchors only \([\ell L_q]_\ell\) after an integrality check; \((27,26,7)\) valuations \((3,4,1)\); §8 lists small Delannoy primes and drops the size claim | §6, §8; `[3]` |
| **M3** digit law is published; \(q+1\) case provable | Shen Theorem 2 as External input; Christoffel recurrence proof of \(v_3(\operatorname{den}S_{q+1})=2m-1\) (Paper proof) | §2; `[2]` |
| **M4** size steering test invalid | test withdrawn; counterexample \(G=255255\); fifth-order Bonferroni certificate for unanchored \(q=243\); asymptotic claim kept Conditional | §5, §7; `[8]` |
| **M5** executable ≠ published predicate | verifier enforces exact rational `margin > 0` (keeping `floor(2^32 margin)` for display), κ≥8, six exhaustive zeros, empty-anchor branch, literal controls (verifying both `2/5` and `BA-243` on `L_81` alone), and margins at every shift through \(q=243\) | §7; `[8]` |
| **M6** card proxy preserves count, not set | numerator 440082329556020601, digits 2–46, disjoint word sets, literal-control classes (1 non-admissible, 0) | §7; `[8]` |
| minor: \(q=243\) factor 13 | 13 divides \(\operatorname{den}S_{244}\) to exponent 1 (from 2) | §1 |
| minor: \(2q\) gcd claim | only primes above \(q\) are excluded automatically; \(280>140\) at \(q=9\) | §2 |
| minor: shift/bit count, κ | \((p-1)/2\) shifts, \(p+1\) bits; \(G_{\rm free}<2^{\rm span}\iff\kappa\ge0\); no necessary criterion | §6 |
| minor: ceiling → floor; margins after flooring | \(t=\lfloor\log_2(1/E)\rfloor\); equality only of \(\lfloor2^{32}M\rfloor\) | §4 |
| minor: "avoiding" wording; scope | "contained in \(A\)"; nine displayed pairs; \(q=27\) unanchored scan exhaustive for \(M=1956955\) | §5, §6 |
| nit: digits comment; numerator | comment says digits 2–46; numerator printed | verifier `[8]`; §7 |
