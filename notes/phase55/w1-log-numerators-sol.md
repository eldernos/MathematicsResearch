# Phase 55 W1-LogA · Absolute paired numerators for ln 2

1. **Desired theorem.** Force a base-4 digit of \(x=\ln 2\) at arbitrarily late matched windows, or identify the precise arithmetic condition that a sound signed phase test still needs.
2. **Previous best result.** Phase 54 Theorem A excludes universal steering by denominator-preserving translates that keep the large-prime \(L_q\) residues. At \(q=243\) the finite search found no two-letter avoider among 125,250,125 anchored phase classes.
3. **First missing implication.** Locate the actual full phase using the known residues and signed errors. A small cardinality for the two-coordinate avoiding language gives no phase location for single-coordinate avoidance.
4. **New arithmetic input.** Use the Laurent polynomial for the Legendre integral to control the absolute numerator at 3, and use the adjacent-order determinant with the actual initial numerators to give a signed whole-window test.
5. **Strongest counterexamples.** At \(q=243\), the unanchored \(j=6\) translate removes every zero and every protected shift on both clocks. The `ab002c1f…` translate preserves all 28 counted words in cardinality and gives a disjoint word set over a two-letter base-4 window.
6. **Smallest useful success.** Prove the exact disappearance of the 3-primary denominator at every order \(3^m-1\) and specify the remaining phase test and its countermodel gates.

Evidence labels follow the repository convention. The arguments in §§1–3 are **Paper proof**. The bounded replay and witness checks are **Finite certificate**. A forced digit for unbounded \(m\), or a discrepancy bound for \(x\) alone, remains **Open**. This lane received self-review. Cross-model review is not independent human peer review.

## 1. The absolute Legendre numerators vanish modulo 9 at two infinite families of orders

**Theorem 1 (Paper proof).** Let \(q=3^m\), \(m\ge1\). Use the normalization \(S_n=N_n/D_n\) with \(D_n=P_n(3)\), \(N_0=0\), and \(N_1=2\). Congruences of rational numbers are in \(\mathbb Z_{(3)}\). Then

\[
D_{q-1}\equiv D_{2q}\equiv1\pmod3,\qquad N_{q-1}\equiv N_{2q}\equiv0\pmod9 .
\]

In particular \(S_{q-1}\) and \(S_{2q}\) have 3-free reduced denominators. Also \(D_q/(3q)\equiv1\pmod3\) and the following adjacent-order congruences hold:

\[
qN_q\equiv\frac{2}{D_{q-1}}\pmod{27q^2},\qquad
\frac q3N_{q+1}\equiv\frac{2(2q+1)}{(q+1)D_{q-1}}\pmod{3q^2}.
\]

These close the two uniform denominator questions at orders \(q-1\) and \(2q\) in [Phase 54 W1-Log §9](../phase54/w1-log-paired-opus.md#9-open-gaps). They also fix actual absolute numerator residues at the adjacent orders.

*Normalization and recurrence.* For \(t\in[1,2]\) put \(F(t)=3-t-2/t=(t-1)(2-t)/t\) and \(E(t)=t-2/t\). Let \(c_{n,j}=[t^j]F(t)^n\). The factorization \(F(t)=(1-t)(1-2/t)\) gives the constant term \(D_n=\sum_k\binom nk^2 2^k\). Integrating the Laurent expansion gives

\[
I_n=\int_1^2 F(t)^n\,\frac{dt}{t}=D_n\ln2-N_n,\qquad
N_n=-\sum_{j\ne0}c_{n,j}\frac{2^j-1}{j}.
\]

The symmetry \(c_{n,-j}=2^jc_{n,j}\) gives equal summands at \(j\) and \(-j\). The identity

\[
t(EF^n)'=3(2n+1)F^n-(n+1)F^{n+1}-nF^{n-1}
\]

gives the shared recurrence \((n+1)V_{n+1}=3(2n+1)V_n-nV_{n-1}\) for \(D,I,N\) when \(n\ge1\). Its constant term is zero, and the integral of the derivative has zero boundary terms since \(F(1)=F(2)=0\). The initial terms \(D_0=1,D_1=3\) and \(N_0=0,N_1=2\) recover the Phase 54 normalization. The recurrence and the initial values also give the determinant

\[
D_nN_{n+1}-D_{n+1}N_n=\frac{2}{n+1}.
\tag{1}
\]

*The two even orders.* Modulo 3, \(F^{3a+r}\equiv F(t^3)^aF(t)^r\). For \(r=0,1,2\), only the constant term of \(F^r\) can contribute when taking the constant term of the product. Thus the ternary digits multiply the constant terms \(1,3,13\) modulo 3. The digits of \(q-1\) and \(2q\) give \(D_n\equiv1\).

For positive even \(j=2k>0\), \((2^j-1)/j\equiv3/2\pmod9\): expand \((1+3)^k\) and use \(\binom kh/k=\binom{k-1}{h-1}/h\) with \(h-v_3(h)\ge2\) for \(h\ge2\). By the symmetry \(c_{n,-j}=2^j c_{n,j}\) proved above, the summands at \(j\) and \(-j\) are equal, so the contribution of all nonzero even \(j\) to \(-N_n\) is twice the sum over positive even \(j\). When \(n=q-1\) or \(n=2q\), the odd Laurent coefficients vanish modulo 3, \(F(1)^n=0\), and \(2^j\equiv1\pmod3\) for even \(j\), whence \(2\sum_{j>0\text{ even}} c_{n,j}\equiv \sum_{j\ne0\text{ even}} c_{n,j} \equiv -D_n \equiv -1\pmod3\); multiplying by \(3/2\bmod9\) gives \(-3/2\bmod9\) for the total nonzero even contribution to \(-N_n\).

For \(n=q-1\) and \(j\) odd, each contribution uses an odd number \(a\) of factors \(3\) from the expansion of \(F^n\). Put \(b=(q-1-a+j)/2\) and take only terms with \(0\le b\le q-1-a\). The coefficient contains

\[
3^a\binom{q-1}{a}\binom{q-1-a}{b}
=\frac{3^a}{a!}\binom{q-1}{b+a}\prod_{i=1}^a(b+i).
\]

The factor \(b+(a+1)/2=(q+j)/2\) has the same 3-adic valuation as \(j\), since \(0<|j|<q\). After division by \(j\), each \(a\ge3\) contribution has valuation at least \(a-v_3(a!)\ge2\). For \(a=1\), write \(r=(q+j)/2\). The Laurent sign is negative and \(q/j\equiv0\pmod3\), so

\[
\frac{c_{q-1,j}}j
\equiv-\frac32\binom{q-1}{r}2^{q-1-r}\pmod9 .
\]

Here \(2^j-1\equiv1\pmod3\). As \(j\) runs through the odd exponents, \(r\) runs from \(1\) to \(q-1\). The associated binomial sum is \(3^{q-1}-2^{q-1}\equiv-1\pmod3\). The odd sum is therefore \(3/2\bmod9\) and cancels the even sum.

For \(n=2q\), \(a\binom{2q}{a}=2q\binom{2q-1}{a-1}\) gives \(v_3(3^a\binom{2q}{a})\ge m+a-v_3(a)\) for \(a\ge1\). For odd \(j\) only \(a=1\) and \(j=\pm q\) can contribute modulo 9 after division by \(j\). At \(j=q\), the normalized binomial factor is

\[
\binom{2q-1}{(3q-1)/2}2^{(q-1)/2}\equiv1\pmod3.
\]

Indeed the binomial digits give \(2^m\bmod3\) by \((1+z)^3\equiv1+z^3\), and \((q-1)/2\equiv m\pmod2\). Thus \(c_{2q,q}/q\equiv-6\pmod9\) and \(2^q-1\equiv1\pmod3\). Doubling the summand for \(j=-q\) gives \(-12\equiv3/2\bmod9\), again cancelling the even sum.

*The odd order and its neighbor.* In the constant term at order \(q\), only odd \(a\) occur. The term \(a=1\) is \(3qD_{q-1}\bmod 3^{m+2}\) because the corresponding unweighted central coefficient is \(D_{q-1}\bmod3\). Each \(a\ge3\) contributes a multiple of \(3^{m+2}\) by \(a\binom qa=q\binom{q-1}{a-1}\). Hence \(D_q/(3q)\equiv1\pmod3\). Multiply (1) at order \(q-1\) by \(q\). Its term \(qD_qN_{q-1}\) is divisible by \(27q^2\). For the right neighbor, the recurrence gives

\[
\frac q3 N_{q+1}=\frac{2q+1}{q+1}\,qN_q-\frac{q^2}{3(q+1)}N_{q-1}.
\]

The second term is divisible by \(3q^2\). Substitution gives the two claimed absolute congruences.

## 2. Full numerator propagation and a signed test for the common window

**Paper proof.** For any \(r\ge1\), put \(B_r=27^r\operatorname{lcm}(1,\ldots,r)\), \(A_r=B_rL_r\), and \(A_0=0,B_0=1\). Write \(f_j=2^{j+1}+(1+4(-1)^{j-1})3^j\). From the three-node logarithmic head,

\[
L_r=\sum_{j=1}^r\frac{f_j}{j27^j},\qquad
A_{3q}=\frac{B_{3q}}{B_q}A_q+\sum_{j=q+1}^{3q}\frac{B_{3q}}{j27^j}f_j.
\tag{2}
\]

All coefficients are integers. At every prime power dividing \(B_{3q}\), (2) gives the full next residue after integral propagation, including fresh factors and changes of pole depth. Reducing the head can follow this step. The actual seed is \(A_0=0\), or \(L_1=19/27\). The Legendre seed is \(N_0=0,N_1=2\) in (1), with \(D_0=1,D_1=3\). These seeds give the actual absolute rational heads for \(x\).

*Signed enclosure.* The infinite logarithmic series sums to \(x\) by
\((9/8)(27/25)^2(10/9)^4=2\). For odd \(q\), let \(a=1/9\), \(b=2/27\). The tail of the alternating node beginning at \(q+1\) is at most \(-4(1-a)a^{q+1}/(q+1)\), using its first two terms. The positive tails are at most \(a^{q+1}/((q+1)(1-a))\) and \(2b^{q+1}/((q+1)(1-b))\). The sum is negative since

\[
\frac1{1-a}+\frac{2(2/3)^2}{1-b}-4(1-a)=-\frac{2647}{1800}<0,
\]

which gives \(L_q>x\). The first omitted alternating term gives the matching upper bound \(L_q-x<4a^{q+1}/(q+1)\). On the Legendre side, \(0<F(t)\le3-2\sqrt2<1/5\) for \(1<t<2\), and \(D_{n+1}\ge3D_n\) follows by induction from its recurrence and \(D_1=3D_0\). Set \(\epsilon_n=x-S_n=I_n/D_n>0\). Then \(\epsilon_{n+1}<\epsilon_n/15\). With \(h_n=2/((n+1)D_nD_{n+1})\), (1) gives \(h_n=\epsilon_n-\epsilon_{n+1}>14\epsilon_{n+1}\). On the common window use

\[
A=S_{q+1}<x<U=\min\left(L_q,S_{q+1}+\frac{h_q}{14}\right).
\tag{3}
\]

*Exact CRT and carry.* Let \(A=u/d\) in lowest terms. Factor \(d\) into pairwise coprime blocks \(d_i\). For example, take every prime power at primes up to \(q+1\) and collect the factors above \(q+1\) into a single coprime block. For any integer scale \(T\), set \(c_i=Tu(d/d_i)^{-1}\bmod d_i\). The remainder of \(TA\) modulo 1 is \(r/d\), where \(r\) is the reduction of \(\sum_i c_i(d/d_i)\) modulo \(d\). The same construction applies to either head and any shift. The residual block retains its full numerator class even if it is composite or shares a Delannoy factor with another head. When using a common multiple to perform (2), factors cancelled on reduction can instead remain in that multiple and be handled by the same CRT formula.

For a window of \(D\) digits after \(s\) base-4 digits, let \(T=4^{s+D}\), \(K=\lfloor TA\rfloor\). The integer \(\lfloor Tx\rfloor\) lies in

\[
\{\lfloor TA\rfloor,\ldots,\lceil TU\rceil-1\}.
\tag{4}
\]

The set is a singleton exactly when \(T(U-A)\le(d-r)/d\). Equality is allowed because (3) is strict at the upper endpoint. The window in that case is \(K\bmod4^D\) with leading zeros included. This uses one signed floor over the full common span, so carries across overlapping words and the radix wrap are included. If (4) contains more than one integer, use its full interval when testing an avoiding word. A true two-coordinate test uses the *same* \(x\) in both coordinates. The underlying interval is split at both \(\frac1{4^D}\) and \(\frac1{9\cdot4^D}\) phase boundaries, with the open endpoints inherited from (3).

## 3. Exact remaining translation phases

**Proposition 2 (Paper proof).** Consider a packet of rational heads \(H_i\) with denominators \(d_i\), and common translations \(\Delta\) that leave all their reduced denominators fixed. Specify absolute local constraints by preserving each class of \(\lambda H_i\bmod\ell^a\), with \(\lambda\) a nonzero integer and \(\lambda H_i\) integral at the prime \(\ell\). For each prime \(\ell\) set

\[
g_\ell=v_\ell(\gcd_i d_i),\qquad b_\ell=\min\bigl(g_\ell,\ \min_{\lambda,a}(v_\ell(\lambda)-a)\bigr).
\]

With no condition at \(\ell\), set \(b_\ell=g_\ell\). Define positive coprime integers \(B=\prod_{b_\ell>0}\ell^{b_\ell}\) and \(C=\prod_{b_\ell<0}\ell^{-b_\ell}\). After the dyadic denominator \(2^{v_2(B)}\) clears, put \(G'=\operatorname{odd}(B)\). At binary shift \(k\ge v_2(B)\), the exact translation image in the real phase circle consists of

\[
\left\{\frac{2^{k-v_2(B)}Ct\bmod G'}{G'}:\ t\bmod G',\quad
t\bmod\ell\notin R_\ell\ \text{for every odd }\ell\text{ with }b_\ell=g_\ell>0\right\}.
\tag{5}
\]

At such an odd prime the forbidden classes are precisely

\[
R_\ell=
\left\{-\big[\ell^{g_\ell} H_i\big]_\ell\,(B/\ell^{g_\ell})C^{-1}\bmod\ell:\ v_\ell(d_i)=g_\ell\right\}.
\]

The scope of (5) is the denominator and residue model, allowing arbitrary real integer parts of the translated target. A condition on the literal real head or an independently bounded real offset can be imposed separately.

*Proof.* The difference of two rationals with reduced denominator \(d_i\) has denominator dividing \(d_i\). Local congruences additionally require \(v_\ell(\Delta)\ge a-v_\ell(\lambda)\). Together these conditions are equivalent to \(\Delta=Ct/B\) with \(t\in\mathbb Z\), subject to pole preservation. For each prime where \(b_\ell<g_\ell\), the translation has strictly smaller pole depth than every head that has a pole at that prime. At a prime with \(b_\ell=g_\ell>0\), changing a pole requires equality to one of the displayed classes. Any head with \(v_\ell(d_i)>g_\ell\) retains its pole there. The only possible dyadic restriction on \(t\) is even parity if \(b_2=g_2>0\), because \(t=0\bmod2\) is always admissible. Every odd phase class permits such a lift by choosing \(t\) modulo \(2G'\). Multiplication by \(2^{k-v_2(B)}C\) permutes the odd grid, so (5) includes every and only admissible phase.

The Phase 54 large-prime \(L_q\) anchors correspond to \(\lambda=\ell,a=1\), so they delete those primes from \(G'\). Theorem 1 gives \(g_3=0\) for any packet containing \(S_{q-1}\) or \(S_{2q}\). Preserving \(N_{q-1}\bmod9\) or \(N_{2q}\bmod9\) uses \(\lambda=D_n\), so \(b_3=-2\) and \(C\) gains a factor of 9. This multiplies phase indices by a unit at every remaining odd prime. In physical phase coordinates the forbidden pole classes are unchanged, because the factor \(C\) in (5) cancels \(C^{-1}\) in the forbidden residues. Thus the new 3-primary congruences leave the unanchored odd phase set exactly as before. The same reasoning applies to any finite collection of absolute constraints at primes outside \(G'\) with \(g_\ell=0\), including the adjacent 3-primary congruences in Theorem 1. In each case a suitable integer lift alone can restore the conditions, with no change to any base-4 window or either Stoneham clock.

Equations (1)–(2) also expose the remaining freedom in propagation before initialization. Changing every \(N_n\) to \(N_n+\Delta D_n\) and every \(A_r\) to \(A_r+\Delta B_r\) preserves the recurrences, the determinant and the signed errors when the target becomes \(x+\Delta\). The literal initial values exclude all \(\Delta\ne0\). With those values fixed, the surviving obstruction is the carry comparison in (4), or the actual CRT phase meeting a specified avoiding cylinder. Bounding the number of cylinders gives no location for that phase.

## 4. Mandatory countermodel gate

**Finite certificate.** Both published controls were replayed as exact rationals with independently enclosed logarithm and Stoneham series. [Explicit Phase 54 \(j=6\) witness](../phase54/w2-ex-log-carry-opus.md#7-the-unanchored-two-clock-translation-barrier-at-q--243) · [Phase 54 engine card](../phase54/w1-log-paired-opus.md#7-engine-objective-for-w1-hail-wave-ii-repaired)

- **\(j=6\).** The replay reconstructs the midpoint offset, its joint cell, both denominators and both full 126-digit windows. The digit counts are \((0,46,58,22)\) and \((0,54,49,23)\), with zero protected shifts on both clocks. The actual \(x\) has 29 and 32 protected shifts. Of the 46 absolute large-prime \(L_{243}\) anchors, 45 fail, including 73, and the translated \(N_{242}\equiv1\bmod9\). Replacing \(\Delta\) by \(\Delta-35/32\) restores \(N_{242}\equiv0\bmod9\), keeps both denominators, gives \(0<x+\Delta-35/32<1\) and preserves both zero-free windows and protection counts. Its absolute 73-anchor still fails because the adjustment is 73-integral.
- **`ab002c1f…`.** The preserved \(S_{18}\) denominator and the signed error produce the same clearing shift and precision floor. Each of the original and translated spans has 28 distinct width-61 words, and the two sets are disjoint. The proxy uses \(\{1,2\}\) in the entire 45-digit window, while the companion uses all four digits there. The order-18 congruence applies with \(q=9\) in the \(2q\) family and fails, since \(N_{18}^{\sharp}\equiv6\bmod9\). Adding the integer 3 to the offset restores it on the unrestricted phase circle, preserving the word, denominator and error.
- **Propagation and signed scorer.** Both nonzero offsets violate the literal Legendre seed \(N_0=0\), and a common translation of the logarithmic sequence would violate \(A_0=0\). Without this initialization the propagated recurrences and determinant accept both. The signed test actually certifies the translated \(j=6\) window from the translated bracket. The signed approximation error, precision margin and card count are invariant in the card control. Treat a positive signed certificate as a certificate of the word for the supplied literal heads, and require the actual word to pass the desired digit predicate.

## 5. Wave II exchange

- **Seed and CRT.** Use \(A_0=0\), \(N_0=0,N_1=2\) and equations (1)–(2) to initialize full heads. For orders \(q-1,2q\) remove 3 from the common translation denominator by Theorem 1. The 3-primary absolute constraints on their own contribute no further pruning to the physically admissible phase set. Formula (5) gives the remaining components and their exact cancellation classes.
- **Signed output.** Given \((q,p)\), use \(s=(p+1)/2\), \(D=(p+1)/2\) when \(q<p<4q/3\). Pass the scaled endpoint floors (4) to the carry code along with the window length and shift. For a singleton, test its actual digits. For a larger interval, carry the interval into the test including endpoints and their signs. An optional second coordinate uses the same interval with multiplier 9. The existing [paired-log engine](../../scripts/arithmetic_engine/paired_log.py) accepts only its documented finite pair specs. This lane supplies a standalone signed replay and leaves engine integration to the coordinator.
- **Language to intersect.** The Phase 54 two-letter assumption on *both* \(x\) and \(9x\) gives \(O(D)\) distinct words by the [product carry proof](../phase54/w2-ex-log-carry-opus.md#4-linear-collapse-of-jointly-avoiding-window-words). The replay obtains 576 distinct words and 640 ordered-alphabet incidences at \(D=126\) by independent right-to-left carry enumeration. A single fixed two-letter alphabet on \(x\) alone gives \(2^D\) words. The card proxy explicitly escapes in the second coordinate while remaining in the first. Treat the zero-free \(j=6\) windows, which use three symbols each, as a different predicate from either two-letter language.
- **Open implication.** Prove that the signed phase interval misses the single-coordinate avoiding language, or hits a specified protected cell, on an unbounded sequence of levels. The new congruences and the 576-word joint language leave this implication open.

## 6. Exact replay and provenance

**Finite certificate.** The computation checks Theorem 1 for \(m=1,\ldots,8\), independently reconstructs selected numerators by Laurent multiplication through order 486, and reconstructs the logarithmic sums independently through \(q=243\) at the five powers of 3 in that range. For \(m=2,\ldots,8\) it takes the least prime \(p>3^m\). Both the bracket in (3) and the original \((S_{q-1},L_q)\) bracket give the same singleton signed window as an independent fixed-point Taylor enclosure of \(\ln2\). The three new levels \(q=729,2187,6561\) have a zero at position \(368,1106,3285\) respectively, counted from the first base-4 digit after the radix point. The congruences are uniform paper results. The replay checks \(v_3(N_{q-1})=v_3(N_{2q})=2\) on these eight levels only.

Replay [phase55_w1_log_num_sol.py](../../scripts/phase55_w1_log_num_sol.py) on Hail with:

~~~sh
python3 -I -B scripts/phase55_w1_log_num_sol.py
python3 -I -B -O scripts/phase55_w1_log_num_sol.py
~~~

The source audits its AST for float and complex literals and names, true division and assertions. Runtime checks use explicit exceptions. The finite replay uses standard-library integers and fractions, deterministic enumeration and ASCII LF stdout.

- Base receipt `9407400e45ae9e3b33778b608d69cd4a0f5775ef`. Phase 54 verified math commit `963f0f3592bd89d76ec3077549c71da071d96572`. The script was a new untracked input at replay time. The harness copied its exact LF bytes to a temporary directory on Hail (Linux 7.0.0-43-generic x86_64, Python 3.14.4) and checked that the input bytes were unchanged after both runs.
- Script SHA-256 `d5649fb027f131c8bab78189bd74f44084bccdcf2338743f697656fb1305841e` (after R1-LogA-Grok M1/N1/N2 repair; pre-repair Hail SHA-256 `20904a5a3870eb55c8249d3d213bcc0ac3b6edca6899ec38c6dabd824836b658`).
- Stdout SHA-256 `9903ffa83a2757a2c7800690e1fae5540341f536ef6a6b461b1b8b99f7cad501`. Both modes completed with exit 0, zero stderr bytes and byte-identical 808-byte stdout.
