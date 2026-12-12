# R1-D1-Euler-Grok review of coupled exceptional starts

**Reviewer:** R1-D1-Euler-Grok (Grok 4.7), cross-provider audit of W1-D1-Euler (Astra xhigh).
**Targets:** [w1-d1-euler-starts-astra.md](w1-d1-euler-starts-astra.md), [phase57_w1_d1_euler_astra.py](../../scripts/phase57_w1_d1_euler_astra.py).
**Scope:** The ternary obstruction at the doubled shift, the mod-6 digit law and the full suffix congruence, the weighted discrepancy coefficient, the survival of `BA-259` under exact two-column reconstruction, and the finite certificate. This is a cross-provider AI review. It is not independent human peer review, and it changes no evidence label, registry entry, or benchmark status.

## Verdict

**Accept.**

No Critical, Major, Minor, or Nit findings. Equations (1), (3) and (3a) hold for \(e\). The coefficient in (4) is the reciprocal of \(\log b\) times the reciprocal of the arithmetic mean \((1-\theta)\log(2-\delta)+\theta\log 2\), and the weighting runs in the direction that the telescoping sum justifies. `BA-259` still has exceptional share one after the two-column test. `OB-16` and any unconditional improvement of Euler's leading discrepancy coefficient remain **Open**.

## What was re-derived

**The three-digit transition.** Let the maximal run of symbol \(c\) occupy positions \(n+1,\ldots,n+H\), and set \(d=n-H\), \(Q=2\cdot 3^n\), \(m=2A+c\) and \(Y=Q(Qe-m)\). The length-\(H\) cylinder gives \(|2\{3^ne\}-c|\le 2\cdot 3^{-H}\), hence \(|Y|\le 4\cdot 3^d\). Maximality makes the preceding digit different from \(c\), and \(2\equiv -1\pmod 3\), so \(m\equiv c-A\not\equiv 0\pmod 3\).

The inherited variable-height bound supplies a scale \(k\) with \(|2Y-P|<128U^2/k\), \(U=4\cdot 3^d\), and \(3\nmid P\). For \(n\ge 1\),
\[
24x_{2n-1}=2Y+4m3^n-24A_{2n-1}
\]
lies at the same distance from an integer congruent to \(P\) modulo 3. The closed pure cylinders of length three, multiplied by 24, stay at distances \(1/9\), \(5/9\) and \(1/9\) from the integers prime to 3. The minimum is \(1/9\), so
\[
128\cdot 9\cdot U^2=18432\cdot 3^{2d}.
\]
Thus \(k>18432\cdot 3^{2d}\) forces a transition among digits \(2n,2n+1,2n+2\). If the triple is constant, that scale also satisfies \(k\le 18432\cdot 3^{2d}\). Combined with \(k\gg n/\log n\) whenever \(3^d\le\sqrt n\), this is (1). The factor \(1/2\) is the square in \(U^2\). The witness \(x=1/24\) begins \(00\) in base 3 and has \(24x=1\), so a two-digit window has no uniform positive margin. Cases with \(d>\tfrac12\log_3 n\), or with \(H\) bounded, already satisfy (1).

**Coupled runs, and the thin guard.** If the run that starts at \(m'+1\) reaches position \(2n+2\) and \(m'\le 2n-1\), it contains all three positions. The two inequalities in (3) are the same statement, because \(d=n-H\) turns \(m'\ge 2n\) into \(m'-(n+H)\ge d\). An immediate successor of a run that ends at or before \(2n-1\) therefore has length at most \(d+1\).

For \(\tilde\nu_j=2^j+\lfloor j/8\rfloor+24\) the zero-run deficit is \(2\tilde\nu_j-\tilde\nu_{j+1}+1=j/8+O(1)\). That is below \(\tfrac12\log_3(n/\log n)-\Omega(j)\). The next spike lies at least 24 places before \(2n\), and the spike after that lies beyond \(2n+2\), so the triple in (2) is \(000\). The following long zero run starts one digit after the preceding run ends, while the deficit tends to infinity, so (3) fails by an unbounded amount. Consecutive greedy starts on this word are still eventually all exceptional. The Padé transition excludes the word as a tail of \(e\); it does not exclude consecutive exceptional starts on a general radix orbit.

**The mod-6 law, the lag-one test, and the suffix.** For a run of ones, \(m=2A_n+1\) is odd and prime to 3, so \(m^2\equiv 1\pmod{24}\). For \(n\ge 1\), \(4m3^n\equiv 12\pmod{24}\). The Padé numerator and denominator states modulo 24 are periodic of period 12 under \(D_0=D_1=1\), \(E_0=1\), \(E_1=3\) and the common recurrence. On one full period, for every residue of \(m\) coprime to 6 and for both parities of \(n\), the signed product \(P\) satisfies \(P\equiv 3\pmod 8\) and
\[
P+4m3^n\equiv
\begin{cases}
7\pmod{24} & k\equiv 2,3,4\pmod 6,\\
23\pmod{24} & k\equiv 0,1,5\pmod 6.
\end{cases}
\]
The same split follows from the kernel-verified denominator pattern \(D_k\equiv 1,1,1,-1,-1,-1\pmod 3\): the only residues modulo 24 that are \(7\pmod 8\) and prime to 3 are 7 and 23, and \(P\pmod 3\) selects between them. Whenever \(|2Y-P|<1\),
\[
8A_{2n}=4m3^n+P-7.
\]
Reducing the lattice factors modulo \(3^n\) gives the second line of (3a). Since 8 is invertible modulo \(3^n\), that congruence determines \(A_{2n}\) modulo \(3^n\), which is exactly the block of \(n\) ternary digits ending at \(2n\), including leading zeros. The first digit of that block is 0 or 2 according to the class above, never 1.

The same residue decides the lag-one test at index \(2n-1\). The limits are \(7/24\) and \(23/24\). An error smaller than 1 in \(24x_{2n-1}\) moves \(2x_{2n-1}\) by less than \(1/12\), so
\[
\|2x_{2n-1}\|>1/3\quad\text{or}\quad\|2x_{2n-1}\|<1/6
\]
in the two classes. For base 3 the hit threshold is \(1/4\). The first classes are hits and the second are not. A tail on the digits \(\{1,2\}\) has \(\|2x\|\le 1/3\), so every sufficiently precise actual middle run in such a tail excludes \(k\equiv 2,3,4\pmod 6\). The hypothesis \(3^{2d}=o(n/\log n)\) is exactly what makes \(128U^2/k<1\) at the inherited scale. A frequency of these classes among the actual runs of \(e\) is not proved.

**The middle-run control is excluded by (3a) and not by the older return.** The recursion \(n_{16}=2^{16}\), \(d_j=2\lfloor j/8\rfloor\), \(n_{j+1}=2n_j+d_j+1\) satisfies \(n_j\asymp 2^j\). Because \(\sqrt 3<2\), one has \(3^{2d_j}=o(n_j/\log n_j)\). The alternating bridge of length \(2d_j+1\) begins and ends with 2, and \(d_j\) is even, so the digit at \(2n_j\) is 1, followed by \(d_j+1\) digits of \(2121\ldots\). Both classes in (3a) forbid that digit for \(e\). Inside the one-run the displacement with \(r\) ones left is \(2\cdot 3^{-r}(y-1/2)\) for a phase \(y\in[2/3,1]\), so there is no hit while \(r\ge 2\). The bridge is at most \((\log 3/(2\log 2)+o(1))K\) digits, with coefficient \(\log 3/(2\log 2)<1\). After initialization the greedy starts are consecutive long-run exceptions for every fixed \(\delta>0\). The interrupted runs before \(2n_j\) have length one, and \(3d_j>\log_3 n_j+O(1)\), so the older alternating return accepts the word. Equation (3a) is a strictly stronger arithmetic test on these starts.

**The weighted coefficient is not reversed.** Propagation gives \(s\le b^{t(p)-p}d_p<bs\). The negation of \(E(p)\) is \(d_p\ge bs\,b^{-(1-\delta)p}\), which forces \(t(p)<(2-\delta)p\). Under the envelope \(t(p)\le 2p+o(p)\) and \(K=o(p)\) for \(p\ge p_0=\lceil(\log N)^2\rceil\), each log-jump is at most \(\log(2-\delta)+o(1)\) or \(\log 2+o(1)\). The sum of the log-jumps is \(\log p_J-\log p_0\ge\log N-O(\log\log N)\). An upper bound on the average log-jump is therefore a lower bound on \(J/\log N\). Because \(\log 2>\log(2-\delta)\), the heaviest average compatible with exceptional share at most \(\theta\) puts weight \(\theta\) on \(\log 2\) and weight \(1-\theta\) on \(\log(2-\delta)\). The Phase 56 packing then contributes a factor \(K/\log N\to 1/\log b\). The resulting lower bound is (4). Replacing the arithmetic mean of the logarithms by the average of the separate reciprocals would be larger, by convexity of \(1/x\), and the construction below shows that larger constant is false.

The same telescoping gives the pair form. On \(J\) indices the number of \(h\)-adjacent exceptional pairs is at least \(2\#E-J-h\), so an \((\eta+o(1))J\) pair bound yields share at most \((1+\eta)/2\). Excluding adjacent pairs gives \(\theta=1/2\) and denominator \(\log b\cdot\log\sqrt{2(2-\delta)}\).

**Sharpness for radix orbits.** The Beatty flags \(f_j=\lfloor(j+1)\theta\rfloor-\lfloor j\theta\rfloor\) produce gaps \(\lambda_j\in\{2-\delta,2\}\) whose logarithms average to \(L=(1-\theta)\log(2-\delta)+\theta\log 2\), with an \(O(1)\) discrepancy. The normalized recursion stays positive for \(\nu_0\) larger than the stated convergent series, so \(\log\nu_j=Lj+O(1)\) and the gaps tend to infinity. The only late hits are one place before a spike: the lag-one displacement tends to \(1/b>s\), while two or more places before a spike it is at most \((b-1)b^{-2}(1+o(1))<s\). Fast steps meet \(E(p)\); slow steps stay above the threshold because \(b-1>b/(b+1)\). The arc \([0,2b^{-\lfloor\log_b N\rfloor})\) has bounded cost and at most \(X^2/(L\log b)+o(X^2)\) outside rows. Thus the leading coefficient in (4) is attained. The alternating flags at \(\theta=1/2\) attain the half-share bound from pair exclusion.

**Two-column reconstruction, and why `BA-259` survives.** For a greedy edge, \(C=B\epsilon_p-\epsilon_u\) and \(sb^K-1/2\le|C|<bs\,b^K+1/2<b^K\) once \(K\ge 1\). In base 3 this gives \(v_3(m_u)=v_3(C)\le K-1\) and 3-part at least \(3^{u-K+1}\) in the reduced arrival denominator. The identities (6) and (8) are the unimodular transports of the two consecutive columns; the sign \(\sigma=\pm 1\) is preserved on both the denominator and the numerator. For \(0<\delta<2-\sqrt 2\) an exceptional pair has \((u-p)/u\ge(1-\delta)/(2-\delta)-o(1)>\delta/2\), so both centered residues equal the true cofactors. The threshold \(2-\sqrt 2\) is exactly the root of \((1-\delta)/(2-\delta)=\delta/2\).

The convergent formulae
\[
q_{3m-1}=(D_{m+1}-D_m)/2,\qquad q_{3m}=(D_{m+1}+D_m)/2,\qquad q_{3m+1}=D_{m+1}
\]
follow by induction from \(q_2=3\), \(q_3=4\), \(q_4=7\) and one block of partial quotients \(2(m+1),1,1\). The kernel-verified adjacent valuations then give (9), and dividing by 2 does not change the 3-part. Only one of \(m\) and \(m+2\) is divisible by 3, so each \(M_i\) is at least \(q_i/(2(m+2))\). A Phase 56 arrival has 3-part at least \(3^{u-K+1}\) with \(u\ge p_0\gg K\), while every Euler convergent of index \(O(u)\) has 3-part \(O(\log u)\). For large \(N\) the arrival fraction is therefore not a convergent of \(e\).

On one greedy chain a fixed primitive direction meets each admissible class \(l\bmod 3\) at most once: (10) pins \(D_l/D_{l-1}\) to precision \(3^{u-v_3(C)}\), the ratio isometry forces that power to divide the index gap, and \(3^{p_0-K+1}\) exceeds the \(O(N)\) range of the indices. The ratio \(D_l/D_{l-1}\) is \(-1\pmod 3\) for \(l\equiv 0\pmod 3\) and \(+1\) otherwise, so a direction has total multiplicity one or two according to its residue. The number of directions still grows with \(u\).

For \(\nu_j=2^j+8j+24\) the zero run after \(\nu_j\) has length \(2^j+7\) and deficit \(8j+17\), which lies above (1). With \(A_{j+1}=3^{\nu_{j+1}-\nu_j}A_j+1\), every post-initial carry on the \(N=3^{16}\) chain is exactly \(2\cdot 3^{K-1}\). Here \(K=5\), so \(C=162\), and \(-\log_3 d_p=(1+o(1))p\). Every fixed \(\delta>0\) therefore makes the exceptional share tend to 1. Zhang's Theorem 1, applied to the weights \(3^{-8j-24}\) as in Phase 56, gives \(\mu(x_*)=2\) and is an external input. It puts the control's own convergents under (6)–(8). At least one of two consecutive denominators is prime to 3, so one cofactor is at least half its denominator, and the primitive heights on the checked arrivals are strictly increasing. Exact reconstruction does not force the share below 1. The valuations (9) remain additional Euler data; they are not a theorem about this word.

The bounded marker \(001101\) with the stated suffixes has runs of length at most 2. A ternary delay \(r\) puts the sample within \((3/8)3^{-r}\) of a pure center, while the cylinder margins are \(3^{-r}/2\) or \(3^{-r}\), so \(r\le 2\) and every late exception is absent.

## Evidence labels

Equations (1)–(3), (3a), the two-column identities, the multiplicity bound, the radix-orbit sharpness, and the separation of the three controls are **Paper proof**, using the inherited Padé scale and the Phase 56 packing. The Euler column valuations are a **Lean-supported paper proof**: the adjacent 3-adic valuations and the determinant of magnitude 2 are kernel-verified, and the identification with every third convergent is the induction above. Formula (4) is **Conditional** on a subunit exceptional share along the greedy chain. Zhang's computation of \(\mu(x_*)\) is **External input**. The verifier is a **Finite certificate**. The share bound for \(e\), a fixed discrepancy margin, recurrence of each prescribed ternary digit, and any unconditional leading coefficient larger than \(1/(\log b\cdot\log 2)\) are **Open**.

`OB-16` remains Open: (3a) constrains the digit at \(2n\) on a long run of ones, and it does not produce infinitely many occurrences of a named ternary digit. `BA-259` remains in force. Its recorded bypass is still a sublogarithmic count of extreme shifts, which this note does not prove; an upper bound on literal Euler matches in (8) is stated as open arithmetic input. No benchmark status changes.

## Replay

The audited script is 15,771 bytes, SHA-256 `35177952da348e9c80e5cc3444312a4f96e3eb7050408a3ff87428ea1f6ec9e3`. An independent `ast` walk on Hail counted 5,219 nodes: no `ast.Div`, no `ast.Assert`, no float or complex constant, and no `float` or `complex` name, attribute, or alias. The 23 floor divisions are integer division.

Hail, Linux x86_64, CPython 3.14.4, from those working-tree bytes:

```text
python3 -I -B  phase57_w1_d1_euler_astra.py     exit 0   stdout 753 bytes   stderr 0
python3 -I -B -O phase57_w1_d1_euler_astra.py   exit 0   stdout 753 bytes   stderr 0
python3 -I -B  phase57_w1_d1_euler_astra.py --exchange     exit 0   stdout 7297 bytes   stderr 0
python3 -I -B -O phase57_w1_d1_euler_astra.py --exchange   exit 0   stdout 7297 bytes   stderr 0
```

Each pair of stdout buffers is byte-identical. Stdout SHA-256 `78d751d0ba1fe83851fcd9832cd731edd6fb8c1e5971fa140c78fd640606215d`. Exchange stdout SHA-256 `b7fa83d9bcfc8197b45ad710dc080c3c7c492536059dce63fed213d3b914e585`. Empty stderr SHA-256 `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855`.

The transcript reports 453 denominator columns, 56 one-run starts on \(1\le n\le 256\) with no scale satisfying \(|2Y-P|<1\), and 1,152 signed cells. The exception sets on \(0\le p\le 700\) are \(\{0,1,2,5,6\}\) in base 2 and \(\{0,1,2\}\) in base 3. The ternary Phase 56 prefix has 68 edges and 68 distinct direction keys; its checked edges have no doubly exceptional pair. BA-259 at \(N=3^{16}\) gives \(309\to 348\to 612\to 1132\), with departure flags \(0,1,1\), unique lifts on the last two edges, and primitive heights 128, 234 and 441 bits. The three exchange rows are the early Euler edge \(0\to 2\), with \(C=4\), \((q,M,z)=((4,7),(2,7),(2,-1))\) and null \(N\), and the two BA-259 pairs, both with \(C=162\), gcd pairs \((1,81)\) and \((2,1)\), and cofactor bit lengths \((728,724)\) and \((1337,1348)\). The cylinder margins are \(1/9,5/9,1/9\), the thin-guard deficits at \(j=256,512,1024\) are \(57,89,153\), and the middle-run control through \(j=1024\) keeps the pivot digit equal to 1.

Cross-provider AI review is not independent human peer review.
