# R1-D2-Pi-Grok · Review of the rational arctangent head for π

**Reviewer:** R1-D2-Pi-Grok (Grok 4.7), cross-provider audit of W1-D2-Pi (Astra xhigh).
**Targets:** [w1-d2-pi-cofactors-astra.md](w1-d2-pi-cofactors-astra.md), [phase57_w1_d2_pi_cofactors_astra.py](../../scripts/phase57_w1_d2_pi_cofactors_astra.py).
**Scope:** The denominator profile, the exact and approximate BA-260 couplings, the fixed-series bound of \(\sqrt n\) classes, the Wave II numerator formulas for \(\pi\) and \(\ln 2\), and the finite certificate for \(D_{192}(\pi;16)\). This is a cross-provider AI review. It is not independent human peer review, and it changes no evidence label, registry entry, or benchmark status.

## Verdict

**Accept with minor fixes.**

One Minor finding. No Critical, Major, or Nit finding. The rational head excludes every nonzero BA-260 class when the signed difference is preserved exactly and the new denominator stays prime to \(Q_n\). A single fixed series retains at most \(\sqrt n\) of those classes on each interval \([N_i,2N_i]\). The carry windows \((-1/4,4/15)\) and \((-1/4,1/4)\) recover the unwrapped numerators. The identity
\[
D_{192}(\pi;16)=\{16^{151}\pi\}-\{16^{72}\pi\}-1/8
\]
is exact, and the value lies in \((65397732/10^9,\ 65397733/10^9)\). \(D^-(\pi;16)<1\) and `OB-07` remain Open.

## Finding

**Minor.** In Corollary 3 the least positive lag-one distance is \(1/g\), while the note displays \(\gcd(g,15)/(2g)\).

Let \(g=\gcd(Q_n,\Lambda_{i-1})\). The surviving classes are the subgroup of multiples of \(1/g\). At lag one their shift contribution is \(\|15v\|\). Every prime factor of \(g\) divides \(Q_n\), and \(Q_n\) is the part of \(\operatorname{lcm}(1,\ldots,n)\) coprime to \(210\), so \(g\) is coprime to \(15\). Multiplication by \(15\) is therefore bijective on the subgroup, the image has order \(g\), and the least positive distance to an integer is \(1/g\). The displayed value \(\gcd(g,15)/(2g)\) is the midpoint of that step. The zero class remains at distance \(0\). The class count does not use this distance: \(g\le\Lambda_{i-1}\le\sqrt{N_i}\le\sqrt n\) on \(N_i\le n\le 2N_i\), so the bound of \(\sqrt n\) classes stands. Every nonzero class is at least \(1/\sqrt{N_i}\) from zero, which is already enough to block a uniform exponential collapse on those classes. The designated phase of \(\pi\) is still free, and the note is right that this estimate does not certify a hit on \(\pi\).

The repair is local. State that the least positive distance is \(1/g\), and keep the zero class at distance \(0\).

## Replay

Local Windows CPython 3.13.13 ran both commands through a binary capture:

```sh
python -I -B scripts/phase57_w1_d2_pi_cofactors_astra.py
python -I -B -O scripts/phase57_w1_d2_pi_cofactors_astra.py
```

Both processes exited 0. Stderr was empty. The two stdout streams are byte-identical and equal to the 561-byte LF transcript in the lane note.

- Script, 13,644 bytes, SHA-256 `2422708c499be005258dd0aefa7124255fe3d1e75de486c3c9d1ba29dd33932a`.
- Stdout, 561 bytes, SHA-256 `8228f296dd5c9a934c5e520692f5869fd6fd68545ae3f48cc7cc85f2bc1b39ab`.
- Stderr, 0 bytes, SHA-256 `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855`.

An independent walk of the source tree found no `ast.Assert`, no `ast.Div`, no `ast.Pow`, and no float or complex constant, name, or attribute. The lane audit’s nine negative controls are the nine constructions named in its source, and the passing run records that all nine were rejected.

The same interpreter recomputed the BBP side of all 192 rows, the exact unwrapped rounding at hexadecimal rows \(0,1,8,16,24,32\), the logarithm rounding at even rows \(2,4,8,16,32,64\), and the ordered fractional parts of \(\{16^n\pi\}\) for \(0\le n<192\) from the BBP tail, separately from the lane’s arctangent box. Those checks agree with the transcript below.

```text
ast_negative_controls=9 tangent_identities=24 protected_terms=768
translation_classes=408 slack_counts=832 masks=11,23,121,253
fixed_stream_nested_mask_comparisons=171
pi_rows=192 nonsplit_rows=177 nonzero_labels=180 max_mask_bits=249
whole_lattice_rows=4 pi_row16_Q_M_v_j=(143, 1119616207470588912911852360666494172625, 740798985866280198129327210199494428312, 10)
log_even_rows=64 nonzero_labels=59 dropped_core_controls=4
D192 plus_rank=49 plus_shift=72 minus_rank=74 minus_shift=151
D192 strict_billionths=(65397732,65397733) independent_cyclic_spans=36864
```

## 1. Denominator profile

For \(q=2^{t+3}P\) the two tangent additions are polynomial identities. With \(a=q/(2q+1)\), \(b=q^2/(3q^2+3q+1)\), \(z=q/(q+1)\) and \(r=1/(2q+1)\),

\[
(a+b)/(1-ab)=z,\qquad (z+r)/(1-zr)=1.
\]

Both products of tangents are strictly less than one, and every argument lies in \((0,1)\), so the principal branch gives \(\pi/4=\arctan a+\arctan b+\arctan r\). The same check with \(a'=q/(3q+1)\) and \(r'=1/(8q+3)\) gives \((a'+r')/(1+a'r')=1/3\), hence \(\ln 2=2(\operatorname{atanh}a'+\operatorname{atanh}r')\). Direct evaluation for every \(1\le q\le 40\) reproduced both identities.

The Taylor length \(m=2\lceil(t+4)/4\rceil\) is even and positive. Integrating the geometric remainder gives \(0<\arctan x-A_m(x)<x^{2m+1}/(2m+1)\) for \(0<x<1\). Since \(a<1/2\) and \(b<1/3\),

\[
4\bigl(\arctan a-A_m(a)+\arctan b-A_m(b)\bigr)<4\cdot 2^{-2m},
\]
and \(4\arctan r<4r<2/q\). The sum of those bounds is strictly less than \(2^{-t}\), because \(2m\ge t+4\) and \(q\ge 2^{t+3}\). The truncated head is strictly less than \(\pi\) because the omitted remainder and \(\arctan r\) are positive. The logarithm truncation is positive as well. Its omitted series at \(a'\) is at most \((a')^{2m+1}/(1-(a')^2)\), and \(\operatorname{atanh} r'<2r'\) for this range of \(r'\). The same comparison \(4\cdot 2^{-2m}+2/q<2^{-t}\) closes that error. BBP and binary-tail enclosures confirmed \(0<\pi-F(P,t)<2^{-t}\) and \(0<\ln 2-F_{\log}(P,t)<2^{-t}\) for every pair \(P\in\{1,2,6,11\}\) and \(t\in\{0,1,2,3,4,5,8\}\).

For each prime \(p\) dividing \(q\), the denominators \(2q+1\) and \(3q^2+3q+1\) are units at \(p\). A retained term of odd index \(d=2k+1\) therefore has valuation at least \(d\,v_p(q)-v_p(d)\). The inequality \(v_p(d)\le d-1\) and \(v_p(q)\ge 1\) give valuation at least \(v_p(q)\), including when \(p\) divides \(d\), when \(p=2\), and when \(P=1\). The reduced numerator of each term is divisible by \(q\), before and after the constant factor \(4\) or \(2\), and the reduced denominator is prime to \(q\). The least common multiple of those denominators is prime to \(P\). The cubic term of \(4A_m(a)\) keeps the full factor \((2q+1)^3\) in its reduced denominator, since that factor is coprime to \(4q^3\). Sample heads with \(P\in\{1,8,143,210\}\) and several \(t\), including the factor \(4\) or \(2\), met this divisibility with no counterexample.

No extra hypothesis enters. Coprimality is proved termwise, so cancellation in the sum cannot introduce a prime of \(P\). The length is linear in \(t+1\), and the integer powers have bit length \(O((t+1)(t+\log(2P)))\).

## 2. Exact exclusion and the square-root bound

\(Q_n\) is the part of \(\operatorname{lcm}(1,\ldots,n)\) coprime to \(210\), with the value \(1\) at \(n=0\). It divides \(Q_m\) whenever \(n\le m\). BA-260 supplies the \(Q_n\) circle classes \(j/Q_n\) that preserve the BBP quotient modulo \(E_n/Q_n\). That description matches the common rough cofactor of the three hexadecimal heads.

Preserve the signed old–new difference exactly, on the line or on the circle, and require the new shift to lie in \(D^{-1}\mathbb Z\) with \(\gcd(D,Q_n)=1\). Then \(j/Q_n\in D^{-1}\mathbb Z\) forces \(Q_n\mid j\). The test sees every prime power in \(Q_n\), so composite order is included. It uses only the first row. For a packet ending at \(n+W\), the choice \(P=Q_{n+W}\) and \(t=4(n+W)+k\) makes the scaled error at offset \(s\le W\) strictly less than \(2^{-k}\), because \(16^{n+s}2^{-t}=2^{4(s-W)-k}\). Taking \(P=E_n\) gives the same conclusion for the full old lattice: the two lattices meet in \(\mathbb Z\). A test supported on a proper subset of the primes of \(Q_n\) deletes exactly those prime powers.

The fixed series is a different statement, and it is correctly weaker. The recursion \(N_1=11\), \(\Lambda_0=1\), \(P_i=Q_{2N_i}\), \(t_i=12N_i+4\), and \(N_{i+1}=\max(2N_i+1,\Lambda_i^2)\) defines one series. The telescoping sum equals \(\pi\) because \(F_i\to\pi\), and the geometric majorant is absolutely convergent. On \(N_i\le n\le 2N_i\),

\[
16^n(\pi-F_i)<2^{4n-12N_i-4}\le 2^{-4N_i-4}.
\]

Partial sums and first differences are inverse triangular operations over \(\mathbb Z\), so the least common multiple of the increment denominators through cut \(k\) equals \(\Lambda_k\). For every \(j\ge i\) and every \(n\le 2N_i\), one has \(Q_n\mid P_j\), hence \(F_j\) is integral at every prime of \(Q_n\). Later cuts therefore satisfy

\[
\gcd(Q_n,\Lambda_k)=\gcd(Q_n,\Lambda_{i-1})\le\Lambda_{i-1}\le\sqrt{N_i}\le\sqrt n.
\]

Hexadecimal scaling multiplies by a power of \(2\). It preserves the odd part of every denominator, and \(Q_n\) is odd, so the number of common circle classes remains at most \(\sqrt n\). The intervals are disjoint and infinite. They may be widely spaced, as the note says. The eighteen dense stages in the verifier, and their \(171\) nested comparisons, test this history identity on small masks. They are not a numerical stand-in for the lacunary intervals. Those intervals rest on the proof above.

Proposition 4 is the sharp tolerance. With \(\gcd(D,Q)=1\), the best error of class \(j\) is \(\|Dj/Q\|/D\). Multiplication by \(D\) permutes residues modulo \(Q\), and the passing residues are the integers at distance at most \(QD\varepsilon\) from a multiple of \(Q\). Their number is exactly \(\min(Q,\ 1+2\lfloor QD\varepsilon\rfloor)\), including the boundary and the antipode. The first nonzero class enters at \(\varepsilon=1/(QD)\). The \(832\) slack counts in the transcript are this formula on four masks and two coprime lattices.

The near-match keeps the distinction sharp. For \(Q\mid q\) and \(d=(2q+1)^3\), the cubic denominator supplies the lattice \(d^{-1}\mathbb Z\). The multiple \(v'=q\lfloor dv/q+1/2\rfloor/d\) lies in \(q R_q\), and \(|v-v'|\le q/(2d)\). At offset \(s\) both shifts scale by \(16^s\), so the signed changes differ by at most \(16^s q/(2d)\). This is strictly less than \(1\) at the first row. Equality holds only for the zero class. An exchange that reports only a small difference can therefore keep a nonzero class, while the exact comparison still rejects it.

## 3. Wave II numerators

The BBP head \(H_n=\sum_{k=0}^n 16^{n-k}c_k\) and \(E_n H_n\) are integral. For any \(Q\mid E_n\), with \(M=E_n/Q\) and \(v\) the least residue of \(E_n H_n\) modulo \(M\),

\[
\{H_n\}=(J+v/M)/Q,\qquad J=[(E_n H_n-v)/M]_Q.
\]

The algebra uses no coprimality of \(Q\) and \(M\). Combining \(QH_n-v/M\) before reduction cancels \(M\) and leaves the integer \((E_n H_n-v)/M\). Subtracting \(Q16^n F(Q,t)\) does not change the class in \(R_Q/QR_Q\), because Theorem 1 places that term in \(QR_Q\). This is formula (1), including the case \(Q=1\). An independent short head, using only the denominator profile at precision \(t=2\), reproduced \(J\) on all \(192\) rows. The row \(n=16\) has modulus \(143=11\cdot 13\), complementary factor
\(1119616207470588912911852360666494172625\), residue
\(740798985866280198129327210199494428312\), and label \(10\). There are \(177\) rows with \(\gcd(Q_n,E_n/Q_n)>1\) and \(180\) rows with \(J\neq 0\). The largest \(Q_n\) has \(249\) bits.

For formula (2), write \(\ell=\lceil\log_2 Q\rceil\) and \(L=\lceil\ell/4\rceil\). The tail after \(T\) is strictly between \(0\) and \((4/15)16^{-L}\), and \(0<c_k<4\). The choice \(t=4n+\ell+2\) makes \(0<Q\cdot 16^n(\pi-F)<1/4\). The signed combination \(Q(16^n F-T-H_n)\) therefore lies in \((-1/4,\ 4/15)\), inside the open rounding cell of radius \(1/2\). The floor recovers the unwrapped integer \((E_n H_n-v)/M\), and reduction modulo \(Q\) before the floor would discard it. Exact rational heads, not merely the outward box, met this cell at rows \(0,1,8,16,24,32\). The lane box is sound as well: its integer endpoints move outward under multiplication by a positive rational and under division by a positive odd denominator, so a common rounding value of the two endpoints is a rounding value of the enclosed head. The four full-lattice reconstructions at \(Q=E_n\) and \(v=0\) are the same test with a larger modulus.

The signed lag formula follows by splitting \(16^n\pi=H_n+\tau_n\). With \(0<\tau_n<4/15\) and \(U_{n,h}\) the next \(h\) integral BBP terms,

\[
16^{n+h}\pi-16^n\pi=(16^h-1)\frac{J+v/M}{Q}+U_{n,h}+\tau_{n+h}-\tau_n
\]
modulo one. Both tails keep their signs. A positive proportion \(\rho\) of distances at least \(\eta\), among the \(N\)-normalized lag average, gives \(D_N\le 1-\rho\eta\) by the kernel-verified mean-displacement inequality. The lane marks that frequency estimate Open. The inequality is available; the count on unbounded prefixes is not.

The logarithm head has the same denominator profile. At even \(i\), \(Y_i\) deletes the core terms \(3^a\le i\) from the binary partial sum, and \(E=\operatorname{lcm}(1,\ldots,i)\) clears \(Y_i\). The omitted binary tail after \(\ell+2\) terms is strictly less than \(2^{-\ell-2}/(i+\ell+3)\), and the scaled approximation error is strictly less than \(1/(4Q)\). Their difference, multiplied by \(Q\), lies in \((-1/4,\ 1/4)\). The same unwrapped rounding follows. Exact heads confirmed it at \(i=2,4,8,16,32,64\).

The local logarithm label is \([Q(C-G_i)-v/M]_Q\) when \(C=Y_i-(2^i F_{\log}-G_i)\). The extra subtraction of \(G_i\) is required: \(C-G_i=Y_i-2^i F_{\log}\), and that is the quantity whose class is \(J_{\log}\). The lane transcript records \(59\) nonzero labels among the \(64\) even rows through \(i=128\), and a change of label at full modulus when \(G_i\) is dropped on each of \(i=4,16,32,64\). Recovering the true non-core remainder from \(Y_i\) is the stated correction: add the full binary tail and subtract the core tail on powers \(3^a>i\).

## 4. The prefix of length 192

For the ordered sample \(x_1\le\cdots\le x_N\) in \([0,1]\), the extreme interval discrepancy is

\[
\max_i(i/N-x_i)+\max_j\bigl(x_j-(j-1)/N\bigr).
\]

A block from index \(a\) through \(b\), with \(a\le b\), has positive excess \((b/N-x_b)+(x_a-(a-1)/N)\). When the index maximizing \(x_j-(j-1)/N\) is the larger index, the open gap between the two maximizing points has the complementary deficit of the same size. The sum of the two separate maxima is attained by whichever of those shapes matches that order. Here the positive maximum is uniquely at one-based rank \(49\), the point \(u_{72}\), and the negative maximum is uniquely at rank \(74\), the point \(u_{151}\). The deficit shape applies. Therefore

\[
D_{192}(\pi;16)=\Bigl(\frac{49}{192}-u_{72}\Bigr)+\Bigl(u_{151}-\frac{73}{192}\Bigr)=u_{151}-u_{72}-\frac18.
\]

The open interval \((u_{72},u_{151})\) contains ranks \(50\) through \(73\), which are \(24\) points. Its deficit equals the same value. An independent BBP enclosure of width far below \(2^{-80}\), with no integer crossing and no overlapping fractional-part intervals, reproduced both ranks, both shifts, the interior count \(24\), and the strict billionth bracket. Every fractional part also lies in a single bin of width \(2^{-40}\), so the lane’s comparison of left endpoints with its arctangent box orders the same sample. The cyclic enumeration of \(192^2=36864\) spans agrees with the sum of the one-sided maxima on those endpoints. Moving either extremizing phase right by less than one bin changes the discrepancy by less than \(2^{-40}\), which is the enclosure stated in the note.

The labels are the right ones. Theorems 1–5, the two corollaries, and Proposition 4 are paper proofs. The Bailey series is an external input, cited as such. The numerical rank and the billionth bracket are a finite certificate for this prefix only. A single finite \(D_{192}\) does not bound the liminf. The frequency hypothesis required for a uniform margin stays Open, and Corollary 3 does not select the phase of \(\pi\). Nothing in the argument produces a prescribed base-\(4\) digit of \(\pi\) infinitely often. \(D^-(\pi;16)<1\) and `OB-07` remain Open.

Cross-provider AI review is not independent human peer review.
