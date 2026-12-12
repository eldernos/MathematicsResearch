# R1-A2 · Phase 58 Wave I Pell convergent review (Grok)

**Reviewer:** R1-A2-Grok (Grok 4.7, xhigh), cross-provider adversarial review of `W1-A2-PellConvergents`.
**Audited files:** [w1-a2-pell-convergents-astra.md](w1-a2-pell-convergents-astra.md), [phase58_w1_a2_pell_astra.py](../../scripts/phase58_w1_a2_pell_astra.py). This review edits neither file.
**Primary text re-read for this review:** Corvaja–Zannier, arXiv:math/0311030v2 (22 April 2004), Proposition 2 and inequality (2.8), from the ar5iv HTML of that version. Occurrence row [OB-02](../../docs/benchmarks/occurrence-benchmarks.toml#L35) was read and left unchanged.
**Replay host for this review:** Windows x86-64, CPython 3.13.13. No new Hail session was opened here; the byte digests below are the ones the note attributes to both hosts.

This is a cross-provider AI review. It is not independent human peer review.

## Verdict

**Accept.**

No Critical, Major, or Minor defect. The narrow-residue implications, the Pell-window margins, the three certified √5 hits, and the Corvaja–Zannier specialization were re-derived and, where they are finite, recomputed. The order bound is correctly an external input, the three hits are correctly a finite certificate, and `OB-02` stays `Open`. The alphabet cut \(m\ge 12\) is sufficient and is not the minimal such cut; that is recorded as a nit, and the stated theorem is true as printed.

| # | Severity | Where | Finding |
| --- | --- | --- | --- |
| 1 | Nit | §3, joint alphabet theorem | For the printed radii the same conclusion already holds at every \(m\ge 4\) for √5 and \(\varphi\), and at every \(m\ge 3\) for √2 and √8. The cut \(m\ge 12\) is the single enclosure used for \(\Delta_d\), and it is valid. |
| 2 | Nit | §3, branch index | The sentence “For every row below \(j=\lceil D\rceil\) is empty” is ambiguous. The next sentence indexes the live branches from 1 to \(\lfloor D\rfloor\). |
| 3 | Nit | §5, first sentence of the narrow hits | “The actual triples are …” reads as a census until the later sentence “These are selected witnesses.” The verifier hard-codes the three triples. |

## 1. Replay and AST

Both commands were run on the audited source:

```sh
python -I -B scripts/phase58_w1_a2_pell_astra.py
python -I -B -O scripts/phase58_w1_a2_pell_astra.py
```

Each returned exit 0 and an empty stderr. The two standard outputs are the same 1,683-byte ASCII file, line endings LF, with no CR. Digests:

- Script SHA-256 `d36572f997e06454b3ca5443e31c5880554ade56be4334652c88c3d7cb9f8508`
- Stdout SHA-256 `1d2d2ba1e4e7883337e726efa45d2746e69eb3dc24ffc9000ee2ae671a636eda`

Both match the note. An independent `ast.walk` of the same bytes finds no `ast.Div`, no `ast.Assert`, no `float` or `complex` name, attribute, or literal, and no `eval` or `exec`. Floor division and `math.isqrt` are the arithmetic that remains, and both are exact on these integers.

The printed certificate matches §3 and §5: core cutoffs `0,1,2,3`, `9,10,11,11`, `6,7`, `5,6`, `3,4,5,5,6`; early actual hits `(2,3)`, `(0,1)`, `(0)`, `(0)`, `(0)`; witnesses `(8,4)`, `(656,4)`, `(218,2)`, `(20,2)`, `(24,5)`; narrow words `110002`, `200010`, `220011`; control `2889/1292`, period 144, visits `16,113,115,122`, and `248/576`.

## 2. The square residue and the full alphabet

### Identity

For \(y^2+By+C=0\), \(D=2y+B\), \(h=3^m\), \(P=\lfloor hy\rfloor\) and \(u=\{hy\}\),

\[
Q=P^2+BhP+Ch^2=-hw,\qquad w=Du-u^2/h,
\]

so \(r=(P^2\bmod h)/h=\{-w\}\). On \((0,1)\), \(w\) increases from 0 to \(D-h^{-1}\). For \(D^2\in\{20,5,8,32\}\) one has \(D>2\), so the derivative \(D-2u/h\) stays positive. If \(j-1<w\le j\) then \(r=j-w\). A residue \(r\le\rho<1\) therefore means \(w\in[j-\rho,j]\) for a unique \(j\in\{1,\ldots,\lfloor D\rfloor\}\). The partial slot \(j=\lceil D\rceil\) has \(r>\lceil D\rceil-D\), which is larger than \(1/20000\), \(1/350\), \(3/1000\) and \(19/1000\), and for the broad interval it is larger than \(1/2\) because \(\lceil\sqrt{20}\rceil-\sqrt{20}>1/2\). That slot contributes nothing.

The inverse of a clipped value \(s\) is \(2s/(D+\sqrt{D^2-4s/h})\). The endpoints \(r=\rho\) and \(r=0\) are the lower and upper ends of this interval. Both were included in the brackets below.

### Printed radii

Integer comparison gives the strict gaps in the note:

\[
20\cdot 356482^2\cdot 20000^2<19999^2\cdot 3^{26},
\qquad
8\cdot 257^2\cdot 350^2<349^2\cdot 729^2.
\]

Hence \(\Delta_5>1/20000\) and \(\Delta_2>1/350\). A rational enclosure of the square roots puts the differences above \(4\cdot 10^{-6}\) and \(1\cdot 10^{-5}\) respectively. The closed interval \([0,1/20000]\) sits inside the \(\Delta_5\) branch, and \([0,1/350]\) sits inside the \(\Delta_2\) branch.

The half-lift identity \(3^{13}\cdot T_5/2=178241\) and \(3^6\cdot T_2=257\) are the definitions of those fractions. The content of the sharpness check is the predecessor:

- \(178240\) in thirteen trits is `0100001111111`, alphabet \(\{0,1\}\).
- \(256\) in six trits is `100111`, alphabet \(\{0,1\}\).

The next integers are `0100001111112` and `100112`, both full. For any proposed radius above \(\Delta_d\), an irrational tail just below \(T_d\) keeps the defective word, and for all large \(m\) its residue \(1-Du+u^2/3^m\) lies strictly between \(\Delta_d\) and the proposed radius. That is the right edge: the defective cylinder is outside every radius \(\le\Delta_d\). The note’s restriction of this sharpness to unrestricted tails, with the quadratic orbit left open, matches the argument.

### Carries

The tail of \(\varphi\) is \((u+b)/2\) with \(b=(P+1)\bmod 2\), because \(3^m\) is odd. Both parities are enumerated. The tail of \(\sqrt 8\) is \(\{2u\}\). Reading the last \(L\) trits of \(\lfloor 3^L(au+b)/c\rfloor\) is \(\lfloor 3^L\{(au+b)/c\}\rfloor\), so the integer carry in \(2u\) and in \((u+1)/2\) is included. At the \(m=12\) brackets the branch \(j=2\) of √2 sits near \(u\approx 0.707\), and the three-trit word of \(\{2u\}\) is `102`.

### What \(m\ge 12\) forces

On each branch the script’s enclosure

\[
T_d+\frac{j-1}{D_+}\le u<\frac{j+3^{-12}}{D_-}
\]

contains every tail with \(r_m\le\Delta_d\) and \(m\ge 12\). Here \(D_\pm\) are the adjacent multiples of \(10^{-15}\) around \(D\). The enclosure is a superset: \(D_+>D>D_-\), the quadratic term only pushes \(u\) upward from \((j-\Delta_d)/D\), and \(u^2<1\). The verifier’s range on that superset is entirely full-alphabet for every branch and every map

\[
(u,6),\quad (u/2,13),\quad ((u+1)/2,13)
\]

in field 5, and

\[
(u,6),\quad (\{2u\},3)
\]

in field 2. An independent bracket of the exact inverse, at scale \(10^{30}\), reproduces the same conclusion for the inner radii at \(m=12\): one six-trit cylinder per √5 branch (`020001`, `110002`, `200010`, `220011`), ten or eleven thirteen-trit cylinders per parity of \(\varphi\), and the √2 / √8 cylinders `100112` / `201` and `201001`–`201002` / `102`. Every one of those strings contains \(\{0,1,2\}\).

Edges, all inside that checked set:

- \(m=12\) is the widest upper end of the uniform family \(m\ge 12\), since \(3^{-m}\) is largest there.
- \(r=0\) is \(w=j\), the upper endpoint.
- \(r=1/20000\) and \(r=1/350\) are the lower endpoints of the inner radii, strictly above the \(\Delta_d\) endpoint.

### Window lengths

The lengths 6, 13, 6 and 3 are sharp for these radii. At the lower end of branch \(j=1\) for all large \(m\):

| Number | Word in the forcing interval | Proper prefix | Missing digit |
| --- | --- | --- | --- |
| √5, 6 places | `020001` | `02000` | 1 |
| \(\varphi\), lower parity, 13 places | `0100001111112` | `010000111111` | 2 |
| √2, 6 places | `100112` | `10011` | 2 |
| √8, 3 places | `201` | `20` | 1 |

Branch \(j=2\) of √8 is `102`, whose two-trit prefix `10` misses 2, so the three-place window is also forced by that branch. A shorter uniform window fails.

### Exact uniform cuts for the printed radii

The same inverse bracket, now a proved superset of the true branch, was evaluated at the neighbouring cuts.

- Radius \(1/20000\), both √5 (6 places) and \(\varphi\) (13 places, both parities). At \(m=3\), branch \(j=2\) is the single word `110010` (no 2) and branch \(j=4\) is the single word `220022` (no 1). The second of these is the note’s witness \((z,j)=(656,4)\). The same bracket was run at every \(m\) from 4 through 12, on every branch and both parities, and it meets only full-alphabet words. For \(m>12\) the inner radius sits inside the \(\Delta_5\) enclosure already checked by the verifier. So the uniform statement begins at \(m=4\).
- Radius \(1/350\), both √2 (6 places) and √8 (3 places). At \(m=2\), branch \(j=2\) of √8 is the single word `110` (no 2). The bracket is full-alphabet at \(m=3\) and at every \(m\) from 4 through 12, and for \(m>12\) it sits inside the checked \(\Delta_2\) enclosure. So the uniform statement begins at \(m=3\).

The note’s hypothesis \(m\ge 12\) is the cut where one interval, with upper end \(3^{-12}\), covers every larger \(m\) for the slightly bigger radius \(\Delta_d\). That enclosure was re-checked by the verifier and is correct. It is a sufficient cut, not the minimal cut for \(1/20000\) and \(1/350\). Nit 1 records the distinction. Nothing in §3 calls 12 minimal for the alphabet theorem; the sharp uniform cut it does claim is the outer-word cut at 4, and that one is sharp because `220022` meets the branch at \(m=3\).

The five outer-word cutoffs and the one-step-earlier witnesses were recomputed with the squared comparison. The narrow √5 enlarged-interval cutoffs are 9, 10, 11, 11: the \(j=1\) bound is \(8000\,s^2\) with \(s=1-7/160000\), and \(3^8=6561<7999.3<3^9\). The broad core \([15/128,67/384]\) satisfies \(\sqrt{20}\,l-l^2>1/2\), \(\sqrt{20}\,t<1-4/81\), and \((1/9,2/9)\), so the aligned word is `01` at every \(m\ge 0\).

## 3. Pell window and the three hits

The distance bound is the one used. For \(h=3^m\le Q_n^{2-\varepsilon}\),

\[
\Bigl|\frac{hp_n}{Q_n}-hx\Bigr|
=\frac{h}{Q_n(p_n+xQ_n)}
\le\frac{Q_n^{-\varepsilon}}{a+x},
\]

because \(p_n/Q_n\ge a=\lfloor x\rfloor\) for these two continued fractions, with equality only at \(n=1\). The signed quantity \(-(-1)^n h/[Q_n(p_n+xQ_n)]\) is \(h(x-p_n/Q_n)\). Later estimates use the absolute value. For a companion \((Ax+B)/c\) the factor is \(A/c\), and replacing \(x\) by \(\lfloor x\rfloor\) enlarges the error. The verifier’s \(\varepsilon=1/2\) test \(3^{2m}\le Q_n^3\) is the special case \(h\le Q_n^{3/2}\).

Doubling was re-derived: \(Q_{2k}=2p_kQ_k\), \(p_{2k}=2p_k^2-(-1)^k\), the two congruences modulo \(2p_k\) and \(2Q_k\), and the reconstructed phase \(2p_k\langle 3^mp_k\rangle_{Q_k}-(-1)^k 3^m\). The 3-adic formula was re-derived from the binomial expansion in \(\mathbb Z[\sqrt d]\): if \(\ell\mid Q_r\) and \(\ell\nmid p_r\), which follows from the norm \(\pm 1\), then \(v_\ell(Q_{r\ell^t})=v_\ell(Q_r)+t\). For \(\ell=3\) the entry point is 4, \(Q_4=72\) or \(12\), and

\[
v_3(Q_n)=\begin{cases}v_3(n)+2&d=5,\ 4\mid n,\\ v_3(n)+1&d=2,\ 4\mid n,\\ 0&4\nmid n.\end{cases}
\]

Spot checks at \(n=4,8,12,16,24,36\) in both fields match, including the norm \(\pm 1\). Along \(n=4\cdot 6^k\) the \(\{2,3\}\)-part of \(Q_n\) is exactly \(18n\) for √5 and \(3n\) for √2, so the claim that a fixed finite prime support contributes \(O_{S_0,d}(n)\) is true: \(\prod p^{v_p(Q_n)}\) is a constant times the \(S_0\)-part of \(n\).

Independent binary powering at the three narrow indices gives norm \(+1\), the window \(3^{2m}\le Q_n^3\), membership in the linear core \(J_j\), and a positive transfer margin. Slack is the bit length of \(Q_n^3\) minus the bit length of \(3^{2m}\).

| Branch | \(n\) | \(m\) | Window slack | Core and margin | √5 word | \(\varphi\) word, 13 places |
| ---: | ---: | ---: | ---: | --- | --- | --- |
| 2 | 16500 | 32415 | 335 bits | both hold | `110002` | `2011121112000` |
| 4 | 27000 | 52432 | 2489 bits | both hold | `220011` | `2211201112210` |
| 3 | 34000 | 66087 | 2941 bits | both hold | `200010` | `1000011112111` |

The √5 words are the unique six-trit cylinders of those branches, and each \(\varphi\) word lies in the corresponding parity bracket of §2. All six strings contain \(\{0,1,2\}\). The radical prefixes were recomputed with `isqrt` alone, without the convergent, and give the same words and \(r_m\le 1/20000\). The joint witnesses \((n,m)=(128,128)\) and \((1286,1286)\) likewise give (`100112`, `201`) and (`201002`, `102`), with \(r_m\le 1/350\).

These are finite certificates. The note says so, and the infinitude of window hits is stated as open. `OB-02` in `occurrence-benchmarks.toml` remains `known_infinite_occurrence = "Open"` for ternary √2. Nothing in the audited note asks for a status change.

The \(n=6\) control was recomputed independently: convergent \(2889/1292\), multiplicative period 144, visits to \([1/8,1/6]\) at \(m=16,113,115,122\), and \(3^{13}\le 1292^2<3^{14}\), so the \(\varepsilon=0\) window stops at 13. Of the 576 units modulo 1292, 248 meet the broad core by cut 13, and the Pell numerator is not among them. The exceptional-set count \(2R(79/81)^b\) is an upper bound: two full four-trit cylinders sit in \([11/81,13/81)\subset[1/8,1/6]\), \(b\le\lfloor\log_{81}R\rfloor\) gives \(\lceil R/81^b\rceil\le 2R/81^b\), and multiplication by \(3^i\) permutes the units. It is a bound on avoiders, not a proof that the Pell seed is a hitter.

## 4. Corvaja–Zannier

Proposition 2 of arXiv:math/0311030v2 says that, for fixed \(K\), fixed \(S\), and \(\varepsilon>0\), all but finitely many \(S\)-unit solutions of

\[
\sum_{\mu}\log^-\max\{|u-1|_\mu,|v-1|_\mu\}<-\varepsilon\max\{h(u),h(v)\}
\]

lie on subgroups \(u^p=v^q\). Here \(\log^-=\min\{0,\log\}\), and the absolute values are normalized so that \(H(x)=\prod\max\{1,|x|_\mu\}\) is the absolute Weil height. For multiplicatively independent pairs the contrapositive is the note’s display

\[
-\sum_\nu\min\bigl(0,\log\max(|U-1|_\nu,|V-1|_\nu)\bigr)\le\eta\max\bigl(h(U),h(V)\bigr).
\]

The specialization fits the hypotheses.

- \(K=\mathbb Q(\sqrt d)\) and \(S\) the archimedean places together with the places above 3 are fixed.
- \(U=\alpha^{4n}\) is a global unit (\(\alpha=2+\sqrt 5=\varphi^3\), or \(\alpha=1+\sqrt 2\)), and \(V=3^t\) is an \(S\)-unit.
- A relation \(U^i=V^j\) forces \(j=0\) by norms (\(\mathrm{Norm}(\alpha)=-1\), \(\mathrm{Norm}(3^t)=3^{2t}\)) and then \(i=0\) because \(\alpha>1\). The pair never lies on a proper subgroup.
- \(\alpha^{4n}-1=\alpha^{2n}\cdot 4\sqrt d\cdot p_n\cdot Q_n\), and \(\sqrt d\) is an algebraic integer in both fields, so \(Q_n\) divides \(U-1\) in \(\mathcal O_K\). Any positive divisor of \(3^t-1\) divides \(V-1\) in \(\mathbb Z\).

Let \(G=\gcd(Q_n,3^t-1)\). At every finite place over a prime divisor of \(G\), both \(|U-1|\) and \(|V-1|\) are at most \(|G|\). Those places contribute at least \(\log G\) to the left side under the paper’s absolute normalization; every other place contributes a nonnegative amount. Heights are \(4n\,h(\alpha)\) and \(t\log 3\), hence \(O_C(n)\) for \(1\le t\le Cn\). A constant factor from a relative-versus-absolute reading of the places is absorbed in \(\eta\). Sending \(\eta\to 0\) after discarding the finite exceptional set yields

\[
\max_{1\le t\le Cn}\log\gcd(Q_n,3^t-1)=o(n).
\]

Since \(3^t-1\) is coprime to 3, the gcd already divides \(R_n=Q_n/3^{v_3(Q_n)}\). Also \(3^{v_3(Q_n)}=O(n)\), so \(\log R_n=n\log\alpha+O(\log n)\) and \(R_n>1\) for large \(n\). If a divisor \(D_n\mid R_n\) satisfies \(D_n\ge Q_n^\delta\) and \(\mathrm{ord}_{D_n}(3)=O(n)\), then \(D_n\) divides \(3^t-1\) for some \(t\le Cn\), contradicting the gcd bound. Thus \(\mathrm{ord}_{R_n}(3)/\log Q_n\to\infty\) along every infinite set of indices, prime or composite modulus alike. The accuracy window has length \((2-\varepsilon)\log_3 Q_n=O(n)\). A complete period modulo \(R_n\), or modulo any divisor at least \(Q_n^\delta\), is longer than that window for all large indices on every infinite subsequence.

The argument leaves small prime-power divisors free to have short orders, and it leaves a large least common multiple of many short orders untouched. The note says both things. It does not produce a visit. Section 4 correctly makes the missing step the Pell numerator itself, outside the exceptional set of avoiders, with the cut tending to infinity. Bourgain–Konyagin’s subgroup sums and Vandehey’s incomplete Korobov sums are cited only to explain why they do not supply the scalar inequality on these moduli; they are not inputs to a positive theorem.

The label on the citation is **External input**. The Pell specialization and the order limit are **Paper proof** from that input. The header’s “Paper proof using External input” matches that split.

## 5. Labels and links

The three narrow hits, the companion witnesses, and the \(n=6\) control sit under **Finite certificate**. The conditional Fourier inequality is stated as a sufficient test that is not established. The self-review sentence that the recurrence verdict is incomplete, with the missing implication in §4, matches the body.

The Lean anchors cited in the header exist and are the theorems named: `ternary_double_perm_full_alphabet` at `Phase57TernaryCarry.lean` line 81, `ternary_eight_111_full_alphabet` at line 489, `ternary_sqrt_five_square_residue` at line 624, and `ternary_outer_recurrence_iff` at `Phase56ClassicalRecurrence.lean` line 213.

Cross-provider AI review is not independent human peer review.
