# R1-LogPi-Grok · Review of the paired Lambert, logarithm, and pi lane

**Reviewer:** R1-LogPi-Grok (xAI Grok 4.7), cross-provider audit of OpenAI gpt-6.2-sol.
**Targets:** [w1-log-pi-paired-sol.md](w1-log-pi-paired-sol.md), [phase56_w1_log_pi_sol.py](../../scripts/phase56_w1_log_pi_sol.py).
**Cross-checks:** [w1-log-numerators-sol.md](../phase55/w1-log-numerators-sol.md), [w2-ex-log-exchange-sol.md](../phase55/w2-ex-log-exchange-sol.md), [w2-ex-pi-bbp-exchange-astra.md](../phase55/w2-ex-pi-bbp-exchange-astra.md).
**Scope:** The composite Lambert cancellation and its three probes, the literal \(\ln 2\) prime-band test against both adjusted Phase 55 controls, the projected lags 5 and 11, and the cross-radix return. This is a cross-provider AI review. It is not independent human peer review, and it changes no evidence label, registry entry, or benchmark status.

## Verdict

**Accept.**

No Critical, Major, or Minor finding. The Lambert tail and the composite cofactor cancellation hold for every dyadic block in the certificate, including \(N=2\) and the composite Fermat modulus at \(D=64\). The prime-band congruence is unconditional for the literal seeds, and both adjusted controls fail it on the next Taylor row. Unresolved common head factors can make the two projected lag distances simultaneously small. The finite ceilings \(D_{9842}(\ln 2;4)\le 1499/2000\) and \(D_{192}(\pi;16)\le 769/1000\) are sound and correctly labeled. One Nit is below.

## Replay

Local Windows CPython 3.13.13 ran both

```sh
python -I -B scripts/phase56_w1_log_pi_sol.py
python -I -B -O scripts/phase56_w1_log_pi_sol.py
```

A direct pipe capture, with no text-mode redirection, gave exit 0 and empty stderr in both modes. The two stdout streams are byte-identical 4,084-byte LF transcripts, and they are the receipt printed in the lane note. The Hail CPython 3.14.4 run recorded there was not repeated in this review.

- Verifier SHA-256 (28,126 bytes): `2ac4f92e03439162f9515cd7e7dd65a617380a6327aaa258bdae46cfabc73e75`
- Stdout SHA-256 (4,084 bytes): `0536b78b01c9eddf5c20a3640500c40ff899c468c65ef9ccb8b7a7e86efde4ca`
- Stderr SHA-256 (0 bytes): `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855`

An independent walk of the script syntax tree found no `ast.Div`, no `ast.Assert`, no `ast.Pow`, and no float or complex constant. The replay’s own audit rejects its nine negative controls; the passing run is that check.

## Nit

**N1. The card window guard is weaker than the sentence it supports.** The \(j=6\) branch requires the exact tuples \((0,46,58,22)\) and \((0,54,49,23)\). The `ab002c1f` branch requires only that the first clock omit digits \(0\) and \(3\) and that the companion meet every digit. The replay prints \((0,37,8,0)\) and \((29,5,6,5)\). An independent artanh enclosure of the same two windows reproduces those tuples, so the sentence is true. Require the exact tuples, as the \(j=6\) branch already does.

```272:274:scripts/phase56_w1_log_pi_sol.py
        require((histograms == [(0, 46, 58, 22), (0, 54, 49, 23)]) if name == "j6"
                else (histograms[0][0] == histograms[0][3] == 0 and min(histograms[1]) > 0),
                "translated control properties")
```

## I. Lambert control

The geometric integers are right. At \(x=1/2\),

\[
\sum_{k\ge 1}k\,2^{-k}=2,\qquad
\sum_{k\ge 1}k^2 2^{-k}=6,\qquad
\sum_{k\ge 1}k^3 2^{-k}=26,
\]

so the omitted leading powers are \(N+2\) and \(N^3+6N^2+18N+26\). The remainder after that subtraction is

\[
T_r(N)=\sum_{k\ge 1}\frac{(N+k)^r}{2^k(2^{N+k}-1)}.
\]

For \(N+k\ge 2\) one has \(2^{N+k}-1>2^{N+k-1}\), and \(N+k\le(N+1)k\). With \(\sum k\,4^{-k}=4/9\) and \(\sum k^3 4^{-k}=44/27\), this is the strict bound \(T_r(N)<C_r(N+1)^r 2^{-N}\) for \(C_1=8/9\) and \(C_3=88/27\). The same comparison, shifted to start at \(k=17\), is the cutoff \(N+16\) used to certify the binary floor. A direct 31-term piece of that omitted tail sat strictly under the printed width at every tested index.

The cofactor step does not need \(J\) prime. For \(D=2^{\lfloor\log_2 N\rfloor}\) and \(N\ge 2\), every prime divisor \(p\) of \(J=2^{D/2}+1\) is odd, \(2^{D/2}\equiv-1\pmod p\), and the order of \(2\) modulo \(p\) is exactly \(D\). Thus \(p\) meets \(2^d-1\) for \(1\le d\le N<2D\) only at \(d=D\). Also \(2^D-1=J(J-2)\) and \(\gcd(J,J-2)=\gcd(J,2)=1\), so the full prime-power part of \(J\) lies in \(2^D-1\) and \(J-2\) is a unit modulo the composite modulus \(J\). Reducing \(JH_r(N)\) leaves only the pole term, whose residue is \(-D^r 2^{N\bmod D}/2\). The unit factor \(D\,2^{N\bmod D}/2\) then says that the reduced denominator of \(aH_3+bH_1\) is coprime to \(J\) exactly when \(J\) divides \(aD^2+b\). In particular \(H_3-D^2 H_1\) cancels \(J\), and \(H_3-(D^2+1)H_1\) keeps every prime power in \(J\).

The edge \(N=2\) is the block \(D=2\), \(J=3\). Directly, \(H_1(2)=5/3\), \(H_3(2)=11/3\), \(H_3-4H_1=-3\), and \(H_3-5H_1=-14/3\). Both residues match the displayed formula, and the wrong multiplier retains \(J\). At \(D=64\), \(J=2^{32}+1=641\times 6700417\).

The three probes are real checks. The reversed sum multiplied in numerator and denominator by \(7\) reduces to the forward head. The origin \(s=5\) head is congruent to \(2^s\) times the unshifted head modulo the common denominator, because \(2^{s+(N\bmod d)}\equiv 2^{(N+s)\bmod d}\pmod{2^d-1}\), and the same pole computation with exponent \(N+s\) still vanishes modulo \(J\). The coefficient \(D^2+1\) leaves a residue of a unit times \(-1\). An independent integer replay of all \(510\) indices \(2\le N\le 511\), both origins, gave \(510\) full retentions of \(J\), nonintegral restorations \((508,508)\), and binary-floor crossings \((10,16)\).

## II. Literal \(\ln 2\)

The even recurrence is the logarithm series with the Stoneham terms removed. For \(i=2n\),

\[
Y_{i+2}=4Y_i+\frac{2\,{\bf 1}_{i+1\notin\{3,9,\ldots\}}}{i+1}+\frac1{i+2},
\]

with \(Y_0=0\). The difference \(4^n R-Y_i\) is the sum of the Taylor terms past \(i\) that are not powers of three, hence \(0<4^n R-Y_i<1/(i+1)\). On \(B_q\) the next Stoneham exponent is \(3q\), and the omitted tail is strictly less than \(2^{i-3q+1}/(3q)\).

The Legendre bracket uses \(F(t)<1/5\) and \(D_r\ge 3^r\). The second inequality is the induction \(D_{r+1}\ge 3D_r\) from \(D_1=3D_0\), which rearranges to the same inequality one step earlier. Thus \(0<x-S_r<15^{-r}\). The determinant \(D_r N_{r+1}-D_{r+1}N_r=2/(r+1)\) was checked at every order through \(243\) from the seeds \((D_0,N_0)=(1,0)\) and \((D_1,N_1)=(3,2)\).

The prime-band step is unconditional. For a prime \(p>3\) and \(p\le r<2p\) with \(p\nmid D_{r-p}\), freshman's dream gives \(F^r\equiv F(t^p)F^{r-p}\pmod p\). The exponent span of \(F^{r-p}\) lies in \((-p,p)\), so \(c_{r,p}\equiv -D_{r-p}\) and \(D_r\equiv 3D_{r-p}\pmod p\). Only \(j=\pm p\) survive in \(pN_r\). Symmetry \(c_{r,-p}=2^p c_{r,p}\) makes the two contributions equal, and \(2^p-1\equiv 1\pmod p\), hence

\[
pN_r\equiv 2D_{r-p}\equiv 2D_r/3\pmod p.
\]

On the Taylor side, \(i<p^2\) and \(p\neq 3\) leave exactly the terms \(\ell=kp\). An independent recurrence reproduced this congruence at the four tested orders, and each of those numerators has a simple pole at its anchor prime. The orders are inside the band: \(127\le 242,243<254\) and \(17\le 18,19<34\).

The two controls are the published adjusted witnesses. Their numerators and denominators match [phase55_w1_log_num_sol.py](../../scripts/phase55_w1_log_num_sol.py) and [phase55_w2_ex_log_sol.py](../../scripts/phase55_w2_ex_log_sol.py), including the adjustments \(-35/32\) and \(+3\). Both translates have valuation \(-1\) at the anchor and valuation at least \(2\) at \(3\). The literal heads satisfy the mod-\(9\) anchor and keep their reduced denominators after the translate at the published orders \(242\) and \(18\). Order \(19\) is outside that claim: the card changes the reduced denominator of \(S_{19}\), while the prime-band veto at \(19\) still holds. The verifier checks the denominator only on the published first order.

There is no seed mismatch and no circular appeal to the controls. The Taylor numerator is built from \(Y_0=0\), and the Legendre numerator from \(N_0=0\), \(N_1=2\). The control is added afterwards. Because the translate has valuation \(-1\), \(p^2 t\) vanishes modulo \(p\) and is nonzero modulo \(p^2\). The coarse pass on the first row is that valuation. The refined failure on the next row is the veto: the same literal trajectory plus the same translate leaves the class modulo \(p^2\). Both controls do fail there. The Taylor sum has \(1,2\) prime-multiple terms for \(j=6\) and \(0,1\) terms for the card.

The card lattice agrees with the note. With \(U=\operatorname{lcm}(E_{16},\operatorname{den}(4^8 t),17)\) and the factor \(3^{v_3(U)}\) removed,

\[
L=354801905480662640,\qquad L/p=20870700322391920.
\]

At width \(1/(4\cdot 2^{40})\) the closed counts are \(17927\) and \(1055\). The \(j=6\) refined count is a \(92\)-digit integer, hence larger than \(10^{90}\). These counts describe the projected grid. They are not the certificate that rejects the controls; the refined congruence is.

An independent artanh enclosure reproduced the four printed windows: \((0,46,58,22)\), \((0,54,49,23)\), \((0,37,8,0)\), and \((29,5,6,5)\). The same independent recurrence reproduces the raw fourth-label counts on the first three windows, \((0,2,12)\) for \(q=3,9,27\). The full replay then gives \(559\) raw and \(558\) certified hits on \(B_{2187}\), and \(1602\) of each on \(B_{6561}\). The signed tube width and carry margin on that last window are \(55858142/2^{40}\) and \(207901468/2^{40}\). The lag counts at threshold \(1/8\) are \(4904,4896,4922\), with prefix lower means \(166/1000\), \(164/1000\), and \(165/1000\).

The prefix means over \(n\ge 2\), divided by \(N=9842\), are \(2505/10000\), \(2467/10000\), and \(2481/10000\). The lag inequality \(A_{N,h}\le 1-D_N\) uses a lower bound on each distance, and missing early rows only lowers that bound. The lag-one value gives

\[
D_{9842}(\ln 2;4)\le 1-\frac{2505}{10000}=\frac{1499}{2000}.
\]

This is a finite certificate. The conditional density transfer is also arithmetic: a window proportion \(\gamma\) contributes a limsup prefix density of at least \(2\gamma/3\), and the Phase 55 factor \(3c/16\) then yields \(D^-\le 1-\gamma/8\). The Marcovecchio input is used only for the logarithmic separation. With \(\beta=179/50>3.57455391\), a run of lag-one distances below \(1/5\) forces \(b\le\beta a+O(1)\). Each late pair \(B_{3^{2k+1}}\cup B_{3^{2k+2}}\) has index ratio tending to \(9\), so some lag-one distance is at least \(1/5\). Tube diameters tending to zero preserve a certified separation of \(31/160\). Every double digit \(dd\) lies in a cylinder of length \(1/16\) about \(d/3\), so its displacement norm is at most \(3/16<31/160\). The resulting bound tends to zero and is correctly left short of a positive limiting gap. The positive-density statement stays Open.

## III. Signed tests for \(\pi\)

The BBP decomposition \(4/v-2/(v+3)-1/(v+4)-1/(v+5)\) matches the three-term partial-fraction form in the note, and the Phase 55 tail \(\min\{(8n+9)^{-2},16h(8n+9)^{-3}\}\) is the one implemented. Bellard's seven weights satisfy \(\sum w/a=41/4\), \(\sum |w|/a=823/20\), and \(\sum |w|=362\). The lag-five difference of tails is strictly smaller than \(823\cdot 2^{r+1}/(1280\cdot 1023(k+1)^2)\), by comparing each denominator with its leading linear part and summing \(\sum_{s\ge 1}1024^{-s}=1/1023\). The coarser geometric majorant \(362\cdot 2^r/(64\cdot 1023(4k+5))\) covers either lag. The orders are right: \(16^5\equiv 1\pmod{11}\), \(16^{11}\equiv 1\pmod{23}\), and \(\gcd(16^5-1,16^{11}-1)=15\). For both lags and every \(n<30\), the companion shift \(16^n(16^h-1)/9\) is \(1/3\) modulo one; the replay extends that identity through the certified prefix.

The common-lift argument holds. A shift \(j/Q\) propagated by powers of \(16\) preserves every quotient modulo \(E/Q\). One lag kills the label exactly when \(Q\) divides \(16^h-1\). Otherwise the sharp guaranteed distance is \(\|dv\|/d\). For \(\gcd(Q,15)=1\), the nearest integer \(m\) to \(15Qu\) and the solution of \(15j\equiv -m\pmod Q\) move the phase to within \(1/(30Q)\) of a multiple of \(1/15\). Both native distances are then at most \(a_h/(30Q)\). Primes \(p\equiv 1\pmod 8\) arise as odd prime factors of \(A^4+1\) for even \(A\), and taking \(A\) divisible by any finite excluded set produces another such prime outside that set. The largest power \(p^v\le 4n-10\) lies in all three head lattices: the BBP index \((p^v-1)/8\), the Euler index \((p^v-1)/4\), and a Bellard denominator \(10j+s=p^v\) with \(s\in\{1,3,7,9\}\). None of these primes divides \(15a_5 a_{11}\), so neither lag cancels them. A product of \(m\) such blocks is \(\gg_m n^m\), and both projected distances are \(O_m(n^{-m})\). The note keeps this conclusion on the unreduced head lattice. Restoring every block returns the literal numerator. That scope matches the Open paragraph.

The finite prefix agrees with the text. Among \(187\) and \(181\) starts the head and tube hits are \((132,132,132,132)\) and \((128,129,126,128)\). The signed pairs are \((61,71)\) and \((62,66)\) on the native tubes, and \((79,69)\) and \((74,62)\) on reflection. The residual blocks reach \(1588\), \(2147\), and \(1057\) bits. The lag-five mean \(2310/10000\), divided by the full prefix \(192\), gives

\[
D_{192}(\pi;16)\le 1-\frac{2310}{10000}=\frac{769}{1000}.
\]

The \(368\) native rows are the \(187+181\) tested displacements. The sparse signs are \((0,0)\) at threshold \(1/8\) and \((5,6)\) at \(1/32\).

## IV. Cross-radix return

If an arc has length \(\ell<1/c\), multiplication by \(c\) sends it to an arc of length \(c\ell\) containing the image of its sample. If \(\ell\ge 1/c\), then \(c(\ell+\text{missed fraction})\ge 1\), which is already an upper bound for the gap. Therefore \(G_N(cx)\le c\,G_N(x)\), and one successful menu entry at height \(3^j\) returns a native gap of at least \(\delta/3^j\). The two-point sample \(x=1/(4\cdot 3^J)\) gives equality for every \(J=1,\ldots,8\): \(G_2(3^J x)=1/4\) and \(G_2(x)=1/(4\cdot 3^J)\). The \(15{,}180\) rational comparisons are the count \(276\times 11\times 5\).

The mixed Stoneham rectangles use \(\alpha(2,3)\alpha(2,5)\). For \((K,L)=(3,2)\) an independent expansion of the finite product reproduced the head class and the ceilings \(525\) and \(200\) thousandths. The replay's other ceilings are \(162,56\) and \(71,8\), with all three scaled tails below \(1/Q\). The quinary column is the Phase 13 pattern \(4,2,1,3\), whose complete sums vanish exactly when \(4\mid K\). The fixed-support input is the kernel statement `fixed_support_orbit_estimate`: for each degree \(d\) the exponential sum is \(o(T)\) once the denominator divides a power of the fixed prime and is at most \(T^d\). Here the row length is \(\lfloor\sqrt P\rfloor\) and the denominator \(Q\) satisfies \(Q\le T^3\) for large \(P\), uniformly in the quinary unit. Short windows and an unbounded multiplier \(K\) are exactly the quantifiers the argument refuses to upgrade.

The sparse control was checked in two pieces. The subgroup generated by \(3\) modulo \(2^g\), for \(g\ge 3\), is the set of units congruent to \(1\) or \(3\) modulo \(8\), because \(v_2(3^{2^a}-1)=a+2\). Its discrepancy is at most \(6/2^g\) for every \(3\le g\le 11\), with equality at \(g=3\). The native lacunary series still has \(O(\log N)\) ones in the first \(N\) places after multiplication by any fixed \(3^j\).

## Evidence labels

The body keeps the labels apart. Sections I–IV mark the analytic arguments as Paper proof, the bounded replays as Finite certificate, the density transfer as Conditional, Marcovecchio and the BBP/Euler/Bellard identities as External input, and the missing positive-density statements as Open. The \(D_{9842}\) and \(D_{192}\) ceilings sit inside the finite-certificate paragraphs. The cofactor obstruction is stated for projected head lattices, and the opening paragraph says the same. The Stoneham equidistribution cites `SmoothOrbit.lean` and the Phase 13 column; calling that step a paper argument with a repository input is accurate, and the kernel name of the input is `fixed_support_orbit_estimate`.

The same-prefix lag bound, the composite cancellation, and the literal seeds were the points that would have changed the verdict. They hold.
