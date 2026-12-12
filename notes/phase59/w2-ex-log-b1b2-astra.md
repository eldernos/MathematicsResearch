# Where the placed logarithm test works

**Paper proof.** Write \(q=3^a\) and \(h=\lfloor\log_4q\rfloor-1\). Among \(a\ge3\), a label word of \(h\) threes followed by zero occurs exactly when \(q>12\cdot4^h\). The qualifying exponents have gaps of four or five. The exponents for which the terminal zero also has a forward zero within \(h\) rows have the same natural density, \(1-\log_4 3\). Every \(a\ge7\) admits a word of \(h-3\) threes followed by **two** zeros in the original window. Both Taylor rays with odd parts 5 and 7 remain in the head throughout.

**Conditional.** Let \(M\) count short Taylor matches on the window and \(H\) count genuine matches on the whole packet. If \(M\ge c q^{4/5}\) for a fixed \(c>0\) on unbounded packets, then \(H\ge (c/2002)q^{4/5}\) eventually on those packets. The proof counts all zero labels following a false hit and removes the logarithmic loss in the Wave I implication.

**Finite certificate.** There is a guarded original-head hit, genuine at the same row, on **each** of the eleven consecutive packets \(3^5,\ldots,3^{15}\), allowing the length and entry to vary. There are also guarded literal blocks on which both tests miss. **Open.** No escape of the fixed literal numerator on an unbounded sequence is proved here.

The mathematical baseline is 530d2a864db055eeb0e6638b9ebf73c4c45c5ab2. The inputs are [B1, original head, transfer and absolute anchor](w1-b1-log-short-hits-sol.md) and [B2, actual clock, placed tests and terminal words](w1-b2-log-placed-hit-astra.md).

## 1. Classifying the placements

Let \(X=\ln 2\), \(S=\sum_{b\ge1}2^{-3^b}/3^b\), \(R=X-S\), and \(d(x)=[\lfloor4x\rfloor]_4\), with least residues. The packet rows are \(i_j=q+1+2j\), \(0\le j<q\). The window \(W_q\) consists of rows with \(i_j\le5q/4\). Its length is \(L=\lfloor5q/8\rfloor-(q-1)/2\). Write \(Q=q/3,\ p=q/9,\ K=4^h\). The label at row \(j\) is \(b_j=d(3\cdot2^{i_j}S)=d(-4^j/Q)\). Indeed \(2^{q-3^b}\equiv1\bmod 3^b\) for \(1\le b\le a\), and the omitted core tail has insufficient size to change a label anywhere on the packet. The order of 4 modulo \(Q\) is \(p\). Thus the positive residues \(r=[4^j]_Q\) traverse all \(r\equiv1\bmod3\) in \([1,Q)\) once per period. [B1, §1](w1-b1-log-short-hits-sol.md#1-audit-of-the-transfer) · [B2, §1](w1-b2-log-placed-hit-astra.md#1-where-to-put-the-hit)

**Paper proof.** Let \(s\ge1\), \(T=4^s\), and use \(3^s0\) hereafter as word notation for \(s\) threes followed by zero. This word begins at \(j\) exactly when

\[
                  \frac{3Q}{4T}<r\le\frac{Q}{T}.                 \tag{1}
\]

Its phase cylinder is \([1-1/T,1-3/(4T))\). Substitution of \(1-r/Q\) gives both endpoint conventions. For \(s=h\), put \(u=q/K\in[4,16)\). The allowed residues must satisfy \(u/4<r\le u/3\). Only \(r=4\) can qualify, exactly for \(u\ge12\). Equality would require a power of three divisible by four. Thus all full placements have \(j\equiv1\bmod p\). For \(q\ge729\) on this family, the first two copies \(j=1,1+p\), including \(h\) rows beyond the terminal zero, lie in \(W_q\). Indeed \(q/72\ge2h+3\) from \(a=6\) onward, by induction as \(h\) increases by at most one per step. This supplies the room between \(p\) and \(L\).

Set \(\alpha=\log_4 3,\ \delta=1-\alpha\). The full-word condition is \(\{a\alpha\}\ge\alpha\), equivalently \(\{a\delta\}<\delta\) for \(a\ge3\). Irrationality follows from unique factorization. The indicator is \(\lfloor a\delta\rfloor-\lfloor(a-1)\delta\rfloor\). The exponents are precisely \(\lceil n/\delta\rceil\) for \(n\ge1\), beginning \(5,10,15,20,25,29\). Since \(4<1/\delta<5\), full words cannot occur at consecutive powers. This classification covers the entire clock period, including alternative starting rows.

For a full placement the phase at the terminal zero is \(\theta=1-12/u\). The subsequent \(h\) labels are the first \(h\) digits of \(v=4\theta\in(0,1)\). Its first digit is zero throughout \(12<u<64/5\). If the guard must be **exactly two rows later**, as in B2, then \(16\theta\in[m,m+1/4)\) for some \(0\le m\le3\). This gives all four strips

\[
 \frac{192}{16-m}\le u<\frac{768}{63-4m},\qquad 12<u<16.
\]

B2's strip \(192/13<u<74/5\) lies in the \(m=3\) component. All four are available without a congruence on the dyadic exponent.

More generally \(u=4^{1+\{a\alpha\}}\). On \(\alpha\le\{a\alpha\}<1\), the map to \(v\) is increasing with inverse derivative bounded by \(1/(3\log4)\). For fixed \(k\), the set of \(v\) whose first \(k\) digits omit zero is a finite union of intervals of total length \((3/4)^k\). Irrational rotation equidistribution bounds the upper density of unguarded full placements by \((3/4)^k/(3\log4)\), since eventually \(h\ge k\). Letting \(k\) increase proves the claimed guarded density. The gap-of-four-or-five statement applies to the full words before testing the guard.

**External input.** The preceding guard-density step uses the one-dimensional irrational rotation theorem only for finite unions of intervals in the exponent parameter. No assertion about equidistribution of a logarithm remainder enters it. [Tao, 254B Notes 1, Exercise 5](https://terrytao.wordpress.com/2010/03/28/254b-notes-1-equidistribution-of-polynomial-sequences-in-torii/)

**Paper proof on consecutive powers.** For \(s=h-3\ge1\), choose the largest \(r\equiv1\bmod3\) at most \(Q/T\). The interval

\[
                \frac{15Q}{16T}<r\le\frac QT                     \tag{2}
\]

has width \(Q/(16T)=4q/(3K)\ge16/3\), so it contains that residue. Its word is \(3^s00\). The unique first-period entry and both zeros fit in \(W_q\) by the same room estimate. Even without the second zero, (1) guarantees \(s=h-2\) whenever \(s\ge1\), since its interval then has the same width. The verifier uses the longest available guarded word among \(s=h,h-1,h-2,h-3\) with \(s\ge1\), breaking ties by the first row of the first period. It tests the guard within the full \(h\)-row carry horizon. At \(a=5,6\) it finds positive lengths 1 and 2 directly.

## 2. One numerator, one carry, two exceptional sets

Write \(Y_i=\sum_{m\le i,\ m\notin\{3,9,\ldots\}}2^{i-m}/m\), and \(\tau_i=2^iR-Y_i\in(0,1/(i+1))\). At a placed entry \(\ell=i_j\) set \(y=Y_\ell\). For the next \(s\le h\) steps set \(D_0=0\) and

\[
 D_{r+1}=4D_r+\frac{2}{\ell+2r+1}+\frac1{\ell+2r+2},
 \qquad Y_{\ell+2r}=4^r y+D_r .
\]

There is no core insertion on these rows. Put \(D=D_s,\ \eta=\tau_{\ell+2s}\). Then \(T\tau_\ell=D+\eta<1/4\), since \(4K\le q<\ell+1\). For the short word the terminal-scale values \(4^{s+1}y+4^{s+1-r}D_r\), \(0\le r\le s\), increase by a total of \(4D<1\). Their floors switch at most once from \(P=\lfloor4^{s+1}y\rfloor\) to \(P+1\), at the first value reaching \(P+1\). The short digit at row \(r\) is the corresponding floor shifted right by \(2(s-r)\) bits, modulo four. The genuine word uses the one floor \(\lfloor4^{s+1}(y+\tau_\ell)\rfloor\) at every row. This convention covers exact carries, signed floors and wraparound.

**Paper proof.** Let \(\mathcal C_s\) be the \(s\)-digit base-4 words with digits in \(\{0,1,2\}\), identified with their integers, allowing leading zeros. For \(0\le d<1/4\) put

\[
 E(d)=\bigcup_{c\in\mathcal C_s}
       \left[\frac{c+1/4-d}{T},\frac{c+1-d}{T}\right).
\]

The short tests miss every row of \(3^s0\) exactly when \(\{y\}\in E(D)\). To see this, if a short prefix digit changes from the frozen \(4^r y\) digit, multiplying the crossed quarter boundary by \(4^{s-r}\) puts \(Ty+D\) within \(D\) on the right of an integer. The terminal short digit is then zero. If the terminal digit is nonzero, every prefix digit is frozen. The genuine tests miss exactly when \(\{y+\tau_\ell\}\in E(0)\), equivalently \(\{y\}\in E(D+\eta)\). These are the same \(3^s\) intervals shifted left a further \(\eta/T\). In particular the simultaneous misses of the two block tests are precisely

\[
 \{y\}\in\bigcup_{c\in\mathcal C_s}
 \left[\frac{c+1/4-D}{T},\frac{c+1-D-\eta}{T}\right).          \tag{3}
\]

Their total length on the varying entry circle is \(3^s(3/4-\eta)/T\). No component crosses a word boundary. For a prefix \(c\in\mathcal C_s\), the strip \(\{Ty\}\in[1/4-D-\eta,1/4-D)\) gives short success with genuine block failure. The strip \([1-D-\eta,1-D)\) gives genuine success with short failure. On a guarded block the former case still produces a genuine hit at a successor. In fact any false short hit increases its digit by one modulo four, and its next \(h\) genuine digits are all zero because \(4^{h+1}\tau_i<1\). The terminal label itself guards every preceding row. A later zero within \(h\) guards the terminal row.

To read (3) on B1's integer lattice put \(E_\ell=\mathrm{lcm}(1,\ldots,\ell)/3\), \(L_\ell=2^{\lfloor\log_2\ell\rfloor}(q/3)\), \(m_\ell=E_\ell/L_\ell\), \(E_\ell Y_\ell=L_\ell k+w_0\), \(0\le w_0<L_\ell\). For each component \([a_c,b_c)\) of (3) the missed residue band is

\[
 \lceil m_\ell a_c-w_0/L_\ell\rceil
 \ \le [k]_{m_\ell} <
 \lceil m_\ell b_c-w_0/L_\ell\rceil .                           \tag{4}
\]

Use \(E(D)\) alone for the wholly rational short test. For the genuine test the rational terminal candidates below settle the word on agreement, with no approximation to \(\eta\) needed. At two entries separated by \(p\) rows the same recurrence gives \(y'=4^p y+D_p\) with the actual intervening insertions. An interval length for a variable \(y\) does not locate the prescribed \(k\).

## 3. Absolute recovery and the signed match count

Use B1's **one fixed unadjusted** head throughout. Set \(e=3q-1\), \(E^*=\mathrm{lcm}(1,\ldots,e)\), \(t=e+\lfloor\log_2E^*\rfloor+5\), \(m=\lfloor(t+3)/3\rfloor\), and

\[
 f=2\sum_{r=0}^{m-1}\frac{1}{(2r+1)3^{2r+1}},\qquad
 s_q=\sum_{3\le3^b\le q}\frac{2^{-3^b}}{3^b},\qquad
 v_S=\frac{2^{1-3q}}{3q}.
\]

Integration of the geometric series gives \(X=2\operatorname{atanh}(1/3)\) and \(0<X-f<2^{-t}\). For \(i\in W_q\) round

\[
 E_i\left(2^i(f-s_q)-\sum_{k=i+1}^{t}\frac{2^{i-k}}k\right),
 \qquad E_i=\mathrm{lcm}(1,\ldots,i)/3 ,
\]

to the nearest integer, equivalently floor after adding \(1/2\). The result is \(E_iY_i\). The ordinary Taylor tail beyond \(t\) and the atanh truncation each contribute less than \(1/16\) in absolute value, with opposite signs. This fixes the unwrapped numerator and the seed quotient in (4). B2's terminal floor argument needs just the precision of this same \(f\). [B1, §3](w1-b1-log-short-hits-sol.md#3-absolute-anchor-and-b2-handoff)

Put \(x_-=f-s_q-v_S\), \(x_+=f+2^{-t}-s_q\), \(A_\pm=\lfloor2^{e+2}x_\pm\rfloor\), and \(w=2\lfloor5q/8\rfloor\). We have \(x_-<R<x_+\) and \(2^{e+2}(x_+-x_-)<1\). One endpoint word is the genuine word on the **entire** packet. The endpoint words disagree anywhere on \(W_q\) exactly when

\[
                    A_+=A_-+1,\qquad 2^{e-w}\mid A_+.           \tag{5}
\]

At shift \(i\) their digits are \([\lfloor A_\pm/2^{e-i}\rfloor]_4\). Incrementing a terminal integer changes this digit exactly on reaching a multiple of \(2^{e-i}\), and these divisibility conditions are nested. After any disagreement the lower word has only threes, the upper only zeros. The suffix following \(w\) contains seven whole periods for \(q\ge9\), and each label occurs at least \(\lfloor q/36\rfloor\) times per period by the grid count. Thus (5) gives \(H\ge7\lfloor q/36\rfloor\). On agreement the integer

\[
 U_\ell=\left[\left\lfloor A_-/2^{e-\ell-2s}\right\rfloor\right]_{4T}
\]

settles the genuine placed word. A match occurs iff \(\lfloor U_\ell/4\rfloor\notin\mathcal C_s\) or \([U_\ell]_4=0\).

**Paper proof.** On \(W_q\) write \(z_i=[d(Y_i)-b_j]_4\), \(S_k=\sum_{i\in W_q}\mathrm{i}^{kz_i}\), where \(\mathrm{i}^2=-1\). The elementary fourth-root identity gives \(4M=L+2\Re S_1+S_2\). Define

\[
 c_\pm(i)=\left\lfloor\{4Y_i\}+4(2^i x_\pm-Y_i)\right\rfloor.
\]

These are bits. Indeed \(\tau_i>1/(2(i+1))\) by the retained next slot, while the scaled endpoint width satisfies \(2^i(v_S+2^{-t})<1/(4(i+1))\) throughout \(W_q\) for \(q\ge9\) (use \(i\le5q/4,\ t\ge3q+4\)). Thus \(0<2^i x_\pm-Y_i<5/(4(i+1))<1/4\). For the true bit replace \(2^ix_\pm-Y_i\) by \(\tau_i\). A carry gains a match for \(z_i=3\) and loses one for \(z_i=0\). The two rational candidate counts on the window are exactly

\[
 H_W^\pm=\frac{L+2\Re S_1+S_2}{4}
       +\sum_{i\in W_q}c_\pm(i)
        \bigl({\bf1}_{z_i=3}-{\bf1}_{z_i=0}\bigr).              \tag{6}
\]

In particular \(H\ge\min(H_W^-,H_W^+)\), and on failure of (5) both sides of (6) give the exact genuine window count. One can also take the smaller of the two *whole-packet* endpoint counts. No choice of sign may be made row by row. On a guarded placement, escape from (3) guarantees a genuine hit in the block or its guard. For disjoint blocks including their guards, these witnesses count separately. This couples the Fourier test, the rational tail restoration, and the placed-word test to precisely the same \(Y_i,A_\pm,b_j\).

## 4. A quantitative transfer without a logarithmic loss

**Paper proof.** Suppose \(h\ge1\), fix \(1\le k\le h\), and let \(V_k\) count window rows with fewer than \(k\) zero labels among their next \(h\) rows. Each false short hit outside this set has at least \(k\) genuine zero-label successors. Each genuine hit is among at most \(h\) predecessor windows. Counting incidences gives

\[
 M\le (1+h/k)H+V_k,\qquad
 V_k\le 2\bigl(\lfloor p/4^h\rfloor+1\bigr)
             \sum_{r=0}^{k-1}\binom hr3^{h-r}.                  \tag{7}
\]

For the second inequality each successor word occupies one cylinder of width \(4^{-h}\). It contains at most \(\lfloor p/4^h\rfloor+1\) points of the equally spaced period grid. There are at most two visits per grid point since \(L\le2p\). This prefactor is at most four. In particular \(k=1\) sharpens B1's error term on this window to at most \(4\cdot3^h\). Both (6) and (7) give lower bounds for the same \(H\).

Take \(k=\lceil h/1000\rceil\), \(z=1/256\), and \(\rho=256^{1/1000}(3+1/256)\). For \(r<k\), \(z^r\ge z^{h/1000}\). The binomial theorem bounds the sum in (7) by \(\rho^h\). The exact integer inequality \(256\cdot769^{1000}<256^{1000}4^{800}\) proves \(\rho<4^{4/5}\). Consequently

\[
 H\ \ge\ \frac{M-4\rho^h}{1001},\qquad
 4\rho^h=O(q^{\log_4\rho})=o(q^{4/5}).                         \tag{8}
\]

**Conditional.** The hypothesized signed surplus \(L+2\Re S_1+S_2\ge4c q^{4/5}\) now gives \(H\ge(c/2002)q^{4/5}\) eventually. More generally, for any \(\gamma>\log_4 3\), first take \(z\in(0,1)\) with \(3+z<4^\gamma\), then \(\varepsilon>0\) small enough that \(z^{-\varepsilon}(3+z)<4^\gamma\), with \(\varepsilon\le1\). Taking \(k=\lceil\varepsilon h\rceil\) in (7) transfers \(M\gg q^\gamma\) to \(H\gg q^\gamma\) on the same packets. The signed surplus itself remains an arithmetic hypothesis on the selected origin.

## 5. The same BA-268 origin on both sides of the test

**Paper proof.** Start at \(i_0=q+1\). Take the part \(G\) of \(\mathrm{lcm}(1,\ldots,\lceil i_0/3\rceil)\) coprime to 210. Choose \(z_0\equiv-\lfloor G2^{i_0}X+1/2\rfloor\bmod G\), imposing the BA-268 fresh-prime and factor-nine divisibilities by CRT. A neighbouring grid class is also available if required to make the class nonzero. Put \(\Delta=z_0/(2^{i_0}G)\). Use this single \(\Delta\) for \(X,R,x_\pm\), and add \(2^i\Delta\) to the short and filtered heads at every row. The core and both rays stay literal. [BA-268 construction](../phase58/w2-ex-log-b1b2-astra.md#4-one-origin-across-the-insertion)

On every sufficiently large packet, \(G\ge2^{\lceil i_0/3\rceil}/((\lceil i_0/3\rceil+1)\lceil i_0/3\rceil^4)\) by the binomial lcm bound. The translated total has distance \(O(2^{i-i_0}/G)\) from an integer. Through \(W_q\) and \(h\) further rows this is exponentially small. Since \(\{2^i s_q\}\) has denominator \(q\) with unit numerator, its quarter-boundary clearance is at least \(1/(4q)\). The genuine translated digit and both translated endpoint digits therefore equal \(d(-2^i s_q)\) there. For \(v=\lfloor12\{2^i s_q\}\rfloor\), the pair of label and digit is \(([v]_4,3-\lfloor v/3\rfloor)\), always off diagonal.

**The translated short count is exactly zero throughout the window.** B2 identifies the comparison phase \(\{-2^{i_j}s_q\}=[4^j]_q/q\). Its distance to the **lower** quarter boundary is \([4^{j+1}]_q/(4q)\). The residue is \(1\bmod3\). It equals 1 only for \(j\equiv q/3-1\bmod(q/3)\), since 4 has order \(q/3\) modulo \(q\). Every tested \(j\) through \(W_q\) and its \(h\)-row guard precedes that first index for sufficiently large \(q\). The lower clearance is consequently at least \(1/q\). The native short tail costs less than \(1/(q+2)\), and the exponentially small phase error is less than \(1/q-1/(q+2)\). Thus even subtracting the full \(\tau_i\) keeps the same off-diagonal digit. This resolves the single possible short hit left by B1's bound \(M\le1\). Equation (5) fails on the translated window, and **every** placed entry there with its block inside the controlled span lies in (3), including entries with an unguarded terminal zero. On this origin the signed Fourier combination is exactly \(-L\) and both carry corrections in (6) vanish. The exact recursion and (7)–(8) still apply.

The translated comparison uses \(f+\Delta\). Inserting the **fixed literal** \(f\) in the same absolute recovery formula gives \(E_iY_i\). The translated numerator differs by the nonzero integer \(E_i2^i\Delta\), while \(G\mid m_i\) preserves the seed. Absolute recovery alone gives no inequality for the location of its selected quotient in (4). When working with a filtered short head \(Y_i-P_i\), first add the deleted terms \(P_i\) cut at their original indices, then add \(\tau_i\) before taking the digit. This applies across an insertion even if \(P_i\) is nonintegral.

**Finite certificate.** At \(q=243\) the verifier reconstructs the published nonzero lift with the 94-bit grid (\(\lceil244/3\rceil=82\)) and the CRT multiplier \(9\prod_{244<p<729}p\) over primes. At the *same* guarded entry \(\ell=292,\ s=1\), the literal short and endpoint tests both find the zero at shift 294. Both translated tests miss. The terminal floors agree on the full packet in each experiment. The triples \((\Re S_1,\Im S_1,S_2)\) are \((-1,3,-4)\) and \((-13,7,-4)\), giving \(M=6,0\) respectively and whole-packet \(H=56,52\). The unadjusted anchor accepts all 30 literal numerators and rejects all 30 translated ones. On shifts \(244,246,\ldots,336\) the raw two-ray filtered head gives two translated hits, both lost on exact restoration. The restored translated count on these 47 rows is zero. The literal raw and restored counts there are 11 and 10.

## 6. Finite witnesses and reproducibility

**Finite certificate.** The two full entries at \(q=59{,}049\) have \(s=h=6\). The first gives genuine hits at \(59{,}056,\ 59{,}060,\ 59{,}062\), the second at \(72{,}174,\ 72{,}184\). All five are also short hits, each before the terminal zero. Neither copy has a zero among the \(h\) rows after the terminal row. At \(q=14{,}348{,}907\), \(s=h=10\) and the terminal guard is five rows later in both copies. The same-row matches are \(14{,}348{,}910,\ 14{,}348{,}920\) and \(17{,}537{,}576\), the last at the terminal row.

Allowing shorter fully guarded blocks, one same-row genuine witness for \(a=5,6,\ldots,15\), in order of exponent, is

\[
 294,\ 740,\ 2450,\ 6960,\ 20224,\ 64596,\ 196416,\ 612638,\ 1609298,\ 5303794,\ 14348910 .
\]

Both tests miss on the first guarded block selected at \(a=10\) (entry \(68{,}116\), length 5) and again at \(a=11\) (entry \(184{,}284\), length 6). The verifier tries further placements at those exponents and records the successes as well as those two failures. These literal failures demonstrate that membership in (3) is compatible with the unadjusted logarithm.

**Finite certificate for the translated large packets.** At both requested powers the verifier also encloses the BA-268 origin given by the single CRT recipe of §5. Write \(b=8\lceil\log_2(q+1)\rceil+80\), \(i_{\max}=w+2h\), \(r=\lceil i_0/3\rceil\). Even allowing one neighbouring grid class, the scaled total error is at most \(3\cdot 2^{i_{\max}-i_0}(r+1)r^4/2^{r+1}\). The scaled core and endpoint errors are bounded by \(2^{i_{\max}+2-3q}\). The verifier compares the exponents to enclose the genuine phase and both endpoints within \(2^{-b}\) of \([4^j]_q/q\), modulo one, uniformly on the tested span. This certifies the projections of the same CRT lift without expanding its large numerator. It checks the two quarter clearances through all 7,381 and 1,793,613 window rows respectively and their guards. Each window has zero original-head short hits, zero genuine hits and no endpoint disagreement. At the full entries of both packets and the first selected guarded entry it also checks the splice, the two exceptional intervals containing the origin, and the common word using rational bounds for the native tail.

The [standalone verifier](../../scripts/phase59_w2_ex_log_b1b2_astra.py) has only integer and rational arithmetic. It checks every cyclic start for \(3\le a\le11\) and every positive length from \(\max(1,h-3)\) to \(h\) against (1). It uses modular lifting to find the classified positions through \(a=96\). It compares the two tests and their overlap against independently read digits on 6,984 exact endpoints and open-cell representatives for \(1\le s\le4\). It checks 231,446 signed terminal predicates including equal floors, zero and 22,186 disagreements. An additional dyadic origin with the native tails exercises a false hit with two genuine recipients in (7).

For the literal blocks the verifier sums \(\lfloor2^{80}[2^{\ell-m}]_m/m\rfloor\) over the retained \(m\le\ell\). After scaling by \(2^{-80}\), its error up to a common integer is less than \(\ell\,2^{-80}\). It restores the native tail through \(2(s+h)+80\) further terms with a geometric upper remainder and isolates each claimed row floor. At \(q=243\) it also compares the full fixed atanh word with an independent long positive Taylor enclosure, tests (6) at both endpoints and restores the literal ray terms. The embedded AST audit rejects floating and complex literals and casts, true division and removable assertions, with eight rejection probes.

Run from the repository root.

~~~sh
python -I -B scripts/phase59_w2_ex_log_b1b2_astra.py
python -I -B -O scripts/phase59_w2_ex_log_b1b2_astra.py
~~~

**Verification receipt.** The checkout was 2a5b64e0506d4ee2f386bba8f797b2d068c5f722 on the Phase 59 branch, with the Wave I inputs present as untracked files. Windows CPython 3.13.13 and Hail Linux x86-64 CPython 3.14.4 each ran the exact source in isolated normal and optimized modes. Hail read the source from a memory-backed file. All four processes exited 0, with empty stderr and the same byte-for-byte ASCII/LF stdout. The two Hail processes took 36.09 and 35.52 seconds. Source bytes were unchanged after execution.

- Script, 20,753 bytes, SHA-256 56aade7ceb0d55a9a8ec53da9d051c8352d283cd72dcf2b8d92fcaa56972410f.
- Stdout, 1,558 bytes, SHA-256 e5c43e59fbb91311314cfbb42c861bf068f0ad5813e9d0904f3aeb4e8a5173ab.
- Stderr, 0 bytes, SHA-256 e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855.
- The B1 and B2 input notes had SHA-256 9fffe012294379f18327225d339a816ce667991cf2056b35af3466a2b0baf256 and c0a6a73cfb387d2ad826f96547bd942d96297285bcd2231036ab435b7aa32e15, respectively.

**Open.** For unbounded literal packets it suffices to prove recurrence of (5), escape from (3) at any one guarded entry on agreeing windows, or a signed surplus large enough in (8). No argument here establishes any of these alternatives infinitely often. No classical-constant benchmark status changes. The paper arguments received author self-review. Cross-model review is not independent human peer review.
