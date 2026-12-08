# R2-Ex-LogPi-Grok · Review of the absolute logarithm and hexadecimal cofactor lane

**Reviewer:** R2-Ex-LogPi-Grok (xAI Grok 4.7), cross-provider audit of OpenAI gpt-6.2-astra.
**Targets:** [w2-ex-log-pi-cofactors-astra.md](w2-ex-log-pi-cofactors-astra.md), [phase56_w2_ex_log_pi_astra.py](../../scripts/phase56_w2_ex_log_pi_astra.py).
**Cross-checks:** [w1-log-pi-paired-sol.md](w1-log-pi-paired-sol.md), [w1-log-remainder-astra.md](../phase55/w1-log-remainder-astra.md), [w2-ex-pi-bbp-exchange-astra.md](../phase55/w2-ex-pi-bbp-exchange-astra.md).
**Scope:** Theorem 1 and the fixed-rational veto, the packet translate in Theorem 5, Lemma 2, and the shared BBP/Euler/Bellard cofactor in Theorems 3 and 4, together with the finite certificate. This is a cross-provider AI review. It is not independent human peer review, and it changes no evidence label, registry entry, or benchmark status.

## Verdict

**Accept.**

No Critical, Major, Minor, or Nit finding. Every fixed nonzero rational fails the absolute unit-digit test at all but finitely many primes \(p>3\), including outside the local ring and at both known Wieferich primes. One packet-dependent translate passes the fresh anchors on \(B_{243}\) and has no corrected fourth-label hit. Inequality (2) certifies a hit whenever it holds. One shift of the common rough cofactor makes every lag in a window of length \(\lfloor cn\rfloor+1\), \(0<c<1/4\), exponentially small, and the fixed-slope minimum (3) is sharp once \(L>C^2\).

## Replay

Local Windows CPython 3.13.13 ran both commands through a binary capture, with no text-mode redirection:

```sh
python -I -B scripts/phase56_w2_ex_log_pi_astra.py
python -I -B -O scripts/phase56_w2_ex_log_pi_astra.py
```

Both processes exited 0. Stderr was empty. The two stdout streams are the same 899-byte LF transcript printed in the lane note.

- Verifier SHA-256 (14,621 bytes): `28e5a2171113e293590e152308109399575fffcb38749044d95faa02801ae028`
- Stdout SHA-256 (899 bytes): `90f8d4df9f6f7f004b925d7fe816bd27d98a08faac011e5ca94274633e68d597`
- Stderr SHA-256 (0 bytes): `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855`

An independent walk of the script syntax tree found no `ast.Div`, no `ast.Assert`, no `ast.Pow`, and no float or complex constant. The replay’s own audit rejects its nine negative controls; the passing run is that check.

## I. Absolute logarithm anchors

The tail \(0<2^i R-Y_i<1/(i+1)\) is the non-core Taylor remainder. For prime \(p>3\) the identity \(\binom{p}{k}/p\equiv(-1)^{k-1}/k\pmod p\) converts \((1-1/2)^p\), after the endpoints are removed, into

\[
\sum_{k=1}^{p-1}\frac1{k2^k}\equiv f_p\pmod p.
\]

Subtracting the core gives the first line of (1). The two steps from \(p-1\) to \(p+1\) add no core term: \(p+1\) is even and greater than 4, so it is not a power of 3. The added quantity is \(2^{-p}+p/((p+1)2^{p+1})\). The expansions \(2^{-p}\equiv(1-pf_p)/2\pmod{p^2}\) and \(((p+1)2^{p+1})^{-1}\equiv1/4\pmod p\) produce the second line. A translate changes that line by \(p\Delta\), which lies in \(p^2\mathbb Z_{(p)}\) exactly when \(\Delta\in p\mathbb Z_{(p)}\). A negative valuation is rejected as well, since then \(p\Delta\) is not in \(p^2\mathbb Z_{(p)}\).

Thus a reduced \(\Delta=a/d\neq0\) survives \(p\) only when \(p\mid a\) and \(p\nmid d\). Only finitely many such primes exist. The same condition is the whole content of the pair of rows, so the two starts in one \(B_q\) are one condition. For every prime \(5\le p\le511\), and again at the Wieferich primes \(1093\) and \(3511\), an independent recurrence reproduced both lines of (1). The shifts \(1/p\), \(1/p^2\), and \(1/6\) fail; \(p\) and \(p/6\) pass. The level test \(q+1\le p-1<p+1\le3q-1\) holds at the endpoints \(p=5\) (\(q=3\)) and \(p=509\) (\(q=243\)).

The finite-information statement is the Chinese remainder form of those local conditions. The least positive survivor with denominator at most \(B\) is \(K/d_*\). The principal-part tests alone, intersected over all \(p>3\), leave \(\mathbb Z[1/6]\). The displayed corollary is the same constraint on the row lattice \(E_i2^i\Delta\in\mathbb Z\): the scaled shift lies in \((K/T)\mathbb Z\), and reduction modulo 1 fills the \(T\)-point grid because \(\gcd(K,T)=1\). At \(i=16\), \(E=720720\), \(T=16\), and \(K/T=45045/16\), with 16 circle points. The primorial comparison \(E_i\ge2^i/(i+1)\) and the bound \(i^{\sqrt i}\) on the higher powers are valid, so the spacing eventually exceeds 1.

The published controls are the Wave I fractions. After reduction, \(127\) still divides the denominator of the \(j=6\) translate and \(17\) divides the denominator of the card translate. The first prime \(p>3\) outside each reduced support is \(43\) and \(19\). At those primes the principal part modulo \(p\) agrees and the unit digit modulo \(p^2\) does not.

## II. The missing numerator

Write \(V=v+Mj\) with \(0\le v<M\), so the phase is \((j+v/M)/Q\) and \(0\le v/M<1\). A half-open real interval of length \(Q/b\) contains either \(\lfloor Q/b\rfloor\) or \(\lceil Q/b\rceil\) integers. The open-interval count \(\max\{0,\lceil Qd-v/M\rceil-\lfloor Qa-v/M\rfloor-1\}\) matched a direct count on a sample of endpoints, including width not equal to 1.

Inequality (2) does not need the residue \(v\) on the lower line: \(v/M\ge0\) gives \(V/E\ge j/Q\), so \(bQ\le4j\) forces the raw phase into \([b/4,1)\). On the upper line, \(v/M<1\) gives \(V/E<(j+1)/Q\). The positive Taylor excess is strictly less than \(1/(i+1)\), and (2) places \((j+1)/Q+1/(i+1)\) at most \((b+1)/4\le1\). The open interval therefore stays inside \([b/4,(b+1)/4)\) and does not cross an integer. Equality in (2) still certifies, because both the numerator gap and the tail are strict. The test is only sufficient. A grid of \(224{,}640\) tuples \((b,j,Q,i,v/M)\), with \(v/M\) up to \(11/12\), produced no false certificate. The same implication holds on every even row \(2\le i<244\), which the lane verifier does not enter, and on all \(243\) rows of \(B_{243}\).

The conditional density is the product of the two displayed factors. A proportion \(\gamma\) of a complete level contributes prefix density \(2\gamma/3\), and the base-4 gap \(3/16\) then contributes \(\gamma/8\). The boundary hits that (2) skips are acknowledged in the note. The positive-density hypothesis stays Conditional, and the limiting statement stays Open.

The inherited Lambert counts are not recomputed here. The note marks them as a finite certificate inherited from Wave I, and this verifier does not claim them.

The lane’s own \(i=16\) fractions were recomputed from the recurrence: \((E,M,Q,V,v,j)=(720720,5040,143,107301,1461,21)\), raw gap \(24293/240240\), tube width \(1/687865856\), and margin \(4622793627038766796451/102089447785058480947200\). The seven carry changes through \(512\) are \(14,20,28,40,420,422,424\). On \(B_{243}\) the counts are \(56\), \(56\), and \(55\), the rough cofactor has \(327\) to \(1012\) bits, the widest tube is \(1/4513071104\), and the corrected-hit margin is at least \(79068924/2^{40}\).

## III. One shift for a whole logarithm packet

For \(m\ge2\) every prime that meets a packet row is at least \(2n+1\). In particular \(2n-1=q\) is composite, so it is not an anchor, and every anchor is coprime to \(Q_{2n}\) and to \(9\). The representative \(j\equiv0\pmod K\) and \(j\equiv-\lfloor Q4^nx+1/2\rfloor\pmod Q\) therefore satisfies \(\Delta\in p\mathbb Z_{(p)}\) at each fresh prime and \(\Delta\in9\mathbb Z_{(3)}\). Propagating by \(4^s\) preserves the Taylor links and the numerator class modulo \(E/Q\).

The core head on \(q\le i<3q\) has denominator \(q\), and \(qG_i\equiv2^{i-q}\not\equiv0\pmod3\). Its distance to every quarter is at least \(1/(4q)\). The omitted core tail is strictly less than \(1/(5q)\), so the true core stays more than \(1/(20q)\) from every quarter and from the only \(3\)-power points among the twelfths. Negation preserves the quarter grid, and for large \(q\) the propagated shift is smaller than that clearance. The corrected digit is the zero-fixed-point label, hence not the unused fourth label.

The raw exceptions lie in four arcs of radius \(2/q\). Each arc contains at most five points of the \(1/q\)-grid. The state \(qG_i\bmod q\) advances by multiplication by \(4\), the order of \(4\) modulo \(3^m\) is exactly \(3^{m-1}\), and each orbit point occurs three times on the full level. That is at most \(60\) starts. The perturbation \(\varepsilon+1/(i+1)\) is eventually smaller than \(2/q\), so the complementary starts are not hits. Direct orbit counts at \(q=243,729,2187\) give \(18\) exceptional starts on each full level, inside the bound.

On the certificate window the fresh primes are exactly

\[
251,257,263,269,271,277,281,283,293,307,311,313,317,331,337,347,349,353,359,367.
\]

All twenty are at least \(251>244\). The reconstructed translate passes all twenty anchors and the mod-nine condition, and starts \(122,\ldots,183\) contribute \(0\) raw and \(0\) corrected fourth-label hits.

The card windows were recomputed from \(70\) terms of the odd artanh series with the published tail \(3/(4(2K+1)9^K)\). Both \(45\)-digit blocks are stable and have histograms \((0,37,8,0)\) and \((29,5,6,5)\).

## IV. Shared hexadecimal cofactor

For a fixed finite set of slopes, \(L=\operatorname{lcm}(Q,g)\) and \(C=\max c\), the value \((C/L)\|Lu\|\) is an upper bound at every \(Q\). Under \(L>C^2\) the nearest integers to the slope images agree, the common point lies on \((1/g)\mathbb Z\), and the bound is attained. The worst phase is the midpoint \(1/(2L)\), with value \(C/(2L)\). All \(75\) printed comparisons, including the midpoint and the shared-factor packets \((2,4)\) and \((6,9,12)\), were recomputed. The fixed-point label rule, including partition endpoints, holds on a \(1/(3b(b-1))\) grid for bases \(4\) and \(16\).

For \(P=p^v\le n\) and \(p\ge11\), each series has one witness of valuation \(-v\), and every other denominator in that coefficient is coprime to \(p\) or strictly smaller than \(P\). The second case still has higher valuation, including \(v=1\), because a positive integer strictly less than \(p\) is not divisible by \(p\). The four Bellard slots \(s\in\{1,3,7,9\}\) all occur. An independent valuation check of the reduced coefficient, for every such prime power with \(P\le4000\) (\(562\) powers, all four slots), found exact valuation \(-v\) in BBP, Euler, and Bellard. No neighbor denominator was divisible by \(p\). The index bounds \(k\le n\), \(k\le2n\), and \(k\le\lfloor4n/10\rfloor\) hold for these witnesses. Removing the \(2,3,5,7\)-part of \(\operatorname{lcm}(1,\ldots,n)\) costs at most \(n^4\), which is (4), checked through \(n=400\).

The resulting shift keeps \(16^n\pi\) within \(1/(2Q_n)\) of an integer. A lag displacement is the same base error multiplied by \(16^s(16^h-1)\), hence strictly less than \(16^W/(2Q_n)\). For \(W=\lfloor cn\rfloor\) and \(c<1/4\), (4) makes this quantity exponentially small on the \(\lfloor cn\rfloor+1\) rows. For a fixed set of lags the slopes stay fixed, so \(L>C^2\) eventually and (3) is the exact minimum. The smooth quotient \(E/Q_n\) is unchanged at later rows.

The coefficient lattices through \(n=256\) are divisible by \(Q_n\). At \(n=192\),

\[
Q_{192}=701989139501895148644939081445244928822872430032578616440788763425714019537
\]

has \(249\) bits. A Machin enclosure from \(280\) terms of \(\arctan(1/5)\) and \(80\) terms of \(\arctan(1/239)\), with the alternating remainder and with hexadecimal prefix \(243F6A88\), nests with an Euler bracket of index \(800\). Against that enclosure, every Bellard head for \(0\le n\le255\) lies inside the radius \(362\cdot2^r/(64\cdot1023(4k+5))\), and the corrected hexadecimal digit agrees with the Euler tube. The literal counts are \(17\) raw, \(17\) corrected, and \(16\) short-tube hits. The \(741\) pairs on rows \(192,\ldots,230\) have signed displacement strictly less than \(2^{-24}\).

## Evidence labels

The absolute congruences, the packet quantifiers, Lemma 2, the minimax, and the three cofactor lattices are Paper proof. The density transfer that assumes infinitely many certified blocks is Conditional. The replays, the \(95\) primes, the card histograms, the \(B_{243}\) counts, and the \(741\) pairs are Finite certificate. The Lambert counts are a finite certificate inherited from Wave I, not a new computation. Bailey’s formulas and Bellard’s formula are External input, as is the binary normality of the Stoneham core used in the discrepancy transfer. The missing positive prefix mass on the literal trajectories remains Open. No finite count is used as a limiting discrepancy bound.

The fixed-rational veto, the packet denominator, inequality (2), and the Bellard valuation at \(v=1\) were the points that would have changed the verdict. They hold.
