# Exact binary word-coverage classification for Euler's cube (audit and reconstruction)

Phase 48, Wave 1, Lane W1-A (Claude Sonnet 5.5). Evidence labels follow `docs/research-objectives.md`. Cross-model review is not independent human peer review. No registry, benchmark, README or Lean file is edited by this lane. [Replay script](../../scripts/phase48_a_euler_exact_sonnet.py)

## 0. Verdict

**The proposed exact theorem holds as stated.** For every width $L\ge5$, $M=2^L$, $T_n=n(n+1)/2$, and every $N$,

```math
\texttt{CoversAllWords}\ N\ L\iff \mathrm{thr}(L)\le N,\qquad
\mathrm{thr}(L)=\begin{cases}T_{M-18}-2 & L\ge6\text{ and typeA }L\ 2,\\ T_{M-10}-2 & \text{otherwise.}\end{cases}
```

Equivalently $N_{\min}(L)=\mathrm{thr}(L)$. The Lean library already proves every piece except one: the **covering side at type-A widths**. That piece is Proposition U_A below, and the proof lead survives audit with five repairs (§3.3). It needs no case split between small and large $L$: it works for every type-A $L\ge8$, so $L=8$ and $L=15$ need no brute-force certificate.

| Item | Result | Label |
|---|---|---|
| Lower side, both cases, $L\ge5$ | `eulerCube2_coverage_lower`, `eulerCube2_coverage_lower_of_not_typeA`, `eulerCube2_coverage_exact_small` already prove $\neg$Covers at $\mathrm{thr}(L)-1$ | Kernel-verified (Phase 47) |
| Upper side, not type A, $L\ge5$ | `eulerCube2_coverage_upper` | Kernel-verified (Phase 47) |
| Upper side, type A, $L\ge8$ (Prop. U_A) | Every word ends by $T_{M-18}-2$ | **Paper proof** (this note) + **Finite certificate** (all codes $8\le L\le18$, sampled to $L=30$) |
| Type A is empty for $L=5,6,7$ | `no_typeA_six_seven`, and $n=5,7$ fail directly at $L=5$ | Kernel-verified / finite |
| $N_{\min}(L)$, $5\le L\le18$ and unique missing word at $N_{\min}-1$ | table in §6 | **Finite certificate** (exact structured scan; independent brute force on digits for $L\le11$) |
| Kernel object vs product | statements are about $S=\sum(-1)^n(2n+1)2^{-T_n}$; $E_2^3=S$ is Jacobi | **External input** (§1) |

Missing word at $\mathrm{thr}(L)-1$, every $L\ge5$: $v_{L,3}=M/2-9$ (binary $0\,1^{L-5}\,0\,1^3$) at type-A widths $L\ge8$, and $v_{L,2}=M/2-5$ (binary $0\,1^{L-4}\,0\,1\,1$) at all other widths including $L=5$. At $L=10$ the run finishes at digit $514{,}603$ with hard word code $507$ (confirmed).

## 1. Scope: kernel statement versus the product

All theorems in `NormalityChecker/EulerCubeCoverage.lean` concern the series

```math
S=\sum_{n\ge0}(-1)^n(2n+1)\,2^{-T_n}=\texttt{eulerCubeSum 2}.
```

The sentence "the binary digits of $E_2^3=\prod_{j\ge1}(1-2^{-j})^3$" additionally uses Jacobi's identity $\prod(1-q^n)^3=\sum(-1)^n(2n+1)q^{T_n}$ at $q=1/2$ (**External input**, DLMF 20.5). The script checks the coefficient identity through $q^{600}$ (a finite sanity check of the external input, not a proof at $q=1/2$). The digits of $S$ from the block formula agree with exact alternating-series brackets for digits $1,\dots,3000$ (0 mismatches, 0 undecided). The registry text for GF-442 correctly separates these two layers; the exact theorem should inherit the same split: "kernel-verified for $S$; for $E_2^3$ via Jacobi."

## 2. What Lean already supplies

Names are in `NormalityChecker/EulerCubeCoverage.lean`; `private` lemmas are reusable only inside that file.

| Piece | Declaration | Used for |
|---|---|---|
| Interior window code | `eulerCube2_window_code` (n L h, hn, hfit : h+L ≤ n) | all interior rows |
| Window split | `floor_window_split`, `block_end_window`, `block_start_window`, `odd_start_ones` (private) | seams |
| Even/odd quotients | `block_even_div`, `block_odd_div`, `block_even`, `block_odd` (private) | rows $h=2$, small, large |
| Padding lemma | `padded_block` (private), cap constant **11** | small and large codes (must become 19) |
| Ordinary cover | `eulerCube2_full_coverage_upper` ($L\ge8$), `eulerCube2_coverage_upper` ($L\ge5$) | non-type-A upper side |
| Hard word interior | `eulerCube2_hardWord_interior` | $v_{L,r}$ at $(n,h)=(2v,2)$ |
| Seam classification | `eulerCube2_hardWord_seam`, `eulerCube2_typeA_iff_seam` | type-A seam hit for $v_{L,2}$ |
| Type-A exclusion | `eulerCube2_typeA_exclusion` : $\neg$typeA L 2 ∨ $\neg$typeA L 3 | lower side at type-A widths |
| First occurrence | `eulerCube2_hardWord_first` | lower side |
| Lower bounds | `eulerCube2_coverage_lower` (all $L\ge5$, threshold $T_{M-18}-3$), `eulerCube2_coverage_lower_of_not_typeA` ($L\ge6$, $T_{M-10}-3$) | both sides of the iff |
| Small widths | `eulerCube2_coverage_exact_small` ($1\le L\le7$), `smallWidthThreshold`, `no_typeA_six_seven` | $L=5,6,7$ |
| Threshold sandwich | `eulerCube2_coverage_threshold` | current state |

`typeA L r` is `∃ n, n % 2 = 1 ∧ L - 1 ≤ n ∧ 2 * n / 2 ^ (n - (L - 1)) = 2 ^ r`. It is a $\Sigma^0_1$ statement as written but is decidable (§4.2).

## 3. The new piece: covering at type-A widths

### 3.1 Statement

**Proposition U_A (Paper proof).** Let $L\ge8$ with typeA L 2, $M=2^L$, $P=2^{L-4}$ (so $M=16P$, $M/2=8P$), $D=T_{M-18}-2$. Every word $v<M$ ends at some $J$ with $L\le J\le D$.

Margin lemma. If $n+19\le M$ then $T_n\le T_{M-19}=T_{M-18}-(M-18)\le D$. Also $(n,h)=(M-18,2)$ ends exactly at $D$.

### 3.2 Row table with every check

Notation: `int(n,h)` is an interior window ending at $T_n-h$ (needs $n\ge2$, $n\ge L+h$, code $\lfloor A_n/2^h\rfloor\bmod M$); `seam(n,s)` has $s$ digits in block $n$ and $L-s$ in block $n-1$, ends at $T_{n-1}+s$.

| Row | Range of $v$ | Hit | Code identity | Fit | Deadline |
|---|---|---|---|---|---|
| R1 small | $2v<L+2$ | `int(2i, g+2)`, $g=\lfloor L/2\rfloor-1$, $i=(v+1)2^g-1$ | `block_even_div`: $\lfloor i/2^g\rfloor=v$ | $L+g+2\le2i$ | $2i+19\le M$ (see below) |
| R2 large | $t=M-1-v$, $2t+1<L+2$ | `int(2i+1, g+2)`, $i=(t+1)2^g-1$ | `block_odd_div`: $-t-1\equiv v$ | same | $2i+1+19\le M$ |
| R3 low regular | $L+2\le2v$, $v+9\le M/2$ | `int(2v, 2)` | $\lfloor 2\cdot2v/4\rfloor=v$ | $2v\ge L+2$ | $n=2v\le M-18$; $n\le M-20$ (margin) or $n=M-18$ with $h=2$ |
| R4 up regular | $v\ge M/2+9$, $2t+1\ge L+2$ | `int(2t+1, 2)` | $-t-1\equiv v-M$ | $n\ge L+2$ | $t\le M/2-10$, $n\le M-19$ |
| R5a even $d$ | $v=M/2+d$, $d\in\{-8,-6,\dots,8\}$ | `int(v, 1)` | $v$ even $\Rightarrow\lfloor2v/2\rfloor=v$, $v<M$ | $v\ge M/2-8\ge L+1$ | $n\le M/2+8$, $n+19\le M$ |
| R5b $d\equiv1\ (4)$ | $d\in\{-7,-3,1,5\}$ | `int(n, 0)`, $n=(M-1-v)/2=M/4-(d+1)/2$ | $-(2n+1)=v-M$ | $n\ge M/4-3\ge L$ | $n\le M/4+3$ |
| R5c $d=-5$ | $v_{L,2}=M/2-5$ | `seam(n, L-1)`, $n$ = type-A witness | `eulerCube2_typeA_iff_seam` | built in | $n\le2L-2$ (below) |
| R5d $d=-1$ | $0\,1^{L-1}$ | `seam(2L+1, L-1)` | last bit of even block $2L$ is $0$; $2n+1=4L+3\le2^{L+2}$ | $s=L-1\le n$ | $n+19\le M$ |
| R5e $d=3$ | $1\,0^{L-3}\,1\,1$ | `seam(P+1, 2)` | block $P$ ends $1\,0^{L-3}$ ($A_P=2P=2^{L-3}$); block $P+1$ starts $11$ | $P\ge L-2$ | $P+1+19\le M$ |
| R5f $d=7$ | $1\,0^{L-4}\,1\,1\,1$ | `seam(Q+1, 3)`, $Q=P/2=2^{L-5}$ | block $Q$ ends $1\,0^{L-4}$ ($A_Q=2Q=2^{L-4}$); block $Q+1$ starts $111$ | $Q\ge L-3$ | $Q+1+19\le M$ |

The cases partition $[0,M)$: small $v\le\lfloor(L+1)/2\rfloor<M/2-8$; large $v\ge M-1-\lfloor L/2\rfloor>M/2+8$; R3 and R4 cover $v\le M/2-9$ and $v\ge M/2+9$ outside the extremes; the central window $v\in[M/2-8,M/2+8]$ has 17 words: 9 even, 4 with $d\equiv1\pmod 4$, and the four words $d\in\{-5,-1,3,7\}$ with $v\equiv3\pmod4$.

#### Item-by-item audit of the lead

1. **Regular ranges.** Lower: $n=2v\le M-18$ with $h=2$, so $T_n-2\le D$. Upper: $n=2(M-1-v)+1\le M-19$. Both confirmed. The hard word $v_{L,3}=M/2-9$ is the *only* word ending exactly at $D$ (replay: attained once for every tested $L$).
2. **Small and large rows against the deadline $M-19$.** With the Lean choice $g=\lfloor L/2\rfloor-1$, the largest block used is $n\le2(\lfloor L/2\rfloor+2)2^{g}$, and $n+19\le M$ holds for every $L\ge8$ (replayed for $8\le L\le40$ at both extreme codes; the row is monotone in $t$). With the Phase 47 minimal $g$ ($2^{g+1}\ge L+g+4$) the maxima are $\tau2^{g+1}-2$ and $\sigma2^{g+1}-1$ and are also $\le M-19$ for $8\le L\le60$ (L=8: 78, 79; L=14: 254, 255). **The majorant $4(L+4)(2L+3)<M-19$ is not sharp at 16: it holds exactly for $L\ge11$** (checked for $L<80$, and for larger $L$ by monotonicity of the ratio; fails at $L=10$: $1288>1005$). A sharper majorant, $2(L+3)(L+1)+19\le2^L$, holds exactly for $L\ge8$ (checked for $L<80$, and for larger $L$ by monotonicity of the ratio), so no finite exception remains in $L\ge8$.
3. **Even $d$.** $M/2=8P$ is even, so $v=M/2+d$ is even; $\lfloor A_v/2\rfloor=v$; $v<M$; $v\ge M/2-8\ge L+1$ for $L\ge6$; $T_v-1\le D$ for $L\ge6$.
4. **$d\equiv1\pmod4$.** $n=M/4-(1+d)/2$ with $(1+d)/2\in\{-3,-1,1,3\}$ odd and $M/4$ even for $L\ge3$, so **$n$ is odd** (the parity question answered). $A_n=-(2n+1)=v-M\equiv v$. Blocks $4P+3,4P+1,4P-1,4P-3$ are all $\ge L$ and $\le M-19$.
5. **$d\in\{-5,-1,3\}$.** $-5$: from the hypothesis (type A $\Rightarrow$ seam at $s=L-1$ of block $n$, word $=$ `hardWord L 2` $=M/2-5$). The witness satisfies $n\le2L-2$ (proof: put $a=n-(L-1)$; $2n/2^a=4$ gives $2^{a+2}\le2n$; if $a\ge L$ then $4a\le2^a$ forces $2^{a+2}\ge16a>2(a+L-1)$, contradiction), so the seam ends at $T_{n-1}+L-1\le T_n$ and $n+19\le M$. Replayed witnesses: $n=9,17,19,33,35,37,39$ for $L=8,15,17,30,32,34,36$, i.e. $n=L+1$ to $L+3$. $-1$: block $2L$ even, last bit $0$; block $2L+1$ odd with $2(2L+1)+1=4L+3\le2^{L+2}=2^{n-(L-1)}$, so it starts with $L-1$ ones; word $0\,1^{L-1}=M/2-1$. $3$: $P=2^{L-4}$ even, block $P$ ends in $1\,0^{L-3}$, block $P+1$ odd with $2(P+1)+1\le2^{P-1}$ (needs $P\ge8$, true), starts $11$; word $1\,0^{L-3}\,11=M/2+3$.
6. **$d=7$ (new seam).** $Q=2^{L-5}$ is even, block $Q$ has $A_Q=2Q=2^{L-4}$, whose $L-3$ low bits are $1\,0^{L-4}$ (needs $Q\ge L-3$, true for $L\ge7$). Block $Q+1$ is odd and starts with $111$ iff $2(Q+1)+1\le2^{Q-2}$, which holds **exactly for $L\ge8$** (replay: false at $L=6,7$, true $L=8,\dots,13$; $L=8$: $19\le64$). The word is $1\,0^{L-4}\,111=M/2+7$ (replay checks the bit string for $8\le L\le40$). End $T_Q+3\le T_{Q+1}$, $Q+1+19\le M$. No interior route exists inside the deadline: even $n=2v=M+14$; odd $h=2$ gives $n=M-15>M-18$; $h\le1$ is excluded by $v\equiv3\pmod4$.

### 3.3 Repairs relative to the lead

1. The central window must be $d\in[-8,8]$ (17 words), not the Phase 47 window $[-5,4]$. The regular ranges cut at $v\le M/2-9$ and $v\ge M/2+9$ (Phase 47: $\pm5$).
2. Words $d=-7$ and $d=5$ must use the $h=0$ odd block $n=M/4\pm3$ (the Phase 47 $h=2$ routes end at $M-14$ and $M-11$, beyond $M-18$).
3. $d=7$ needs a new seam; it first works at $L=8$ (not before).
4. The type-A seam gives $d=-5$; the lead's bound $T_{n-1}+L-1\le D$ is proved with $n\le2L-2$.
5. "Type-A $L\ge16$" is unnecessarily restrictive. Type A for $r=2$ is empty for $L=5,6,7$ and every row above works from $L=8$, so U_A holds for **all** type-A $L\ge8$ including $L=8$ and $L=15$.

None of these changes the theorem; they change the row table and the threshold in the uniform proof.

## 4. Assembling the classification

### 4.1 The theorem from Lean pieces

Let `thr L := if 6 ≤ L ∧ typeA L 2 then triNum (2^L-18) - 2 else triNum (2^L-10) - 2`.

* $L=5,6,7$: `eulerCube2_coverage_exact_small` with `smallWidthThreshold 5 = triNum 22 - 2 = 251`, $1483$, $7019$ (all three widths are non-type-A: `typeA 5 2` fails because $n=5$ gives $10/2^{1}=5$ and $n\ge7$ gives $\le1$; `no_typeA_six_seven`).
* $L\ge6$, $\neg$typeA L 2: `eulerCube2_coverage_lower_of_not_typeA` (with `coverage_mono`) and `eulerCube2_coverage_upper`.
* $L\ge8$, typeA L 2: forward direction `eulerCube2_coverage_threshold.1` ($\ge T_{M-18}-2$); backward direction Prop. U_A with `coverage_mono`.

### 4.2 Decidability of type A

`typeA L 2` is equivalent to the bounded statement $\exists\,n\le2L-2$ ($n$ odd, $L-1\le n$, $\lfloor2n/2^{n-(L-1)}\rfloor=4$): the same inequality as in R5c, plus $n\ge L-1$ small cases. Equivalent number-theoretic form: $L=n-\ell_n+4$ for an odd $n$ with $\ell_n=$ bit length of $2n$ and top bits `100` (replayed). For $5\le L\le40$ the type-A widths are exactly **8, 15, 17, 30, 32, 34, 36** (unique witness each), and $r=3$ holds for $L=16,31,33$ (never together with $r=2$, as `typeA_exclusion` says).

### 4.3 Missing words

For $L\ge6$ not type A, the word at `thr L - 1` is `hardWord L 2`$=M/2-5$ by `eulerCube2_hardWord_first` (all occurrences end $\ge T_{2\,\mathrm{hardWord}}-2=T_{M-10}-2$). For type-A $L\ge8$, typeA L 3 fails, so `hardWord L 3`$=M/2-9$ has all occurrences ending $\ge T_{M-18}-2$ by the same lemma. For $L=5$ the word is $11$ (`01011`, $=$ `smallWidthLast 5`), first ending at $T_{22}-2=251$ (read from block $22$ at offset $h=2$, $\lfloor44/4\rfloor=11$). Note that for $L=5$ the lemma `coverage_lower_five` ($T_{14}-3$, $\mathrm{thr}$-independent weak bound) is weaker than the exact fact; `eulerCube2_coverage_exact_small` already gives the exact one.

## 5. Small widths $5\le L\le15$

| $L$ | typeA L 2 | $\mathrm{thr}(L)=N_{\min}(L)$ | Missing word at $N_{\min}-1$ | Source in Lean |
|---|---|---|---|---|
| 5 | no | $T_{22}-2=251$ | $11$ | `exact_small` (list `smallCoverEnds 5`) |
| 6 | no | $T_{54}-2=1483$ | $27$ | `exact_small` |
| 7 | no | $T_{118}-2=7019$ | $59$ | `exact_small` |
| 8 | **yes** ($n=9$) | $T_{238}-2=28439$ | $119$ | **new U_A** |
| 9 | no | $126251$ | $251$ | `full_coverage_upper` |
| 10 | no | $514603$ | $507$ | `full_coverage_upper` |
| 11 | no | $2077739$ | $1019$ | `full_coverage_upper` |
| 12 | no | $8349739$ | $2043$ | `full_coverage_upper` |
| 13 | no | $33476651$ | $4091$ | `full_coverage_upper` |
| 14 | no | $134062123$ | $8187$ | `full_coverage_upper` |
| 15 | **yes** ($n=17$) | $T_{32750}-2=536297623$ | $16375$ | **new U_A** |

(Values from the exact structured scan; $T_{M-18}-2$ at $L=8,15$ is $28439,\ 536297623$ and the wrong ordinary formula would give $30379,\ 536559659$.)

**Witness strategy for Wave 2.** No `decide`/`interval_cases` blowup is needed for $8\le L<16$: Prop. U_A and `eulerCube2_full_coverage_upper` are uniform in $L\ge8$ and use only a constant number of symbolic rows (the `witness` function in the replay script is the exact per-code strategy: row, block $n$, offset $h$ or seam length $s$). The finite certificates are only $L=5,6,7$, and these are already kernel-verified via `smallCoverEnds` (224 witnesses). The replay re-checks those three Lean lists against exact block integers: every listed end is $\ge L$, $\le T_n-2$, produces the right code, and the maximum is attained once ($251,1483,7019$).

## 6. Exact values and missing words (Finite certificate)

First-occurrence engine: blocks $n\le L+1$ are scanned from explicit digits; each block $n\ge L+2$ contributes interior ends $T_n-h$ (code $\lfloor A_n/2^h\rfloor\bmod M$, constant tail collapsed to its earliest end) and seam ends $T_{n-1}+s$, $1\le s\le L-1$. Check independent of the window engine (using digits from the kernel-proved block formula): for $L\le11$ the first-occurrence array equals that of a brute-force scan of the explicit digit string of length $\mathrm{thr}(L)$ (up to $2{,}077{,}739$ digits). (A fully bracket-only scan from the alternating series without the block formula was subsequently run in Review R-A out to $\sim 34{,}035{,}374$ digits, confirming $N_{\min}(L)$ and `exactHardWord L` for every $5\le L\le 13$, including type-A $L=8$.)

| $L$ | typeA | $N_{\min}(L)$ | missing word at $N_{\min}-1$ | binary |
|---|---|---|---|---|
| 5 | no | 251 | 11 | 01011 |
| 6 | no | 1483 | 27 | 011011 |
| 7 | no | 7019 | 59 | 0111011 |
| 8 | yes | 28439 | 119 | 01110111 |
| 9 | no | 126251 | 251 | 011111011 |
| 10 | no | 514603 | 507 | 0111111011 |
| 11 | no | 2077739 | 1019 | 01111111011 |
| 12 | no | 8349739 | 2043 | 011111111011 |
| 13 | no | 33476651 | 4091 | 0111111111011 |
| 14 | no | 134062123 | 8187 | 01111111111011 |
| 15 | yes | 536297623 | 16375 | 011111111110111 |
| 16 | no | 2146861099 | 32763 | 0111111111111011 |
| 17 | yes | 8587640983 | 65527 | 01111111111110111 |
| 18 | no | 34357248043 | 131067 | 011111111111111011 |

In every row exactly one word has its first occurrence at $N_{\min}$, so exactly one word is missing at $N_{\min}-1$; it equals $M/2-9$ at type-A rows and $M/2-5$ otherwise. For type-A rows the word $M/2-5$ occurs earlier by its seam (ends 43, 150, 187 for $L=8,15,17$). For ordinary rows $M/2-9$ occurs by $T_{M-18}-2$. For $L\ge19$ the missing-word statement rests on the Lean lemmas (`hardWord_first`) and U_A; the replay checks the formulas (interior hit of $M/2-9$ at $(M-18,2)$, of $M/2-5$ at $(M-10,2)$) for $8\le L\le40$.

**Controls.** $L=10$: $\mathrm{thr}=514603=T_{1014}-2$, word $507=0111111011$ read at $(n,h)=(1014,2)$, first occurrence confirmed by the scan. Type A: $L=8$ ($n=9$, seam end $T_8+7=43$), $L=15$ ($n=17$, end $T_{16}+14=150$), $L=17$ ($n=19$, end $T_{18}+16=187$); the ordinary formula strictly overshoots each (checked).

## 7. Replay summary (Finite certificate)

`python scripts/phase48_a_euler_exact_sonnet.py` and `python -O` give identical output (1082 checks, about 15–25 s, host-dependent). The script uses integers only, `//` and `%` for division, no floats and no `assert` statements. Sections:

1. Jacobi coefficients through $q^{600}$; digits $1..3000$ against exact brackets.
2. typeA for $5\le L\le40$ (search saturates at $8L+40$ and at $60L+400$; witness unique and $\le2L-2$; exclusivity of $r=2,3$).
3. Row inequalities for $8\le L\le40$ (parities, interior fit, deadline margins, seam inequalities, seam bit strings).
4. Sharp thresholds: $d=7$ seam first valid at $L=8$; $4(L+4)(2L+3)<M-19$ iff $L\ge11$; $2(L+3)(L+1)+19\le2^L$ iff $L\ge8$.
5. The three Lean `smallCoverEnds` lists replayed.
6. Formulaic witness tables: *every* code for $8\le L\le18$ and a deterministic dense sample (small, large, central $\pm80$, 4096 spread codes) for $19\le L\le30$. Mode O (ordinary deadline $T_{M-10}-2$, Phase 47 table) validates for every width; mode A (type-A deadline $T_{M-18}-2$) validates for all words at type-A widths ($8,15,17,30$) with the end $D$ attained once, and at non-type-A widths fails **exactly** at $M/2-5$ (the word whose hit needs $T_{M-10}-2$).
7. Exact first-occurrence engine for $5\le L\le16$ plus $L=17,18$ against the classification, missing word, uniqueness, and (for $L\le11$) brute-force digit scans.
8. Controls ($L=10$; $L=8,15,17$).

## 8. Lean blueprint for Wave 2 (uncompiled outline)

All new declarations go in `EulerCubeCoverage.lean` (the helpers are `private`). Existing names are as in §2.

### 8.1 Patch to `padded_block`

Change the second conjunct from `2 * i + 1 + 11 ≤ 2 ^ L` to `2 * i + 1 + 19 ≤ 2 ^ L` (and re-prove `hcap`). The existing `hcap : 2*((t+1)*P)+12 ≤ (2*P)*(2*P)` came from $(2P)(t+2)\le(2P)(2P)$, which gives only a slack of $2P\ge16$ and fails at $P=8$ for $+20$. Use instead: $t\le\lfloor L/2\rfloor+1\Rightarrow t+1\le a+2\le P$ (from `four_mul_le_pow` with $a=\lfloor L/2\rfloor\ge4$, i.e. $2P=2^a\ge4a$), so $2(t+1)P+20\le2P^2+20\le4P^2$ since $P\ge8$; `nlinarith [hP8, htP]`. To avoid breaking the existing proof, add `padded_block'` with the 19 version (keep the old).

```lean
private theorem padded_block' {L t : ℕ} (hL : 8 ≤ L) (ht : 2 * t ≤ L + 1) :
    let g := L / 2 - 1
    let i := (t + 1) * 2 ^ g - 1
    L + (g + 2) ≤ 2 * i ∧ 2 * i + 1 + 19 ≤ 2 ^ L ∧ (i : ℤ) / 2 ^ g = t
```

### 8.2 Seam lemmas

```lean
/-- `n ≥ 7` odd block start: for `d = 7`. `Q = 2 ^ (L - 5)`. -/
private theorem seam_plus_seven (L : ℕ) (hL : 8 ≤ L) :
    wordCode (eulerCubeSum 2) (triNum (2 ^ (L - 5)) + 3) L = 2 ^ (L - 1) + 7
```

Outline (mirror of the `d = 3` branch in `eulerCube2_full_coverage_upper`; set `k := L - 4`, `P := 2^k`, `Q := 2^(k-1)`, `hQ : P = 2 * Q`):

1. `hlo := block_end_window Q (L - 3) (by omega) hQL` with `hQL : L - 3 ≤ Q` (at $L=8$ this is $5\le8$; `four_mul_le_pow` needs $a\ge4$ so for $L=8$ use `decide`/`norm_num`, for $L\ge9$ use `four_mul_le_pow (a := L-5)`); `rw [block_even hQeven]`; `2 * Q % 2^(L-3) = 2 * Q` via `Int.emod_eq_of_lt` since $2Q=P<2P=2^{L-3}$.
2. `hpow : 2 * (Q + 1) + 1 ≤ 2 ^ (Q + 1 - 3)`: from `four_mul_le_pow (a := Q - 2)` ($Q\ge8\Rightarrow Q-2\ge6\ge4$), $4(Q-2)\le2^{Q-2}$ and $2Q+3\le4Q-8$ for $Q\ge6$.
3. `hhi := odd_start_ones (n := Q + 1) (s := 3) (by omega) (by omega) hodd hpow`, then `rw [Nat.add_sub_cancel] at hhi` (as in the `d=3` branch).
4. `have he := floor_window_split (eulerCubeSum 2) (triNum Q) (L - 3) 3`; rewrite with `hlo, hhi` and `Nat.sub_add_cancel`; final arithmetic `2^3 * (2*Q) + (2^3 - 1) = 2^(L-1) + 7` by `omega` after `hp : (2:ℤ)^(L-4) = P`.
5. End position: `tri_step Q`, `triNum Q + 3 ≤ triNum (Q+1)` (needs $Q+1\ge3$).

For $d=-5$ use `eulerCube2_typeA_iff_seam L 2 (by omega) (Or.inl rfl)` directly, together with the new lemma

```lean
private theorem typeA_witness_small {L n : ℕ} (hL : 8 ≤ L) (ho : n % 2 = 1) (hn : L - 1 ≤ n)
    (hq : 2 * n / 2 ^ (n - (L - 1)) = 4) : n ≤ 2 * L - 2
```

Proof: `a := n - (L-1)`; `Nat.le_div_iff_mul_le` gives `4 * 2^a ≤ 2*n`; by_contra gives $a\ge L\ge8$; `four_mul_le_pow (a := a)` gives $4a\le2^a$; `omega`.

To get the seam *end* rather than just existence, avoid `typeA_iff_seam` (it hides $n$) and instead take `⟨n, ho, hn, hq⟩ := hA`, set `s := L - 1`, `J := triNum (n-1) + (L-1)`, and use `(eulerCube2_hardWord_seam L 2 n (L-1) hL (Or.inl rfl) (by omega) hn (by omega) hJ).mpr ⟨ho, rfl, hq⟩`, with `hJ : L ≤ triNum (n-1) + (L-1)` from `tri_ge (n-1)` as in `typeA_iff_seam`.

### 8.3 The new upper bound

```lean
theorem eulerCube2_full_coverage_upper_typeA (L : ℕ) (hL : 8 ≤ L) (hA : typeA L 2) :
    CoversAllWords (triNum (2 ^ L - 18) - 2) L
```

Copy the skeleton of `eulerCube2_full_coverage_upper` with:

* `hMargin : ∀ {n}, n + 19 ≤ M → triNum n ≤ triNum (M - 18) - 2` (use `tri_step (M - 19)` and `triNum_strictMono.monotone`);
* `interior` with `hcap : n + 19 ≤ M ∨ n = M - 18 ∧ h = 2`;
* branch order and cut points: `hvsmall`, `hvlarge` (use `padded_block'`), `hvlow : v + 9 ≤ 8 * P` (`interior (2 * v) 2`, cap by `omega`: either $2v+19\le M$ or $v+9=8P$), `hvhigh : 8 * P + 9 ≤ v` (`interior (2 * t + 1) 2`, cap `Or.inl`), `hveven` (`interior v 1`), then
  `hcases : v = 8P-7 ∨ v = 8P-3 ∨ v = 8P+1 ∨ v = 8P+5 ∨ v = 8P-5 ∨ v = 8P-1 ∨ v = 8P+3 ∨ v = 8P+7` by `omega`;
* odd $h=0$ cases `interior (4P+3) 0`, `(4P+1) 0`, `(4P-1) 0`, `(4P-3) 0`, each `rw [block_odd (by omega), pow_zero, Int.ediv_one, show -(2*(↑n)+1) = v - 2^L by omega, modulus_value_sub hv]`;
* seam cases for $8P-1$ and $8P+3$ unchanged except `hMargin` calls (now need $2L+1+19\le M$, $P+1+19\le M$; `omega` with `hP : 4 * k ≤ P`, `hM : M = 16 * P`);
* $8P-5$ from `hA` and `typeA_witness_small`; $8P+7$ from `seam_plus_seven`.

### 8.4 The exact theorem

```lean
open Classical in
noncomputable def eulerCubeExactThreshold (L : ℕ) : ℕ :=
  if 6 ≤ L ∧ typeA L 2 then triNum (2 ^ L - 18) - 2 else triNum (2 ^ L - 10) - 2

theorem eulerCube2_coverage_exact (N L : ℕ) (hL : 5 ≤ L) :
    CoversAllWords N L ↔ eulerCubeExactThreshold L ≤ N := by
  classical
  unfold eulerCubeExactThreshold
  split_ifs with h
  · refine ⟨fun hc => (eulerCube2_coverage_threshold N L hL).1 hc, fun hN => coverage_mono hN ?_⟩
    -- 8 ≤ L: from h.1 : 6 ≤ L and h.2 : typeA L 2, since no_typeA_six_seven rules out L = 6, 7
    exact eulerCube2_full_coverage_upper_typeA L hL8 h.2
  · constructor
    · intro hc
      by_contra hN; push_neg at hN
      by_cases h6 : 6 ≤ L
      · exact eulerCube2_coverage_lower_of_not_typeA L h6 (fun hA => h ⟨h6, hA⟩)
          (coverage_mono (by omega) hc)
      · -- L = 5: use eulerCube2_coverage_exact_small
        obtain rfl : L = 5 := by omega
        have := (eulerCube2_coverage_exact_small N 5 (by omega) (by omega)).1 hc
        exact absurd this (by simpa [smallWidthThreshold] using hN)
    · exact fun hN => coverage_mono hN (eulerCube2_coverage_upper L hL)
```

The outline is uncompiled. The two side conditions are routine: `hL8 : 8 ≤ L` follows from `h.1`, `h.2` and `no_typeA_six_seven`; at $L=5$ the equality `smallWidthThreshold 5 = triNum (2^5-10) - 2` holds by `rfl`.

Optional decidable form (so `exactThreshold` can be computable and `decide` can evaluate it at concrete $L$):

```lean
theorem typeA_two_iff_bounded (L : ℕ) (hL : 8 ≤ L) :
    typeA L 2 ↔ ∃ n ≤ 2 * L - 2, n % 2 = 1 ∧ L - 1 ≤ n ∧ 2 * n / 2 ^ (n - (L - 1)) = 4
```

(proved with `typeA_witness_small`; for $L<8$ use `no_typeA_six_seven` and the finite check at $L=5$.) Concrete instances: `typeA 8 2` by `⟨9, by decide, by decide, by decide⟩`, `typeA 15 2` by $n=17$, `typeA 17 2` by $n=19$.

### 8.5 Optional corollaries

```lean
theorem eulerCube2_exact_missing (L : ℕ) (hL : 5 ≤ L) :
    ¬ ∃ J, L ≤ J ∧ J + 1 ≤ eulerCubeExactThreshold L ∧
      wordCode (eulerCubeSum 2) J L = (if 6 ≤ L ∧ typeA L 2 then hardWord L 3 else hardWord L 2)
```

from `eulerCube2_hardWord_first` ($r=3$ needs `typeA_exclusion`; $r=2$ needs the non-type-A hypothesis; $L=5$ by `very_small_omit_verified`). And, using monotonicity $\mathrm{thr}(L)<\mathrm{thr}(L+1)$ ($T_{M-10}<T_{2M-18}$ for $M\ge32$), the exact value $U(N)=\max\{L\ge5:\mathrm{thr}(L)\le N\}$ for $N\ge251$ (a **Paper proof** remark; it tightens the existing sandwich, which bounds $U$ only between $\lfloor\log_2(m+10)\rfloor$ and $\lfloor\log_2(m+18)\rfloor$).

### 8.6 Readiness

| Component | Size estimate | Risk |
|---|---|---|
| `padded_block'` | ~40 lines (clone of existing, new `hcap`) | low |
| `seam_plus_seven` | ~35 lines (clone of $d=3$ branch) | low; $L=8$ boundary for `four_mul_le_pow` |
| `typeA_witness_small` | ~15 lines | low |
| `eulerCube2_full_coverage_upper_typeA` | ~130 lines (clone of 125-line existing proof with 4 extra branches) | low-medium; the `omega` margin side conditions |
| `eulerCube2_coverage_exact`, def | ~25 lines | low |

**Ready for a Codex Lean agent.** No new analytic input and no heavy `decide`. The theorem index and portal need the usual regeneration steps after the build (`lake build`, `NORMALITY_UPDATE_THEOREM_INDEX=1 lake env lean scripts/readme_theorems.lean`) on Hail.

## 9. Proposed registry wording (not applied)

GF-442 currently states exact equality only outside type-A widths and a two-sided sandwich otherwise. After Wave 2 it can state: "For every $L\ge5$ and $N$, every binary word of length $L$ occurs in the first $N$ digits iff $N\ge T_{2^L-18}-2$ when $L\ge6$ and a type-A seam exists, and iff $N\ge T_{2^L-10}-2$ otherwise." Until the Lean proof of U_A is built, the type-A upper bound is a **Paper proof** with a finite certificate, so the entry should read "Lean-supported paper proof" for that clause (not Kernel-verified). The type-A density statements (1/8, 1/5) are unchanged Paper proofs from Phase 47.

## 10. Caveats

* Single-model derivation; cross-model review is not independent human peer review.
* The sampled witness checks for $19\le L\le30$ are not exhaustive; the uniform proof U_A covers all $L\ge8$.
* Exact $N_{\min}(L)$ is computed for $L\le18$ only; larger widths rest on Lean lemmas plus U_A.
* Type-A membership beyond $L=40$ is not tabulated here; the closed criterion (§4.2) determines it for every $L$.

## 11. Status after Wave 2 (2026-12-04 addendum)

Superseding the Wave 1 labels in §0 (rows 3–4) and §9: Wave 2 (`W2-A-Lean`, Sol) formalized the complete exact classification in `NormalityChecker/EulerCubeCoverage.lean` and verified it on Hail (`lake build` zero warnings, `lake env leanchecker` exit 0, standard axioms `[propext, Classical.choice, Quot.sound]` only), and Review `R-A` (`r-a-review-euler-opus.md`, Opus) independently verified all 9 new public declarations (`eulerCube2_coverage_upper_of_typeA`, `no_typeA_five_to_seven` [replacing the private `no_typeA_six_seven` and covering $L=5$ in the kernel], `exactCoverageTypeADecidable`, `exactCoverageThreshold`, `exactHardWord`, `eulerCube2_exact_missing_word`, `eulerCube2_coverage_exact`, `eulerCube2_coverage_exact_iff_wordAt`, and `eulerCube2_exact_controls`). Consequently, the exact binary word-coverage classification for all $L\ge 5$ is now **Kernel-verified** for `eulerCubeSum 2`, and a **Lean-supported paper proof** for $E_2^3$ via Jacobi's cube identity (**External input**). Cross-provider AI review is not independent human peer review.
