# R1-Euler-Grok review of mixed ternary blocks

## Verdict

**Accept.** The interrupted period-2 resumption bounds, the logarithmic caps for least periods 2 and 4, the period-3 cap \(H\le n-7\), the five scaled floors, and the survival of the sparse control all hold. The Phase 55 power-of-two block word is incompatible with the resumption bound on each two-letter alphabet, with the interruptions in exactly two terminal places.

I reviewed [w1-euler-shortruns-astra.md](w1-euler-shortruns-astra.md) and [phase56_w1_euler_astra.py](../../scripts/phase56_w1_euler_astra.py), and cross-checked [Phase 55 Euler](../phase55/w1-e-euler-sol.md), [Phase 55 doubled shift](../phase55/w2-ex-e-exchange-astra.md), and `BA-252`. W1-Euler is attributed to OpenAI GPT-6.2-Astra and this review to xAI Grok 4.7. Cross-provider AI review is **not independent human peer review**.

## Findings

No Critical, Major, Minor, or Nit findings.

## What was re-derived

**Resumption after a terminal interruption.** For a nonconstant word with reduced center \(c/s\), the length-\(n\) prefixes after position \(n\) satisfy \(2Y=M(B+x_{2n}-y_n)\) with \(M=2s^2\). Agreement on the first \(n-K\) digits forces \(|B|<3^K\). A further \(L\) digits of the original phase \(y_n\) force \(|2Y-MB|\le M3^{-L}\).

Period 2 gives \(s=4\) for \(02,20\) and \(s=8\) for \(01,10,12,21\). In both cases \(s\) is even, so the Padé coordinates are odd, \(P=\sigma ab\) is odd, and \(MB\) is even. Thus \(|P-MB|\ge1\). The least \(L_0\) with \(3^{L_0}>M\) is 4 and 5 respectively, so \(L\ge L_0\) is eventually impossible and
\[
L\le\lfloor\log_3(2s^2)\rfloor,
\]
which is 3 and 4. The same separation holds for every period-4 denominator divisible by 5, because \(MB\equiv0\pmod5\) while the reduced numerator and the empty zero set of \(D_k\bmod5\) keep \(5\nmid P\). The argument uses only \(|B|<3^K\), so it is independent of how the \(K\) terminal places are filled, and it extends to every \(K\) with \(3^{2K}=o(n/\log n)\).

**Phase 55 short-run control.** On each alphabet \(\{u,v\}\), block \(j\) is \(vu\) when \(j\) is a power of two and \(uv\) otherwise. At \(n=2j\) for \(j=2^a\ge8\), the digits in positions \(n+1,\ldots,2n-2\) are pure \(uv\), positions \(2n-1\) and \(2n\) are the single reversed block \(vu\), and positions \(2n+1,\ldots,3n\) return to \(uv\). The integer correction is \(B=2(v-u)\), so the hypothesis applies with \(K=2\). The resumed length is \(n\), which exceeds both 3 and 4 for every large such \(n\). The same blocks also have alternating length \(n-2\), past the logarithmic cap. This is an exclusion for the digits of \(e\); the synthetic word itself is not a Padé orbit.

**Periods 2 and 4, including \(7/8\).** Removing the divisors of \(3^2-1\) from those of \(3^4-1\) leaves the reduced denominators \(5,10,16,20,40,80\). Together with \(4\) and \(8\) these are exactly the denominators realized by least periods 2 and 4. For \(M=2s^2\):

- if \(s\in\{4,8,16\}\), then \(v_2(3^{2^j}-1)=j+2\) and every odd residue meets all three first-digit intervals;
- if \(5\mid s\), the same holds for every residue not divisible by 5;
- \(7/8=112/128\) lies on an even, digit-deficient cycle, while every permitted doubled-shift residue of \(e\) is odd.

Exhaustive orbits reproduce the stated full-alphabet windows \(6,11,7,10,14,11,12,21\). The cylinder separation \(1/(M3^L)\) cancels \(M\) in the scale-selection inequality, and \(D_k\ge q/(4U)\) with \(D_k\le(4k+3)^k\) gives \(k\gg_s n/\log n\) whenever \(3^d\le\sqrt n\). Failure of the three-digit window under a two-letter tail therefore forces
\[
H\le n-\tfrac12\log_3(n/\log n)+O(1)
\]
uniformly in the word and the phase. The factor \(s(s-1)\) in the later length comparison is the far edge of a cylinder whose phase offset has denominator \(s\).

**Period 3.** The fixed-deficit sieve at \(d=6\) is an enumeration of actual starts: \(3\nmid p\), hence \(3\nmid ab\) and \(\gcd(a,b)\mid2\), with both coordinates odd when \(s\) is even. An independent interval-fixed-point description of the closed two-letter grid produced the same **187,248** signed rows. The replay then gives **13,761** modular survivors, **506** depth-9 roots, no deletion by the integral anchors, and **zero** roots at depth 36. The series for \(D_k\) equals \(\binom{k}{j}(k+1)\cdots(k+j)\) termwise, a multiple of \(j!\), so truncation at \(3^m\mid j!\) is exact. An interior match extends to an actual start of length at least \(m-6\); irrationality makes each periodic match finite, so \(H\le n-7\).

At \(s=26\) the only odd digit-deficient residues modulo \(1352\) are \(169,507,845,1183\), the centers \(1/8,3/8,5/8,7/8\), on the alphabets \(01\) and \(12\). Outside the index classes \(k\equiv4,5,8,9\pmod{13}\), where \(D_k\equiv0\pmod{13}\), the same logarithmic alternative applies. A logarithmic cap inside those classes remains **Open**, as stated.

**Floors.** For a bounded subsequence the scale selection fixes \(P=\sigma ab\), and \(2Y\to P\). An independent search with the same anchor range \(-7\le j\le7\), exponent period \(97920\), and eligible moduli reproduced the first survivors
\[
(7,1,-7,0),\ (7,1,-7,0),\ (8,2,-4,0),\ (32,4,-8,0),
\]
and the coprime survivor \((-53,1,-53,1)\). The ratio class modulo 3 is forced by \(D_k/D_{k-1}\equiv2,1,1\) for \(k\equiv0,1,2\pmod3\), so a row is discarded only when every admissible class contains an integral anchor. Empty masks exclude every smaller magnitude. Hence
\[
\liminf q\|qe\|\ge7/2,\ 7/2,\ 4,\ 16
\]
at \(q=(4,8,13,26)3^n\), and \(\ge53/2\) when the nearest numerator is coprime to 26. For a mixed center of denominator 26 the numerator \(sA_n+c\) is coprime to \(s\) and is the nearest integer once \(|Y|\) is bounded, so \(H\ge n+3\) yields \(|Y|\le650/27<53/2\). The four caps \(H\le n+1,n+2,n+3,n+2\) follow. Attainment remains **Open**.

**Languages and the sparse word.** In an aperiodic two-letter tail both transitions \(uv,vu\) recur, and at least one double recurs. The only length-4 words without a double are \(uvuv\) and \(vuvu\). The aligned marker \(uuvvuv\), with the four-letter suffix chosen from \(uvuv\) and \(vuuv\), has runs of length at most 2; every 15 consecutive letters contain one marker, so every match of least period \(1,2,3,4\) has length at most 14. On a prefix of 800 letters the observed maxima were \(2,8,7,6\).

For \(n_j=3^j\), \(j\ge5\), the run \(u^{n_j-2j}\) leaves an odd alternating gap of length \(n_j+2j\). A nonconstant word of period at most 4 has at most three consecutive equal letters, so any such match takes at most one gap and three digits on each side: \(H\le n/2+O(\log n)\). At a long-run start, \(3^{n-H}=n_j^2\) and \(n\le2n_j\), and the distance from the tail to \(\{0,1/2,1\}\) is at least \(3^{-H}/6\), so both scaled errors are at least \(n^2/24\) for large \(n\). Those errors stay outside the bounded-product regime. The control survives.

**Discrepancy.** With \(b_j=\|8\cdot3^je\|=\|x_{j+2}-x_j\|\) and hit threshold \(1/4\), a run of nonhits triples the nearest integers. The new floor at \(q=8\cdot3^p\) is \(7/2\), so \(3^pb_p\ge7/16>3/8>1/4\) eventually. Every late interval \([p,2p]\) therefore contains a hit, and the \(m\)th packed hit is \(O(K2^m)\). The Phase 55 arc estimate with \(L_N=(\log N)^3/N\) and \(K=\lfloor\log_3(1/(36L_N))\rfloor\) gives
\[
\liminf_{N\to\infty}\frac{N(1-D_N(e;3))}{(\log N)^2}\ge\frac1{\log3\,\log2}.
\]
Under a run bound of 2 the conditional gaps \(1/9,1/6,1/9\) on the alphabets \(01,02,12\) are the products of transition density \(1/2\) with the cylinder bounds \(2/9,1/3,2/9\).

**`BA-252`.** The barrier remains in force for fixed-deficit pure runs and for the sparse word. The new test removes the power-of-two short-run word as a possible tail of \(e\), and it removes \(7/8\) as a doubled-shift refuge, without forcing every two-letter tail into a near-boundary configuration. OB-16 stays **Open**.

## Evidence labels

The resumption bound, logarithmic caps, language constructions, discrepancy packing, and control comparisons are **Paper proof**. The orbit windows, the 187,248-row sieve, the floor search, and the 512 certified digits are **Finite certificate**. No step requires an external reciprocity theorem; the scale selection and displacement lemma are the linked repository derivations. Attainment of the floors, a logarithmic period-3 cap on \(k\equiv4,5,8,9\pmod{13}\), and recurrence of each ternary digit remain **Open**. No benchmark status changes. The bounds are explicitly eventual.

## Verification replay receipt

**Finite certificate.** Both reviewed files were read from the working tree. An independent walk of 4,875 AST nodes found no float or complex literal, no true division, and no assertion. The script hash is SHA-256 **31897416554f1d1e1d42cd077f95eb46e003d2b437bec63cba35d85e5287ef0d**.

On Hail, Linux x86_64, CPython 3.14.4, from a copy of the reviewed script:

~~~text
python3 -I -B  phase56_w1_euler_astra.py    exit 0   stdout 1091 bytes   stderr 0 bytes
python3 -I -B -O phase56_w1_euler_astra.py  exit 0   stdout 1091 bytes   stderr 0 bytes
~~~

The two stdout buffers were byte-identical. Stdout SHA-256 **ffb50f0bf4dfed7e6b73a0b7e78ab12f17580edaf00194af2766c62aaf15d5b1**. Empty stderr SHA-256 **e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855**. These are the hashes printed in the note. The certificate lines were
`[187248, 13761, 506, 506, 0]`, floors `(7,1,-7,0)`, `(7,1,-7,0)`, `(8,2,-4,0)`, `(32,4,-8,0)`, coprime `(-53,1,-53,1)`, and digit maxima `[5, 7, 8]`.

On Windows 11 AMD64, CPython 3.13.13, the same two commands exited 0 with empty stderr and byte-identical stdout. The Windows text stream used CRLF, giving 1,109 bytes; replacing each CRLF by LF recovered the 1,091-byte Hail payload and the same stdout hash.

Separate exact checks reproduced the Padé determinant \(2\sigma\), the series for \(D_k\) through \(k=24\), the zero classes of \(D_k\) modulo 5 and 13, the 2-adic lifting \(v_2(3^{2^j}-1)=j+2\), all ten orbit windows and the four odd shadows at denominator 26, the signed-row count 187,248, the five floor tuples, the factorial and adjacent Padé enclosure of the 512-digit cell (with \(E_{150}/D_{150}<e<E_{151}/D_{151}\)), the maxima 5, 7, 8, the \(K=2\) block geometry, and the marker covering.
