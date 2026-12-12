# A placed block of short rational tests for ln 2

**Paper proof.** On an explicit infinite subsequence of packets, the first Stoneham labels include \(h\) threes followed by zero, with another zero two starts later. The same pattern occurs twice in the removal window. At each copy, a single Taylor numerator decides **exactly** whether any of its \(h+1\) short rational tests hits. Every such hit has a forward zero and certifies a genuine packet match. The exceptional continuous entry-phase set consists of \(3^h\) explicit intervals of equal real length \(3/(4K)\) (and the induced integer numerator-residue intervals have sizes \(\lfloor 3M/(4K)\rfloor\) or \(\lceil 3M/(4K)\rceil\)). The two tests use one origin with an explicitly determined lag.

**Open.** I have not proved that the designated numerator escapes the exceptional intervals on infinitely many packets. Their small total length is a statement about varying the origin. The paired-window control gives actual nonzero translates that land in both exceptional sets. No unconditional change in \(D^-(\ln 2;4)\) follows, and `OB-12` remains Open.

Phase 59 Wave I, B2. Mathematical baseline \(\mathtt{530d2a864db055eeb0e6638b9ebf73c4c45c5ab2}\), receipt checkout \(\mathtt{2a5b64e0506d4ee2f386bba8f797b2d068c5f722}\). The previous full-word alternatives, label-count estimate, forward-zero implication and fixed head are in [the Phase 58 exchange, §§1–4](../phase58/w2-ex-log-b1b2-astra.md). The removal geometry and the surviving numerator are in [B1](../phase58/w1-b1-log-filter-sol.md) and [B2](../phase58/w1-b2-log-surviving-astra.md).

## 1. Where to put the hit

Write \(X=\ln 2\), \(S=\sum_{b\ge1}2^{-3^b}/3^b\), \(R=X-S\), and \(d(x)=[\lfloor4x\rfloor]_4\), using least residues. For \(q=3^a\ge9\), use the \(q\) binary shifts \(i_j=q+1+2j\), \(0\le j<q\), in \(B_q\). The starts in \(W_q\) have \(i_j\le5q/4\). Put

\[
 s=\sum_{b=1}^a\frac{2^{-3^b}}{3^b},\quad G_i=2^is,\quad
 H_i=\sum_{m\le i}\frac{2^{i-m}}m,\quad Y_i=H_i-G_i.
\]

The labels are \(b_j=d(3G_{i_j})\), the short digits are \(d(Y_{i_j})\), and the genuine digits are \(d(2^{i_j}R)\). The core-tail clearance in Phase 58 identifies \(b_j=d(3\cdot 2^{i_j}S)\).

**Paper proof.** For \(1\le b\le a\), the difference \(q-3^b\) is divisible by \(2\cdot3^{b-1}\), so \(2^{q-3^b}\equiv1\bmod 3^b\). Consequently

\[
 q2^q s\equiv\sum_{b=1}^a q/3^b=(q-1)/2\pmod q,\qquad
 G_{i_j}\equiv-4^j/q\pmod1,\qquad b_j=d(-3\cdot 4^j/q).
 \tag{1}
\]

In particular the actual clock origin is specified by \(q\) alone. The phase \(-3\cdot4^j/q\) repeats after \(p=q/9\) starts, since \(4^{q/9}\equiv1\bmod(q/3)\). This follows by cubing \(4=1+3\) successively, increasing the 3-adic valuation of the difference from 1 by one each time.

Take \(u=2^J\), \(J\equiv5\bmod12\), and impose the narrower open strip

\[
 96/13<q/u<37/5 .
 \tag{2}
\]

This lies in B1's strip \(36/5<q/u<37/5\). Infinitely many \(a,J\) satisfy (2) by the same dense irrational rotation \(a\log_2(3)/12\), restricted to the corresponding nonempty open arc. Here \(h=\lfloor\log_4q\rfloor-1=(J-1)/2\), so \(4^h=u/2\). For \(1\le j\le h\) we have \(0<3\cdot4^j/q<1/4\), hence \(b_j=3\). At \(j=h+1\) the phase is \(-6u/q\), with fractional part in \((0,1/4)\). At \(j=h+3\) it is \(-96u/q\), with fractional part \(13-96u/q\in(0,1/4)\). Thus for \(t=1+rp\), \(0\le r\le8\),

\[
 (b_t,\ldots,b_{t+h})=(\underbrace{3,\ldots,3}_{h},0),
 \qquad b_{t+h+2}=0.                                           \tag{3}
\]

All nine copies and guards lie in \(B_q\) for sufficiently large \(q\). The copies \(r=0,1\), including the guards, lie in \(W_q\), since \(|W_q|=q/8+O(1)\) and \(p=q/9\). Each of the \(h+1\) tested rows has a zero among its next \(h\) labels when \(h\ge2\). If its short digit is a hit but its genuine digit differs, the positive error \(2^iR-Y_i<1/(i+1)\) has crossed a quarter boundary. Each of the next \(h\) genuine digits is then zero because \(4^{h+1}/(i+1)<1\). This proves the claimed restoration from every short hit in (3).

## 2. The exact short numerator test

**Paper proof.** Fix one copy, put \(\ell=i_t\), \(K=4^h\), \(y=Y_\ell\), and define

\[
 d_j=\sum_{k=1}^{2j}\frac{2^{2j-k}}{\ell+k},\qquad
 D=d_h,\qquad Y_{\ell+2j}=4^j y+d_j.                           \tag{4}
\]

There is no core insertion within the block. In particular \(d_0=0\), \(4^{h-j}d_j\le D<K/(\ell+1)<1/4\). Write \(P=[\lfloor Ky\rfloor]_K\), using exactly \(h\) base-4 digits, including leading zeros. A short hit occurs in (3) **if and only if**

\[
 P\text{ contains a digit }3\quad\text{or}\quad
 \{Ky+D\}\in[0,1/4).                                           \tag{5}
\]

Indeed, the digits of \(P\) are the first \(h\) digits of the frozen phase \(y\). If any short digit differs from the corresponding frozen digit at row \(j<h\), some integer \(m\) satisfies \(4^jy<m/4\le4^jy+d_j\). Multiplying by \(4^{h-j}\) puts the final short phase \(Ky+D\) in \([4^{h-j-1}m,4^{h-j-1}m+D)\). Its digit is zero. Whenever the final digit is nonzero, all preceding short digits therefore equal the frozen digits. This proves both directions, also when a short phase lands exactly on a boundary.

Let \(\mathcal C_h\) be the integers in \([0,K)\) with all \(h\) digits in \(\{0,1,2\}\). The short tests miss every row exactly on this disjoint union of entry phases.

\[
 \{y\}\in\mathcal E(D)=
 \bigcup_{c\in\mathcal C_h}
 \left[\frac{c+1/4-D}{K},\frac{c+1-D}{K}\right).
 \tag{6}
\]

For a word \(c\) the last test misses precisely when \(1/4-D\le\{Ky\}<1-D\). Since \(0\le D<1/4\), neither endpoint crosses outside that word. There are exactly \(3^h\) intervals and their total length is \((3/4)^{h+1}\). A certificate can use the \(h\) digits in (5) and one rational comparison without constructing the union.

**A congruence for the surviving integer.** At either copy in \(W_q\), let \(T=2^{\lfloor\log_2\ell\rfloor}\), let \(M_\ell\) be the odd part of \(\mathrm{lcm}(1,\ldots,\ell)\), and put \(L=T(q/3)\), \(M=M_\ell/q\). Phase 58 gives \(LMY_\ell=Lk+w\) in integers with \(0\le w<L\). The ternary pole of the reduced head is exactly \(q/3\). With \(\sigma=w/L\), the entry phase is \(([k]_M+\sigma)/M\). Thus (6) rejects exactly the designated residues

\[
 \left\lceil M(c+1/4-D)/K-\sigma\right\rceil
 \ \le [k]_M <
 \left\lceil M(c+1-D)/K-\sigma\right\rceil
 \quad(c\in\mathcal C_h).                                       \tag{7}
\]

This gives a sharp obstruction to selecting a hit from a partial congruence. Denote the interval for \(c\) in (6) by \([\alpha_c,\beta_c)\). For fixed \(w\) and \(k\equiv v\bmod m\), \(m\mid M\), \(0\le v<m\), the number of missing residues is exactly

\[
 \sum_{c\in\mathcal C_h}
 \left(\left\lceil (M\beta_c-\sigma-v)/m\right\rceil
       -\left\lceil (M\alpha_c-\sigma-v)/m\right\rceil\right).     \tag{8}
\]

The difference of ceilings counts the integers of one arithmetic progression in each half-open interval. If \(3M\ge4Km\), every component contains a representative of **every** such class, since its width in units of the class spacing is at least one. Thus even the full ternary and dyadic seed together with that congruence cannot force a hit on this block from the row lattice alone. The exact anchored numerator in (7) can decide it.

**Two blocks at one origin.** Their short entry phases obey \(y'=4^p y+d_p\), with \(d_p\) given by (4) using the first entry. For any interval \(I\) in (6), \(4^p|I|=3\cdot4^{p-h-1}\) is integral. Mapping \(I\) by \(y\mapsto\{4^p y+d_p\}\) therefore covers the circle a whole number of times. For any measurable \(E\), the subset mapping into \(E\) has length \(|I|\,|E|\). Summing over \(I\) and applying (6) at the second entry gives simultaneous failure length exactly \((3/4)^{2(h+1)}\) on the first entry circle. Iterating through the nine copies gives \((3/4)^{9(h+1)}\). This calculation uses the actual Taylor lag at each step and a varying initial phase. The literal logarithm designates just one initial phase per packet.

There is also a simultaneous obstruction on the first numerator grid. Put \(\lambda=3/(4K)\), \(\Lambda=4^p\). Each first exceptional interval has length \(\lambda\); if \(\Lambda\lambda\ge2\), its image before circle reduction contains a full integer unit cell. The preimage there of any specified second exceptional interval has length \(\lambda/\Lambda\). Thus every first congruence class in (8) contains a phase missing **both** blocks when \(M\lambda\ge m\Lambda\). That representative propagates with the stated lag. This concerns the projected lattice. BA-268 below also keeps the earlier fresh-prime tests.

For a single real translate \(\Delta\) held fixed across all packets, each map \(\Delta\mapsto\{Y_\ell+2^\ell\Delta\}\) preserves normalized circle length. The measure of shifts missing at least one of the nine tests at packet \(q\) is at most \(9(3/4)^{h+1}\). These bounds sum over the exponents \(a\), since \(h+1=\lfloor a\log_4 3\rfloor\). Bounding each tail union by the tail sum proves that almost every fixed translate passes all nine tests on every sufficiently large packet of (2). This measure assertion does not locate the prescribed point \(\Delta=0\).

## 3. The terminal floor and the agreeing word

**Paper proof.** Use precisely the Phase 58 rational head. Put \(e=3q-1\), \(Q=M_e\), \(t_*=3q+\lceil\log_2Q\rceil+2\), \(v=2^{t_*+3}Q\), \(z=v/(3v+1)\), \(m_*=2\lceil(t_*+4)/4\rceil\), and \(f=2\sum_{j=0}^{m_*-1}z^{2j+1}/(2j+1)\). Its reduced denominator is coprime to \(Q\) and \(0<X-f<2^{-t_*}\). Define

\[
 v_S=2^{1-3q}/(3q),\quad x_-=f-s-v_S,\quad x_+=f-s+2^{-t_*},
 \qquad A_\pm=\lfloor2^{e+2}x_\pm\rfloor .
\]

The true remainder lies strictly between these endpoints and \(A_+-A_-\in\{0,1\}\). Put \(w_*=2\lfloor5q/8\rfloor\), the **last even shift** of \(W_q\). There is disagreement anywhere on \(W_q\) if and only if

\[
 A_+=A_-+1\qquad\text{and}\qquad 2^{e-w_*}\mid A_+.             \tag{9}
\]

Indeed at shift \(i\) the digit is \([\lfloor A_\pm/2^{e-i}\rfloor]_4\). Incrementing \(A_-\) changes it exactly when the increment lands on a multiple of \(2^{e-i}\). These powers are nested on \(W_q\). This includes \(A_+=0\) and signed floors. The divisibility test alone would accept some equal terminal floors.

There is a Diophantine form with a prescribed numerator class. Write \(f=U/V\) reduced with \(V>0\), \(B=2^{w_*+2}\), \(c=2^{w_*+1-q}\) and \(\epsilon=X-f\). By (1), \(Bs\equiv-c/q\bmod1\). Equation (9) means that \((Bx_-,Bx_+]\) contains an integer. Equivalently there is an integer \(m\equiv-c\bmod q\) satisfying

\[
 \epsilon-2^{-t_*}\ \le X-\frac{m}{qB}<\epsilon+v_S .           \tag{10}
\]

In particular \(3\nmid m\). The completely rational decision uses \(r=[qBU+cV]_{qV}\) and is

\[
 r<qVBv_S\qquad\text{or}\qquad qV-r\le qVB\,2^{-t_*}.           \tag{11}
\]

These are the two signed distances from \(Bf+c/q\) to an integer. Equality is included only on the second outer boundary, as required by the floor convention. **Conditional.** If (9) recurs, Phase 58 gives at least \(7q/32-O(\sqrt q\log^2(2q))\) true matches on each such packet and \(D^-(X;4)\le5/12\) on recurrence. Base-4 normality of \(S\), used in that discrepancy implication, is **External input** in [the prior proof](../phase58/w2-ex-log-b1b2-astra.md#3-a-fixed-rational-test-for-the-whole-word).

On the agreeing windows one can test the common rational word directly. At either \(\ell\) from (3), let \(U_\ell=[\lfloor 4K\,2^\ell x_-\rfloor]_{4K}\), with \(h+1\) base-4 digits. The block misses a common match exactly when

\[
 \lfloor U_\ell/4\rfloor\in\mathcal C_h,\qquad [U_\ell]_4\in\{1,2,3\}.
 \tag{12}
\]

Its complement forces a genuine match in this very block when (9) fails. This supplies a test at the same two origins even if the short cut is inconclusive. Equivalently \(U_\ell\) is obtained by shifting \(A_-\) right by \(e-\ell-2h\) bits and reducing modulo \(4K\). If (9) holds the suffix alternative already applies. The argument for (5) itself works in either case.

## 4. Restoration and the BA-268 adverse control

**Paper proof.** For B1 take the same \(q,J,W_q\) from (2), the \(5,7\) rays \(F_d=d^{-1}\sum_{j\ge0}2^{-(d2^j+j)}\), and \(Z=R-F_5-F_7\). On \(W_q\) their two cuts coincide at integral \(K_i\). Thus the filtered Taylor head is \(Y_i-K_i\). Restore \(K_i\) in absolute comparisons and use \(2^iR=2^iZ+K_i+\eta_i\) for the real phase, with \(0<\eta_i<(24/35)2^{-15q/148}\). For the long Taylor cut \(N=10u-1\), the restored head on \(W_q\) is \(2^{i-N}(H_N-G_N)\), with error \(<2^{i-N}/(N+1)\). Across a ray insertion restore the new head and its compensating tail as in Phase 58 (8). Subtracting any further integral ray head changes \(LMY_i\) by a multiple of \(LM\), preserving (7) in full. The second occurrence above comes from the period of the **literal** clock, and its phase from the Taylor lag. No extra ray is needed.

Use the BA-268 translate with \(i_0=q+1\), \(A\) the part of \(\mathrm{lcm}(1,\ldots,\lceil i_0/3\rceil)\) coprime to 210, and \(B_0\) nine times the product of the fresh test primes. Choose \(z_0\equiv-\lfloor A2^{i_0}X+1/2\rfloor\bmod A\), \(z_0\equiv0\bmod B_0\), or the nonzero avoiding class on the same clearance arc if needed. Add the *same* \(\Delta=z_0/(2^{i_0}A)\) to the total, remainder and translated heads across the packet. Keep \(S,F_5,F_7\) fixed. BA-268 gives \(\|2^i(X+\Delta)\|<1/(200q)\) from entry through the end of the post-insertion window \(I_+\), for large admissible packets. This includes \(W_q\) and the guards. [BA-268 construction and its size estimate](../phase58/w2-ex-log-b1b2-astra.md#4-one-origin-across-the-insertion)

- The translated digits there equal \(d(-G_i)\). With \(v=\lfloor12\{G_i\}\rfloor\), the pair is \(([v]_4,3-\lfloor v/3\rfloor)\), always off diagonal. No guarded short hit on either placed block is possible. Both translated entry numerators consequently satisfy (7), with their actual lag. The full seed \(w\) is preserved on all \(W_q\) since \(A\mid M_i/q\) and \(2^i\Delta\) has denominator dividing \(A\).
- The translated endpoints \(x_\pm+\Delta\) and translated restored long cut have the same digit \(d(-G_i)\) on \(W_q\). Indeed \(\{G_i\}\) has denominator \(q\) and distance at least \(1/(4q)\) to every quarter boundary. The core tail, endpoint width and long-cut error are exponentially small there, and the perturbation from the translated total is \(<1/(200q)\). Thus (9)–(11) with the translated head fail and both blocks satisfy (12). The calibrated digits on \(I_-\) and \(I_+\) likewise have zero matches although the raw 5-insertion can create matches.
- At entry the increment \(2^{i_0}\Delta\) belongs to the \(1/A\) circle grid. The literal fixed \(f\) has denominator coprime to \(A\mid Q\). Even allowing a different rational head of denominator coprime to \(A\), preservation of the exact signed comparison would require the increment to have reduced denominator both dividing \(A\) and coprime to \(A\). Only the zero circle class qualifies. The unwrapped fixed comparison determines the integer lift as well. Translating \(f\) and the total together gives the control in the preceding bullets. The absolute veto leaves the membership of the designated residual class in (7) to be decided.

**Wave II handoff.** Use shifts \(\ell=q+3,\ q+3+2q/9\) on (2), followed by their next \(h\) starts. Apply (5) or the exact residue bands (7) to the restored Taylor numerator. Use (9) or (11) to decide terminal disagreement for the one fixed \(f\). On agreement use (12) with the same \(A_-\). The missing arithmetic implication is escape from either exceptional set at one of the two literal entries for infinitely many \(q\). The translated control meets both exceptional sets on the same origin while failing the absolute coprime anchor.

## 5. Finite certificate

The [standalone verifier](../../scripts/phase59_w1_b2_log_astra.py) uses integer and rational arithmetic. The embedded AST audit rejects floating and complex literals, names and attributes, true division and removable assertions. It exercises eight negative probes.

**Finite certificate.** For \(2\le a\le10\), the verifier compares (1) with the original modular core sum at every packet start. An integer search from \(a=2\) finds the first solution of (2) at \((a,J,h)=(3306,5237,2618)\). All nine placements and both guards are verified there using modular powers. Only the clock is evaluated at that size.

For \(h=1,2,3,4\), the verifier partitions the whole entry circle at every discontinuity of the short digits and of (5)–(6), then compares the three decisions at every endpoint and in every open cell. The 4,268 probes include wraparound. Exact enumeration checks (8) on three choices of seed, mask and divisor for each \(h\). A separate intersection of rational intervals checks the two-block volume for three shifts. The 120 synthetic terminal cases include negative floors, equal terminal floors, exact lower and upper strip boundaries and a carry through zero.

For \(q=9,27,81,243\), the literal counts on \(W_q\) are respectively \(0,0,3,6\). An independent positive Taylor enclosure checks the fixed coprime word on the entire packet. At \(q=243\) both the published finite lift and a lift using the smaller BA-268 cutoff \(\lceil244/3\rceil=82\) give zero genuine matches on all 47 even shifts from 244 through 336, zero guarded short hits on \(W_{243}\), and no terminal disagreement there. Both preserve every seed tested and fail the literal fixed anchor. On the literal window the two guarded short hits are at 272 and 294. The latter is the zero in the shorter placed block beginning at 292.

**Larger literal witnesses.** The two prescribed entries \(\ell=q+3\) and \(q+3+2q/9\) can also be tested whenever their finite label words qualify directly. On \(q=59{,}049\) the guarded short hits in those blocks occur at binary shifts \(59{,}056,59{,}060,59{,}062\) and \(72{,}174,72{,}184\), respectively. On \(q=14{,}348{,}907\) they occur at \(14{,}348{,}910,14{,}348{,}920\) and \(17{,}537{,}576\), respectively. Every listed shift is also a **genuine match at the very same row**. These two exponents are outside (2) with the required class of \(J\). The guard after each reported hit is verified separately. In particular \(q=59{,}049\) does not have a forward zero within \(h\) after the terminal zero of its first run.

For these larger witnesses, at each of the two entries the verifier sums \(\lfloor2^{80}[2^{\ell-m}]_m/m\rfloor\) over the noncore \(m\le\ell\). After division by \(2^{80}\) this is a lower bound for \(Y_\ell\), up to an integer, with error less than \(\ell\,2^{-80}\). The script restores the short offsets from (4) and independently restores the genuine tail through \(2h+80\) further Taylor indices with a positive geometric error bound. All reported digits have a single possible floor. At \(q=59{,}049\) an independent interval computation of \(2\operatorname{atanh}(1/3)\) verifies every genuine digit through the two guards. These finite certificates impose no sampling assumption on the literal origin.

Run from the repository root.

~~~sh
python -I -B scripts/phase59_w1_b2_log_astra.py
python -I -B -O scripts/phase59_w1_b2_log_astra.py
~~~

Windows 11, CPython 3.13.13, and Hail Linux x86_64, CPython 3.14.4, each ran the isolated verifier in both modes. Hail executed the identical source bytes via a memory-backed file. All four processes exited 0, had empty stderr and produced the same byte-for-byte ASCII/LF output. Hail took 32.06 and 29.66 seconds, respectively. Local source hashes agreed before and after verification.

- Script, 16,880 bytes, SHA-256 `a55021db51764af2b16d2adbd42734862f7054284af2d3c8a4e33f1e05517da0`.
- Stdout, 749 bytes, SHA-256 `83ca3a5590092291466a80c4d69b837a45930332757dd9cfface95b55a21755b`.
- Stderr, 0 bytes, SHA-256 `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855`.

The paper arguments received author self-review. Cross-model review is not independent human peer review. Infinitely many genuine fourth-label matches for the literal logarithm remain **Open** here.
