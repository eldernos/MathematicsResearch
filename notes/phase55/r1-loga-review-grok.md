# R1-LogA-Grok · Review of the absolute paired numerators

**Reviewer:** R1-LogA-Grok (xAI Grok 4.7), cross-provider audit of OpenAI gpt-6.2-sol.
**Targets:** [w1-log-numerators-sol.md](w1-log-numerators-sol.md), [phase55_w1_log_num_sol.py](../../scripts/phase55_w1_log_num_sol.py).
**Scope:** Theorem 1, the signed bracket, Proposition 2, the adjusted `j=6` and `ab002c1f…` countermodels, and the finite replay. This is a cross-provider AI review. It is not independent human peer review, and it changes no evidence label, registry entry, or benchmark status.

## Verdict

**Accept with minor fixes.**

No Critical or Major finding. Theorem 1 holds for every \(q=3^m\), \(m\ge 1\), including the edge \(m=1\). The reduced denominators of \(S_{q-1}\) and \(S_{2q}\) are 3-free, and the adjacent congruences at orders \(q\) and \(q+1\) hold in \(\mathbb Z_{(3)}\) at the stated moduli. Both published countermodels survive the adjustments in §4 with their denominator, window, and clock hypotheses intact. The zeros through \(q=6561\), the count 576, and the equality \(v_3(N_{q-1})=v_3(N_{2q})=2\) stay finite. An unbounded digit of \(\ln 2\) remains Open.

## Minor

**M1. The negative-even sentence does not carry the modulus-9 step.** In §1 the claim \((2^j-1)/j\equiv 3/2\pmod 9\) is proved for \(j=2k>0\) by the expansion of \((1+3)^k\). The next sentence says that a negative exponent follows from the positive case and \(2^j\equiv 1\pmod 3\). That residue is too coarse: \(2^2\equiv 1\pmod 3\), while \(2^2\not\equiv 1\pmod 9\), and the error term in the positive congruence is divisible by 9 only after accounting for the denominator \(2k\). The congruence itself is true for negative even \(j\). The repair is already on the page. The symmetry \(c_{n,-j}=2^jc_{n,j}\) makes the summands at \(j\) and \(-j\) equal, so the even contribution to \(-N_n\) is twice the sum over positive even \(j\). Apply the binomial expansion only there. For those \(j\), \(2^j\equiv 1\pmod 3\) then lifts \(\sum c_{n,j}\equiv -1/2\pmod 3\) to the needed multiple of 9 after multiplication by 3. With that sentence rewritten, the even sum is \(-3/2\pmod 9\) and the cancellation stands.

## Nits

**N1. The companion digit assertion is weaker than the sentence it supports.** §4 says the companion uses all four base-4 digits in the 45-digit window. The script requires only that the set have more than two elements. The replay prints `[0, 1, 2, 3]`, so the sentence is true. Assert that set.

**N2. Positivity of \(L_q-x\) is the three-tail comparison.** The alternating tail is at most \(-4(1-a)a^{q+1}/(q+1)\), the two positive tails are at most the stated geometric bounds, and
\[
\frac1{1-a}+\frac{2(2/3)^2}{1-b}-4(1-a)=-\frac{2647}{1800}<0
\]
with \(a=1/9\) and \(b=2/27\). That is what gives \(L_q>x\). The first omitted alternating term gives the matching upper bound \(L_q-x<4a^{q+1}/(q+1)\). The paragraph is right when read in order; the second sentence should not be the one that “gives” both sides.

## Theorem 1, re-derived

The normalization checks. \(F(t)=(1-t)(1-2/t)\), the constant term is \(\sum_k\binom nk^2 2^k\), and
\[
\int_1^2 F(t)^n\frac{dt}t=D_n\ln 2-N_n.
\]
The identity \(t(EF^n)'=3(2n+1)F^n-(n+1)F^{n+1}-nF^{n-1}\) is an algebraic identity. Its constant term vanishes, and \(F(1)=F(2)=0\), so \(D\), \(I\), and \(N\) share the recurrence. The Casoratian collapses to \(W_n=W_0/(n+1)\) with \(W_0=2\), which is (1).

Modulo 3, \(F(t)\equiv t^{-1}-t\) is odd, so even powers have only even Laurent degrees. The freshman's dream gives \(D_n\equiv\prod c_{d_i}\pmod 3\) on the ternary digits, with weights \(1,3,13\). Thus \(D_n\equiv 0\pmod 3\) exactly when a ternary digit is 1, and \(D_n\equiv 1\pmod 3\) when every digit is 0 or 2. Both \(q-1=(2\ldots 2)_3\) and \(2q=(2\,0\ldots 0)_3\) are in the second class.

The even sum is the minor above. For odd \(j\) at order \(q-1\), degree parity forces the power of 3 in the trinomial to be odd. The middle factor of \((b+1)\cdots(b+a)\) is \((q+j)/2\), and \(0<|j|<q=3^m\) forces \(v_3(q+j)=v_3(j)\). After division by \(j\), every \(a\ge 3\) term has valuation at least \(a-v_3(a!)\ge 2\). The \(a=1\) term is
\[
\frac{c_{q-1,j}}j\equiv-\frac32\binom{q-1}{r}2^{q-1-r}\pmod 9,\qquad r=\frac{q+j}2,
\]
and the error carrying \(q/j\) lies in \(9\mathbb Z_{(3)}\) because \(v_3(q/j)\ge 1\). This is a 3-local congruence: \(j\) need not divide \(q\). As \(j\) runs through the odd degrees, \(r\) runs through \(1,\ldots,q-1\) once, and the binomial theorem produces \(3^{q-1}-2^{q-1}\equiv -1\pmod 3\). Multiplication by \(-3/2\) lifts that to \(3/2\pmod 9\). For negative odd \(j=-j'\), \(2^{-j'}-1\equiv 1\pmod 3\) in \(\mathbb Z_{(3)}\), and \(v_3(c_j/j)\ge 1\), so replacing \(2^j-1\) by 1 is legitimate modulo 9. The odd sum cancels the even sum.

At order \(2q\), \(a\binom{2q}a=2q\binom{2q-1}{a-1}\) gives valuation at least \(m+a-v_3(a)-v_3(j)\) after division by \(j\). For odd \(a\ge 3\) this is at least 2 even at \(v_3(j)=m\). The only survivors modulo 9 are \(a=1\) and \(j=\pm q\). Lucas' theorem on the digits of \(2q-1=(1\,2\ldots 2)_3\) and \((3q-1)/2=(1\ldots 1)_3\) gives
\[
\binom{2q-1}{(3q-1)/2}\equiv 2^m\pmod 3,
\]
and \((q-1)/2\equiv m\pmod 2\), so the unit factor is \(1\pmod 3\) and \(c_{2q,q}/q\equiv -6\pmod 9\). Doubling the equal summand at \(-q\) produces \(-12\equiv 3/2\pmod 9\).

The order-\(q\) constant term uses only odd \(a\). The \(a=1\) central factor \(\binom{q-1}{(q-1)/2}2^{(q-1)/2}\equiv 1\equiv D_{q-1}\pmod 3\), and every \(a\ge 3\) term is divisible by \(3^{m+2}\). Hence \(v_3(D_q)=m+1\) and \(D_q/(3q)\equiv 1\pmod 3\). Multiplying (1) by \(q\) and using \(v_3(N_{q-1})\ge 2\) puts \(qD_q N_{q-1}/D_{q-1}\) in \(27q^2\mathbb Z_{(3)}\). The recurrence at \(n=q\) moves the same information to order \(q+1\); the second summand is divisible by \(3q^2\) and no higher power is claimed. Both steps use that \(D_{q-1}\) and \(q+1\) are 3-units.

Reduction does not put 3 back into the denominator. \(v_3(D_{q-1})=v_3(D_{2q})=0\) and \(v_3(N)\ge 2\), so the reduced denominator of each \(S_n\) is 3-free. This is the uniform closure of Phase 54 §9, gap 1.

**Edge \(m=1\), checked by hand and by an independent recurrence.** Here \(q=3\), \(D_2=13\), \(N_2=9\), and \(N_6=62307/10\). Both numerators are \(0\pmod 9\) with valuation exactly 2, and there is no \(a\ge 3\) term at order \(q-1=2\). Also \(D_3=63\), so \(D_3/(3\cdot 3)=7\equiv 1\pmod 3\). The same independent recurrence, with the determinant checked at every step and with the Laurent sum taken over negative degrees without assuming symmetry, confirms the whole theorem for \(m=1,\ldots,5\):

| \(m\) | \(D_{q-1},D_{2q}\pmod 3\) | \(N\pmod 9\) | \(v_3(N)\) | \(D_q/(3q)\pmod 3\) | \(v_3\) of the two differences |
|---|---|---|---|---|---|
| 1 | 1, 1 | 0, 0 | 2, 2 | 1 | 5, 3 |
| 2 | 1, 1 | 0, 0 | 2, 2 | 1 | 7, 5 |
| 3 | 1, 1 | 0, 0 | 2, 2 | 1 | 9, 7 |
| 4 | 1, 1 | 0, 0 | 2, 2 | 1 | 11, 9 |
| 5 | 1, 1 | 0, 0 | 2, 2 | 1 | 13, 11 |

The difference valuations equal \(v_3(27q^2)=2m+3\) and \(v_3(3q^2)=2m+1\). The stated moduli are therefore sharp on these levels. Splitting the Laurent sum at orders \(2,6,8,18,26,54\) gives an even part \(-3/2\pmod 9\) and an odd part \(3/2\pmod 9\).

The logarithmic series is \(\ln(9/8)+2\ln(27/25)+4\ln(10/9)=\ln 2\), and the finite product in §2 equals 2. The tail bound is strict for every odd \(q\ge 1\). On the Legendre side, \(3-2\sqrt 2<1/5\) because \(14^2<200\), and \(D_{n+1}\ge 3D_n\) follows from the recurrence by induction from \(D_1=3D_0\). Thus \(\varepsilon_{n+1}<\varepsilon_n/15\) and \(h_n>14\varepsilon_{n+1}\), which is the bracket (3). The singleton test \(T(U-A)\le (d-r)/d\) is the right endpoint condition, and equality is admissible because \(x<U\).

Proposition 2 is a correct description of the denominator-preserving, residue-preserving translations. Since \(b_\ell\le g_\ell\) by definition, a prime with \(b_\ell<g_\ell\) cannot cancel a pole, and a prime with \(b_\ell=g_\ell>0\) cancels a pole only on the displayed classes \(R_\ell\). Even \(t\) is always admissible at \(2\), and \(G'\) is odd, so every surviving class modulo \(G'\) has an admissible lift. A packet that contains \(S_{q-1}\) or \(S_{2q}\) has \(g_3=0\). Preserving the numerator modulo 9 imposes \(b_3=-2\), so \(C\) gains a factor 9. That factor is a unit modulo \(G'\) and cancels the \(C^{-1}\) in \(R_\ell\), so the odd phase set is unchanged. An integer lift realizes the congruence and preserves every fractional base-4 window. A separate bound \(0<x+\Delta<1\) is extra, as §3 says.

## Countermodels

The `j=6` grid is the Phase 54 witness: \(G\) is exactly the odd part of \(\gcd(\operatorname{den} L_{243},\operatorname{den} S_{242})\), since that gcd equals \(64G\), and \(\gcd(C,G)=71\). The factorisation of \(G\) is 50 prime powers and cofactor 1. Four of them, \(5^3,7^2,11^2,13^2\), satisfy \(p^2\le 243\). The other 46 are simple and are the anchors in the script. Because \(v_{71}(G)=1\) and \(71\mid C\), the offset is 71-integral. Every other large anchor divides the denominator of \(\Delta\). Direct residues give 45 changes, with unchanged set \(\{71\}\), and 73 is among the changes. The translated numerator is \(1\pmod 9\).

The dyadic adjustment \(\Delta-35/32\) satisfies the stated hypotheses:

- \(35/32\equiv\Delta\pmod 9\), so the adjusted numerator is \(0\pmod 9\). Independently, \(D_{242}(\Delta-35/32)\equiv 0\pmod 9\).
- \(v_2(L_{243})=-7\), \(v_2(S_{242})=-6\), and \(v_2(35/32)=-5\). The adjustment is strictly shallower at 2 than either head. Both reduced denominators are unchanged, and so is the head difference.
- An 80-bit artanh enclosure puts \(x+\Delta-35/32\) at \(0.4797\ldots\), strictly inside \((0,1)\). The script's enclosure require agrees.
- At window scale \(4^{252}\), multiplication by \(35/32\) is an integer divisible by \(4^{126}\). The same holds after multiplication by 9. The zero-free windows are unchanged for an arithmetic reason, and the script recomputes both clocks.
- The script recomputes the protected-shift counts on the adjusted enclosure and gets 0 on both clocks. The unadjusted counts it requires, 29 and 32, are the Phase 54 counts for the genuine value.
- \(35/32\in\mathbb Z_{(73)}\), and the residue at 73 still changes. This was recomputed directly.

The integer `ab002c1f…` adjustment is a different construction, and it fits the unrestricted phase circle. The independent head is the stated
\[
S_{18}=\frac{3811914076838871501}{5499429534950270920}=N_{18}/D_{18},
\]
with \(N_{18}\equiv 0\pmod 9\). Adding the recorded offset produces \(6\pmod 9\). Adding 3 produces \(0\pmod 9\). The denominator \(8\cdot 687428691868783865\) is unchanged by either addition, because the offset denominator already divides it and an integer shift preserves a reduced denominator. The signed error is invariant. The value \(x+\Delta\) is about \(1.333\) and \(x+\Delta+3\) is about \(4.333\), so the representative leaves \((0,1)\). Every fractional bit string is invariant under \(+3\), including the 28 width-61 words on bits 4–91 and the displayed 45-digit window. The precision floor of \(1/(x-S_{18})\) is 91, and the clearing shift is 3. The replay's disjoint 28-word sets, the alphabet \(\{1,2\}\), and the companion alphabet \(\{0,1,2,3\}\) match §4. Both nonzero offsets violate \(N_0=0\) and \(A_0=0\) if they are spread across the recurrence; §3 is right that the seeds exclude that freedom.

Nothing in §§4–6 promotes a finite window to an unbounded digit. The new zeros are the first base-4 zeros inside the signed windows, at positions 368, 1106, and 3285 for \(q=729,2187,6561\). The equality \(v_3=2\) is stated for the eight computed levels. The open sentence in §5 is the correct remaining implication.

## Evidence labels

Sections 1–3 are Paper proof once M1 is spelled out; the underlying mathematics already supports that label. Sections 4 and 6 are Finite certificate. The series evaluation and the Delannoy recurrence are proved in the note, so they are not External input. No Kernel-verified or Lean-supported claim is made. Gap 1 of Phase 54 §9 is closed for the two denominators. The denominator law at a general order, and any forced digit for unbounded \(m\), stay Open. The lane's own sentence that cross-model review is not independent human peer review is correct, and it applies to this review as well.

## Replay receipt

**Finite certificate.** Working-tree script bytes: 15,676 bytes, 366 LF, 0 CRLF. SHA-256 `20904a5a3870eb55c8249d3d213bcc0ac3b6edca6899ec38c6dabd824836b658`, identical to the Linux receipt in §6. On this Windows host the file was already LF; no CRLF translation was involved.

~~~text
python -I -B scripts/phase55_w1_log_num_sol.py      exit 0   stderr 0 bytes
python -I -B -O scripts/phase55_w1_log_num_sol.py   exit 0   stderr 0 bytes
~~~

CPython 3.13.13 (Windows AMD64), against the note's Hail receipt on CPython 3.14.4. The two stdout buffers were byte-identical: 808 bytes, 13 LF, 0 CRLF, SHA-256 `9903ffa83a2757a2c7800690e1fae5540341f536ef6a6b461b1b8b99f7cad501`. The script forces ASCII LF on stdout, so the Windows text mode did not rewrite the certificate. The printed lines include `45/46`, the companion digits `[0, 1, 2, 3]`, and the three zero positions named in §6.

An independent `ast.walk` of the same source counted 4,373 nodes: zero `ast.Div`, zero `ast.Assert`, zero float or complex constants, and zero `float` or `complex` names or attributes. Nineteen `ast.Pow` nodes remain. Each executed exponent is a non-negative integer, so those powers stay in \(\mathbb Z\). The script's own nine negative AST controls are rejected in both modes, and `-O` changes no check because the guards are `require`, not `assert`.

The from-scratch recurrence and the unsymmetrized Laurent sum agree through order 486 on every order the script cross-checks, and on all orders through 40. The anchor count, the survivor 71, the surviving failure at 73, the order-18 numerator residues, and the precision floor 91 were recomputed from \(G\), \(C\), the direct logarithmic sum, and the artanh series, separately from the script's passing `require`s.
