# R1-TernQ-Grok review of W1-TernQ

**Reviewer.** R1-TernQ-Grok (`grok-4.7`), cross-provider adversarial review of Wave I lane `W1-TernQ` (`gpt-6.2-astra`).

**Audited files.** [Lane note](w1-ternary-quadratics-astra.md) and [verifier](../../scripts/phase56_w1_ternary_q_astra.py). Cross-read against [Phase 52, Theorems G and T](../phase52/w1-t-ternary-phi-opus.md) and [Phase 55 norm test, §4](../phase55/w2-ex-q-conv-exchange-astra.md), and against the Phase 55 alternating schedule in `scripts/phase55_w1_q_allbase_astra.py`.

**Status.** Cross-provider AI review is not independent human peer review. It does not change an evidence label, a registration, or a benchmark status. No file other than this review was edited. No commit, push, Lean build, or Hail run was performed.

## Verdict

**Accept with minor fixes.**

No Critical or Major defect. The carry identity, the odd/even companion rule, the four normalized norms, the dyadic miss bound, and the Ridout finiteness step re-derive. The depth-14 dictionaries, the 2047 mixed-term floors, and the alternating control at \(n=24\) match an independent replay. One Minor repair belongs in the square-residue error chain. One Nit records a vacuous modular check. The infinitude claims stay **Open**.

## Findings

### Critical

None.

### Major

None.

### Minor

**M-1. The displayed residue error drops the quadratic term \(z^2/h\).** In §4 the circular distance from \((M_0+z)^2/h\) to \(M_0^2/h+\lambda z\) is

\[
z\Bigl|\frac{2M_0+z}{h}-2t\Bigr|+z|\lambda-2t|
=z\Bigl|2\Bigl(\frac{M_0}{h}-t\Bigr)+\frac{z}{h}\Bigr|+z|\lambda-2t|.
\]

The printed jump replaces this by \(2\cdot19682/4782969+19682/10^7\). That expression accounts for \(|M_0/h-t|<3^{-n}\) and for \(|\lambda-2t|<10^{-7}\), and it leaves out \(z\cdot(z/h)\le19682^2/h\).

The final comparison with \(1/80\) survives after the term is restored.

- For a cut \(m\ge n+10\) the same-sign bound is \(2Z/3^n+Z^2/3^m+Z/10^7\), where \(Z=19682\). Its maximum on the stated range is the depth-\(14\) cut \(m=24\), equal to \(16338318868509521/1412147682405000000<1/80\).
- For the first tree block \(m=n+9\) there is no core: \(M_0/h=P/3^n\le t\), so \(z/h\) and \(2(M_0/h-t)\) have opposite signs. The distance is then strictly smaller than \(2Z/3^n+Z/10^7\), which is the quantity already checked, and that quantity is less than \(1/80\). A same-sign sum at \(h=3^{23}\) would exceed \(1/80\); that sign pattern does not occur.

The trimmed arc of length \(21/100-2/80>18/100\) therefore still meets each dictionary twice. The count of at least four excluded continuations, and the survival bound \(1020^k\), stay as stated. The verifier checks the truncated expression only (`scripts/phase56_w1_ternary_q_astra.py`, the `translated arc tolerance` check). Insert \(z^2/h\), and record the opposite-sign step at \(m=n+9\).

A direct 30-digit integer square root gives the sharper gap \(0<\lambda-2t<2.251\cdot10^{-8}\). With that gap the printed intermediate expression is itself an upper bound at every \(m\ge n+9\). The proof as written only produces the coarser \(10^{-7}\) bracket, which is one unit wide in the seventh decimal, so the quadratic term has to be kept visible.

### Nit

**N-1. The modular half of the two-cut check is an identity of every base-3 floor sequence.** For \(m=2n\), \(q=3^n\), \(P=\lfloor q t\rfloor\) and \(M=\lfloor q^2 t\rfloor\), the remainder \(V=M-qP\) satisfies \(0\le V<q\) and \(M^2\equiv 2qPV+V^2\pmod{q^2}\) for every real \(t\ge0\). The golden content is the mixed-term floor \(\lfloor 2Pu+u^2\rfloor=q^2-P^2-M-1\). An independent enclosure, using a separate integer square root and the same adaptive scale, confirmed that floor at every \(n=1,\ldots,2047\).

## Replay

Windows 11, CPython 3.13.13, raw `subprocess` capture (a PowerShell text redirect rewrites LF as UTF-16 CRLF and changes the hash). Both

```text
python -I -B scripts/phase56_w1_ternary_q_astra.py
python -I -B -O scripts/phase56_w1_ternary_q_astra.py
```

exited 0. Stdout was byte-identical ASCII, 1062 bytes, 27 LF, zero CR. Stderr was empty.

- Script SHA-256 — `820f389c97470f2bd742a5b2fbaa4ad610874f4a480531b42cf66b256629407c` (11,868 bytes, LF, zero CR)
- Stdout SHA-256 — `82313967f1f10ed83eccf385418e8e631b7cb716365610d6bd98a02dd1a94da4`
- Empty stderr SHA-256 — `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855`

These are the hashes printed in the note. An independent `ast` walk found zero `ast.Div`, zero `ast.Assert`, zero `float` or `complex` constants, and zero negative or non-constant powers. The embedded audit reports 9 rejected syntax mutations. The mathematical checks compare independently built objects: floor digits against the carry formulas, integer-square brackets against ordinary and nearest prefixes, norm thresholds against those digits, exact nine-trit squares against the residue arc, and a synthetic alternating word against the golden implication. The output records the failures of that last implication.

| Root | 128 | 512 | 2048 | 4096 | missed high starts |
|---|---|---|---|---|---|
| \(\varphi\) | 43, 41, 12 | 192, 189, 55 | 667, 665, 216 | 1330, 1328, 451 | none |
| \(\sqrt5\) | 43, 42, 12 | 164, 164, 46 | 688, 686, 220 | 1384, 1382, 443 | none |
| \(\sqrt2\) | 38, 37, 14 | 162, 160, 61 | 682, 679, 243 | 1361, 1359, 461 | none |
| \(\sqrt8\) | 50, 48, 15 | 179, 179, 54 | 692, 692, 236 | 1393, 1393, 451 | none |

At 512 trits the completed windows are 353 for \(\varphi\) (189 distinct charged positions) and 338 for \(\sqrt2\) (160 distinct charged positions), matching Phase 55 §4. The seven-trit census is \((4374,2186,2312)\). The dictionaries are \((28,75400)\) and \((27,85144)\). Depth 14 excludes at least 4 and 3 suffixes on the two dictionaries. The golden arc fires at 66 cuts in \(n=1,\ldots,2047\). The alternating control has 140 rejecting cuts in \(14\le n\le2047\); the first is \(n=24\).

## 1. Carry identity

Number fractional places from 1 and write \(p_n=\lfloor 3^n x\rfloor\), \(s_n=\lfloor 2\cdot 3^n x\rfloor\), \(c_n=s_n-2p_n\), \(a_n=p_n-3p_{n-1}\), \(e_n=s_n-3s_{n-1}\). Then \(s_n=2p_n+c_n\), so

\[
e_n=2a_n+c_n-3c_{n-1}.
\]

For irrational \(x\), each \(c_n\) lies in \(\{0,1\}\). The condition \(e_n\in\{0,1,2\}\) leaves exactly the six rows of the table. In particular \(e_n=1\) is an upward flip \(0\to1\) with \(a_n=0\), or a downward flip \(1\to0\) with \(a_n=2\). With \(M=F_0+F_2\) and \(c_N-c_0=F_0-F_2\),

\[
F_0=\frac{M+c_N-c_0}{2},\qquad F_2=\frac{M+c_0-c_N}{2}.
\]

Since \(|c_N-c_0|\le1\), the smaller flip count is \(\lfloor M/2\rfloor\). Every upward flip is an ordinary 0 and every downward flip is an ordinary 2, so \(\min(C_0,C_2)\ge\lfloor M/2\rfloor\). When \(M\) is odd the extra flip is a 0 if \(c_0=0\) and a 2 if \(c_0=1\). When \(M\) is even the two flip counts agree. The empty range \(N=0\) is the zero identity. Both terminal bits are available: the first \(N\) fractional digits fix a full unit interval for \(\{3^N x\}\), and each half of that interval contains irrational tails.

An independent census of all \(2\cdot3^7=4374\) words with terminal tails \(1/4\) and \(3/4\) reproduced 2186 odd flip counts, 2312 cases of equality in the floor bound, and zero failures of the odd-extra rule. The same identity was checked on rational samples with integer parts \(0,1,5,17,100\) at lengths \(0,1,6\): 1050 positions, zero failures.

Constant eventual carry 0 forbids later 2s, and constant eventual carry 1 forbids later 0s. A carry in \(\{0,1\}\) can flip upward only once after its last downward flip, so infinitely many flips produce infinitely many flips of both kinds. Thus all three fractional digits recur in \(x\) exactly when 1 recurs in \(x\) and 1 recurs in \(2x\). A 1 in \(x\) forces the doubled digit to be 0 or 2.

The relation \(2\varphi=1+\sqrt5\) says that \(\varphi\) and the doubled orbit differ from \(\sqrt5\) by the integer 1, so the fractional digits of \(\sqrt5\) are the digits \(e_n\) of \(\varphi\). Likewise \(\sqrt8=2\sqrt2\) exactly. Both alignments were recomputed through 4096 places. The initial carries are \(c_0(\varphi)=\lfloor 2\{\varphi\}\rfloor=1\) and \(c_0(\sqrt2)=0\). From carry 1, the odd-numbered ones of \(\sqrt5\) are downward flips and land on the digit 2 of \(\varphi\); the even-numbered ones land on 0. From carry 0 the \(\sqrt8\) ones reverse that assignment on \(\sqrt2\). Both rules held at every one through place 4096. The Phase 52 prefix \(\varphi=1.1212\ldots_3\), \(\sqrt5=2.0201\ldots_3\) is the start of the same expansion: place 4 is the first one of \(\sqrt5\) and the digit 2 of \(\varphi\). This is the flip rule at the ones of \(\sqrt5\). Phase 52's description of where \(\varphi\) itself has a 1 is the complementary Gray reading and uses the same carry.

## 2. The four norms

The larger root of \(X^2+BX+C\) has derivative factor \(D=2x+B=\sqrt{B^2-4C}\). With \(A_i\) the nearest integer to \(q x\), \(q=3^i\), and \(\tau_i=qx-A_i\),

| Root | polynomial | \(Q_i\) | \(D^2\) |
|---|---|---|---|
| \(\varphi\) | \(X^2-X-1\) | \(A_i^2-qA_i-q^2\) | 5 |
| \(\sqrt5\) | \(X^2-5\) | \(A_i^2-5q^2\) | 20 |
| \(\sqrt2\) | \(X^2-2\) | \(A_i^2-2q^2\) | 8 |
| \(\sqrt8\) | \(X^2-8\) | \(A_i^2-8q^2\) | 32 |

Each \(D^2\) matches \(B^2-4C\), and \(Q_i=-\tau_i(qD-\tau_i)\) with positive second factor. Irrationality keeps \(|\tau_i|<1/2\) and \(b_i=A_i-3A_{i-1}\in\{-1,0,1\}\). The sign of \(\tau_i\) equals the next nonzero balanced digit. The ordinary digit is 1 exactly when that next sign agrees, which is \(b_i Q_i<0\). A zero balanced digit is an outer ordinary digit. These comparisons held at every place through 4096, and every centered bracket used in the squaring had positive left endpoint.

Set \(U=3^{j-i}|\tau_i|=1+b_j\tau_j\in(1/2,3/2)\) and \(R_i=3^{j-i}|Q_i|/(qD)\). Then \(|R_i-U|=U|\tau_i|/(qD)<3/(4qD)\). The inequality \(3/(4D)<1/2\) is \(9<4D^2\), true for all four values 5, 20, 8 and 32, so the Phase 55 allowance \(\eta_i=1/(2q)\) is valid for every row. A high flag forces \(U>1\), equal successor signs, and an ordinary 1 at \(j\). A low flag forces \(U<2/3\), opposite signs, gap \(k=j+1\), and an ordinary 1 at \(k\). Each ordinary one sits at a nonzero balanced place and has at most two earlier nonzero places that can charge it.

A miss at a genuine one has \(U=1+|\tau_j|\) and \(R_i<1+\eta_i\), hence \(|\tau_j|<3^{-i}\). The next gap also satisfies \(|\tau_j|>(1/2)3^{j-k}\), so \(k-j\ge i\). Any third missed start is at least the second nonzero successor of the first, and that successor lies past \(2i_1\). Each dyadic interval \([L,2L]\) therefore contains at most two missed starts. Splitting \([1,N]\) into the \(1+\lfloor\log_2 N\rfloor\) intervals \([2^r,2^{r+1})\) and a final partial interval gives

\[
0\le C_1(N;x)-H(N)\le 3+2\bigl(1+\lfloor\log_2 N\rfloor\bigr).
\]

The 3 counts the first nonzero place and the last two, which do not complete a four-place window inside \(N\), and it covers prefixes with fewer than four nonzero places. The verifier's `bit_length` form is the same bound. Through 4096 every root had an empty miss list; the observed gaps \(C_1-H\) were 2, 2, 2 and 0.

**Ridout, as external input.** Bennett–Bugeaud, *Acta Arithmetica* 155 (2012), 259–269, equation (1.2), states that if \(\xi\) is real algebraic of degree \(d\ge2\), \(b\ge2\), and \(P\) is the set of prime factors of \(b\), then for every \(\varepsilon>0\) there is a positive \(c(\xi,P,\varepsilon)\) with \(\|b^n\xi\|>c(\xi,P,\varepsilon)\,b^{-\varepsilon n}\) for every \(n\ge1\). The constant is ineffective. The author PDF of that paper shows (1.2) on journal page 259, immediately followed by the ineffectivity sentence. All four roots have degree 2: \(X^2-8\) has no rational root. The base is 3, so \(P=\{3\}\). The printed shape is already a distance to the nearest integer. Reducing \(A/3^h\) cancels a power of 3 from the numerator and leaves a denominator dividing \(3^h\), which is the reduction inside the corollary; the lane applies the corollary in the form that already includes it.

Thus \(|\tau_i|>(c)\,3^{-\varepsilon i}\). Combined with \(|\tau_i|<(3/2)3^{i-j}\) this is \(j-i=o(i)\), and the same bound at the next nonzero place is \(k-j=o(j)\). A missed start has \(k-j\ge i\) and \(j/i\to1\), which cannot persist. Only finitely many misses occur, so eventually a high flag is equivalent to a one at \(j\). The argument assumes the true quadratic at both gaps. It does not assume infinitely many ones, and it does not produce them: a finite one-set has finitely many misses for a trivial reason. Equation (1.2) supplies no explicit last miss. The same paper's effective Theorem 1.2 saves a fixed positive power and is a different statement; the \(o(i)\) contradiction uses the arbitrary \(\varepsilon\) in (1.2). The note's label **Paper proof using Ridout's theorem as external input** matches this division. The elementary two-per-dyadic-interval bound does not use it.

## 3. The golden square residue

For \(t=\varphi-1\), one has \(t^2=1-t\), \(B=1\), \(C=-1\) and \(D=\sqrt5\). Integer translation preserves fractional digits and these norms. With \(M=qP+V\) the identity \(M^2\equiv 2qPV+V^2\pmod{q^2}\) keeps the mixed product, as in N-1. The golden half is \(\{2Pu+u^2\}=1-v\), hence \(\lfloor 2Pu+u^2\rfloor=q^2-P^2-M-1\). That floor matched an independent rational enclosure at every \(n=1,\ldots,2047\).

On a genuine \(20\) at place \(m\ge4\), the carry table forces \(c_{m-1}=1\), \(c_m=0\), \(b_m=-1\) and \(v=\{3^m t\}\in(0,1/3)\). The norm gives residue \(r=1-w\) with \(w=\sqrt5\,v-v^2/3^m\). The closed interval \(52/100\le r\le73/100\) is \(27/100\le w\le48/100\). At \(h\ge81\),

- \((27/100)/\sqrt5>1/9\), because \(243^2>5\cdot100^2\);
- \((48/100+1/(9h))/\sqrt5<2/9\), because \(8773^2<5\cdot4050^2\) at \(h=81\), and larger \(h\) is looser;
- gap 1 gives \(R\le1.44/\sqrt5<2/3-1/(2h)\), because \(5832^2<5\cdot2675^2\);
- gap at least 2 gives \(R\ge2.43/\sqrt5>1+1/(2h)\), because \(39366^2>5\cdot16300^2\).

Also \(v>1/9\) forbids a balanced gap of 3 or more, since \(27v>3>3/2\). Both surviving gaps charge the ordinary place \(m+2\), and the fractional arithmetic forces that digit to be 1. Eventual omission of the digit 1 therefore excludes the residue interval at every sufficiently late \(20\).

For every genuine depth \(n\ge14\) and every outer core, each of the two nine-trit dictionaries puts at least two values of \(z\) into the forbidden arc. The dictionaries are the \(\{0,2\}\) words of length 9 with the stated first letter, final letter 2, and no \(000\) or \(222\). An independent enumeration found 28 and 27 words, distinct residues modulo \(10^6\), and maximum cyclic gaps 75400 and 85144. Both gaps are strictly less than \(9/100\), so every arc longer than \(18/100\) contains at least two points of either translate. The depth-14 exhaustive graft, over all 32 five-trit outer cores of the genuine prefix, has minimum counts 4 and 3 on those two dictionaries, in that order. Runs of length at most 2 select the dictionary whose first letter is opposite the core's last letter, and that dictionary still contributes two excluded suffixes. Each such finite word extends to an irrational outer tail with alternating run lengths 1 and 2. On an outer tail the balanced signs are exactly the sign changes, and they alternate.

The Phase 55 control is the schedule that Phase 52's alternating-sign picture left open. It starts with nearest integer 1 and first balanced sign \(+1\), and the \(k\)-th gap is \(1+(\operatorname{popcount}(k)\bmod 2)\) from \(k=0\). Rebuilding it from that recurrence reproduced the lane's balanced integers at every nonzero place. At \(n=24\), \(m=48\), the ordinary digits are \(200\) and

\[
\frac{45904072658062646954908}{79766443076872509863361}
\]

lies in \([52/100,73/100]\). The denominator is \(3^{48}\). The following digit is 0, so the word meets the residue hypothesis and violates the golden conclusion that the next digit is 1. The same word satisfies \((Q_j-1)\bmod 3^{g+1}=3^g\) at every tested alternating successor, for all four polynomials of §2. There are 140 such cuts for \(14\le n\le2047\), and 24 is the first.

## 4. Evidence labels

Section 1 and the norm comparison in §2 are **Paper proof**. The two-per-dyadic-interval bound is **Paper proof**. Finiteness of the misses is **Paper proof using Ridout's theorem as external input**, and the note says that this input gives no explicit last miss. The census, the dictionary gaps, the depth-14 graft, the 66 arc fires, the 140 control cuts, and the four prefix tables are **Finite certificate** measurements. The statements that a named root enters the high band infinitely often, and that \(\sqrt2\) has every prescribed ternary digit, remain **Open**, with OB-02 cited. No benchmark status is changed. The note's sentence that cross-model review is not independent human peer review is accurate.
