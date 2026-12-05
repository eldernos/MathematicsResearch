# Growing-word coverage of Euler's cube: U(N) is within 1/2 of (1/2) log₂ N

Phase 47, Wave 1, Lane C (Claude Sonnet 5.5). Evidence labels follow `docs/research-objectives.md`. Cross-model review is not independent human peer review. No registry, benchmark or README file is edited by this lane.

## 0. Summary

Let $P=E_2=\prod_{n\ge1}(1-2^{-n})$ and $T_n=n(n+1)/2$. By Jacobi's identity (**External input**, [DLMF 20.5](https://dlmf.nist.gov/20.5)),

```math
P^3=\sum_{n\ge0}(-1)^n(2n+1)\,2^{-T_n}.
```

Let $d_1d_2\ldots$ be the binary digits of $P^3$ and let $U(N)$ be the largest $L\ge0$ such that every binary word of length $L$ occurs inside $d_1\cdots d_N$. Write $N_{\min}(L)$ for the least $N$ with $U(N)\ge L$. The answer to the brief's question is **yes, the error is $O(1)$, with asymptotic oscillation limits $\pm 1/2$** ($\limsup(U(N)-\tfrac12\log_2 N)=1/2$, $\liminf(U(N)-\tfrac12\log_2 N)=-1/2$, and $-\tfrac12 < U(N)-\tfrac12\log_2 N < \tfrac12 + 18/\sqrt{N}$ for all $N\ge 251$), with no $\log\log N$ term.

| Result | Statement | Label |
|---|---|---|
| Theorem 1 | Block $n\ge2$ of the digit string is the $n$-bit two's complement of $A_n$ ($A_n=2n$, $n$ even; $-(2n+1)$, $n$ odd) | Paper proof (Jacobi as External input) + Finite certificate to $2^{21}$ digits |
| Theorem 2 | For $L\ge5$: $T_{2^L-18}-2\le N_{\min}(L)\le T_{2^L-10}-2$, with equality on the right unless $L$ is *seam-exceptional* (L = 8, 15, 17, 30, 32, …) | Paper proof ($L\ge16$ lower side, $L\ge8$ upper side) + Finite certificate ($5\le L\le18$) |
| Corollary 3 | For $N\ge251$, with $m=\max\{n:T_n\le N+2\}$: $\lfloor\log_2(m+10)\rfloor\le U(N)\le\lfloor\log_2(m+18)\rfloor$. Hence $-\tfrac12<U(N)-\tfrac12\log_2N\le\tfrac12+18N^{-1/2}$; $U(N)$ is the nearest integer to $\tfrac12\log_2 N$ outside windows of relative width $O(N^{-1/2})$ | Paper proof |
| Proposition 6 | The brief's capacity route (prefix `10`, seam-free suffix `101`/`110`) also gives $U\le\log_2 M+O(1)$, with weaker constant | Paper proof |
| §8 | Radix $b$ and phase/stride versions | Upper bounds Paper proof (sketch); lower bounds and constants Finite certificate / measurement only |

Exact table (all values **Finite certificate**: independent digits for $L\le11$, block formula plus explicit seams for $L\le18$):

| $L$ | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| $N_{\min}(L)$ | 6 | 8 | 24 | 43 | 251 | 1483 | 7019 | 28439 | 126251 | 514603 | 2077739 |

| $L$ | 12 | 13 | 14 | 15 | 16 | 17 | 18 |
|---|---|---|---|---|---|---|---|
| $N_{\min}(L)$ | 8349739 | 33476651 | 134062123 | 536297623 | 2146861099 | 8587640983 | 34357248043 |

For $L\in\{5,6,7,9,\ldots,14,16,18\}$ this equals $T_{2^L-10}-2=(2^L-10)(2^L-9)/2-2$. The three exceptions in range are $L=8,15,17$, where $N_{\min}(L)=T_{2^L-18}-2$ (28439, 536297623, 8587640983). $U(2^k)$ for $k=3,\dots,22$ is $2,2,3,4,4,5,5,5,6,6,7,7,8,8,9,9,10,10,11,11$, and $U(2^{39})=U(2^{40})=20$: $U(2^{2L-1})=L$ for $L\ge3$ and $U(2^{2L})=L$ for $L\ge5$.

The hardest word outside the type-A seam-exceptional widths is $w_{L,2}=0\,1^{L-4}\,0\,1\,1$ (code $2^{L-1}-5$). For non-type-A widths $L\ge5$ it first occurs where block $n=2^L-10$ is read with offset $h=2$, at the end position $T_{2^L-10}-2$.

## 1. Conventions

Digits are indexed from 1. A word of length $L$ *ends at* $J$ ($L\le J$) if $d_{J-L+1}\cdots d_J$ equals it; its code is $\lfloor2^JP^3\rfloor\bmod2^L$. Block $n$ is the set of positions $T_{n-1}<J\le T_n$ (length $n$). Put $h=T_n-J$. A window ending at $J$ is **interior** if it lies in one block, i.e. $0\le h\le n-L$, and a **seam window** otherwise (it contains the boundary after $T_{n-1}$; write $s=J-T_{n-1}\in[1,L-1]$ for the number of digits in block $n$). Let $\ell_n=$ bit length of $2n$, i.e. $\lfloor\log_2n\rfloor+2$.

## 2. Exact block digits

**Theorem 1 (Paper proof).** Let $n\ge2$ and $0\le h\le n-L$. Then the code of the window ending at $J=T_n-h$ is exactly

```math
\lfloor A_n/2^h\rfloor \bmod 2^L,\qquad A_n=\begin{cases}2n&n\text{ even},\\-(2n+1)&n\text{ odd}.\end{cases}
```

Consequently, block $n\ge2$ is the $n$-bit two's complement representation of $A_n$, $d_1=0$, and for $n\ge3$

```math
\text{block }n=\begin{cases}0^{\,n-\ell_n}\,\mathrm{bin}(2n)&n\text{ even},\\ 1^{\,n-\ell_n}\,\overline{\mathrm{bin}(2n)}&n\text{ odd},\end{cases}
```

where the bar is bitwise complement (so it starts with `0`). The first digits are `0000011000101010011001110001…`.

*Proof.* Multiply the series by $2^J$ and split at $n$:

```math
2^JP^3=I+(-1)^n(2n+1)2^{-h}+2^{-h}R_n,\qquad R_n=\sum_{m>n}(-1)^m(2m+1)2^{-(T_m-T_n)}.
```

$I=\sum_{m<n}(-1)^m(2m+1)2^{T_n-T_m-h}$ is an integer. Since $T_n-T_m\ge n$ for $m<n$ and $h\le n-L$, $2^L\mid I$. The terms of $R_n$ alternate, start with sign $(-1)^{n+1}$, and decrease in absolute value for $n\ge1$ (ratio $\frac{2m+3}{2m+1}2^{-(m+1)}<1$ for $m\ge1$), so $0<|R_n|<(2n+3)2^{-(n+1)}<1$ for $n\ge2$.

*$n$ even.* The quantity is $(2n+1)/2^h-\delta$ with $0<\delta<2^{-h}$. For $h\ge1$ the odd numerator $2n+1$ makes the fractional part of $(2n+1)/2^h$ at least $2^{-h}>\delta$, so the floor is $\lfloor(2n+1)/2^h\rfloor=\lfloor2n/2^h\rfloor$. For $h=0$ the floor is $2n$.

*$n$ odd.* The quantity is $-(2n+1)/2^h+\delta$. For $h\ge1$ the fractional part of $-(2n+1)/2^h$ is at most $1-2^{-h}$, so adding $\delta<2^{-h}$ does not cross an integer; for $h=0$ it is an integer plus $\delta<1$. In both cases the floor is $\lfloor-(2n+1)/2^h\rfloor$.

Finally $\lfloor\lfloor y\rfloor/2^L\rfloor$-type reduction is the statement that dropping $I$ changes the code by a multiple of $2^L$. Taking $L=1$ and $h=0,\ldots,n-1$ gives the digit-by-digit block description, and $2n<2^n$, $2n+1\le2^n$ for $n\ge3$ give the displayed run form. $\square$

**Finite certificate.** The script derives the digits independently from exact alternating partial-sum brackets ($S_K<P^3<S_{K+1}$, floors compared) and checks equality with the block string through $2^{21}$ digits, and in bases 3, 4, 10 through $2\cdot10^4$ digits (block formula with $A_n\bmod b^n$; for $b=2$ the single digit $d_1=0$ is exceptional because the tail bound fails at $n=1$). It also checks Jacobi's identity coefficient by coefficient through $q^{600}$.

**Negative control (carry omitted).** Replacing $A_n=2n$ by $2n+1$ for even $n$ makes the first wrong digit $d_3$ and 141 of the first $40000$ digits wrong.

## 3. Interior codes and seam structure

**Lemma 2 (Paper proof).** For $n\ge2$, $h\ge0$, $n\ge L+h$:

1. $h=0$: code $2n$ ($n$ even), $-(2n+1)$ ($n$ odd). $h=1$: code $n$ ($n$ even), $-(n+1)$ ($n$ odd). In particular $h=1$ gives only even codes, and an odd code arises at $h=0$ only from an odd block $n$, where $-(2n+1)\equiv1\pmod4$; so codes $\equiv3\pmod4$ need $h\ge2$ (or a seam).
2. Let $g\ge0$, $h=g+2$, $t\ge0$ and $t2^g\le i<(t+1)2^g$. Then $n=2i$ has code $t$, and $n=2i+1$ has code $-(1+t)\bmod2^L$.
3. (Prefix `10`.) If the code lies in $[2^{L-1},3\cdot2^{L-2})$ then $2^{h+L-2}\le n$ ($n$ even) or $2^{h+L-2}\le2n$ ($n$ odd).

*Proof.* (1) is Theorem 1. (2): for $n=2i$, $\lfloor2n/2^{g+2}\rfloor=\lfloor i/2^g\rfloor$. For $n=2i+1$, $\lceil(4i+3)/2^{g+2}\rceil=1+\lfloor(2i+1)/2^{g+1}\rfloor=1+\lfloor i/2^g\rfloor$. (3): for $n$ even the code $q\bmod2^L$ has leading bit 1 only if $q=\lfloor2n/2^h\rfloor\ge2^{L-1}$. For $n$ odd the code is $2^L-(c\bmod2^L)$ with $c=\lceil(2n+1)/2^h\rceil$, and a leading `10` needs $2^{L-2}<c\bmod2^L$, so $(2n+1)/2^h>2^{L-2}$, i.e. $2^{h+L-2}\le2n$. $\square$

**Lemma 3 (seams, Paper proof).** Let $n\ge7$.

1. Block $n$ begins with $0^{n-\ell_n}$ ($n$ even) or $1^{n-\ell_n}$ ($n$ odd), with $n-\ell_n\ge2$. The first $s$ digits are constant ($0$, resp. $1$) iff $2n<2^{n-s}$ (even) or $2n+1\le2^{n-s}$ (odd). This holds for all $s\le L-1$ once $n\ge L+\lceil\log_2(4L)\rceil$.
2. Block $n-1$ ends with `00` if $n-1$ is even, with `01` if $n-1$ is odd. Hence for $n\ge n_0(L)=L+\lceil\log_2(4L)\rceil$ a seam word with $s$ digits in block $n$ ends in $0^s$ ($n$ even) or $1^s$ ($n$ odd): its last two bits are `00` or `11`, except for $s=1$, where the last three bits are `010` ($n$ even) or `001` ($n$ odd).
3. In particular **no regular seam word ends in `101` or `110`.**

*Proof.* (1)-(2) read Theorem 1 with window length $s$ at $h=n-s$ and with $h=0$ for the tail of block $n-1$: $A_{n-1}\equiv0\pmod4$ if $n-1$ is even; $A_{n-1}=-(2n-1)\equiv1\pmod4$ if $n-1$ is odd. For $s=1$, $n$ even: the last three bits are the low two bits of $A_{n-1}$ ($01$) followed by $0$: $010$. For $s=1$, $n$ odd: $00$ followed by $1$: $001$. For $s\ge2$ the last two bits are equal. $\square$

(The script verifies item 3 on all seam ends with $6\le L\le12$, $n<600$.)

## 4. The covering side: $N_{\min}(L)\le T_{2^L-10}-2$

**Proposition 4 (Paper proof for $L\ge8$; Finite certificate for $5\le L\le7$).** Every word of length $L\ge8$ occurs ending at some $J\le T_{2^L-10}-2$. Precisely, put $\tau=\lceil(L+2)/2\rceil$, $\sigma=\lceil(L+1)/2\rceil$ and let $g$ be the least integer with $2^{g+1}\ge L+g+4$. For a code $v\in[0,2^L)$ use the following hit.

| Range of $v$ | Hit | Check |
|---|---|---|
| $\tau\le v\le2^{L-1}-6$ | $n=2v$, $h=2$ (Lemma 2.2, $t=i=v$) | $n\ge L+2$; $n\le2^L-12$ |
| $2^{L-1}+5\le v\le2^L-1-\sigma$ | $t=2^L-1-v$, $n=2t+1$, $h=2$ | $n\ge L+2$; $n\le2^L-11$ |
| $v<\tau$ ("small") | $i=(v+1)2^g-1$, $n=2i$, $h=g+2$ (code $v$) | $n\ge2^{g+1}-2\ge L+g+2$; $n<(L+4)2^{g+1}$ |
| $v>2^L-1-\sigma$ ("large") | $t=2^L-1-v$, $i=(t+1)2^g-1$, $n=2i+1$, $h=g+2$ | same |
| $v=2^{L-1}+d$, $d\in\{-4,-2,0,2,4\}$ | $n=v$, $h=1$ | $L+1\le n\le2^{L-1}+4$ |
| $d\in\{-3,1\}$ ($v\equiv1\bmod4$) | $n=(2^L-v-1)/2$ (odd), $h=0$ | $n\in\{2^{L-2}+1,2^{L-2}-1\}$ |
| $d=-5$: $v=2^{L-1}-5$ | $n=2^L-10$, $h=2$ | the only word needing $n=2^L-10$ |
| $d=-1$: $v=0\,1^{L-1}$ | **seam**, $n=2L+1$ (odd), $s=L-1$ | $2n+1=4L+3\le2^{L+2}$; last digit of block $2L$ is $0$; word $=0\cdot1^{L-1}$ |
| $d=3$: $v=1\,0^{L-3}\,1\,1$ | **seam**, $n=2^{L-4}+1$ (odd), $s=2$ | $2n+1\le2^{n-2}$ for $L\ge7$; $A_{n-1}=2^{L-3}$ so the last $L-2$ digits of block $n-1$ are $1\,0^{L-3}$ |

Every hit has $n\le2^L-11$ except the single word $v=2^{L-1}-5$, whose hit has $J=T_{2^L-10}-2$. Since $T_{2^L-11}<T_{2^L-10}-2$, all words occur by $T_{2^L-10}-2$. $\square$

In the ten-word middle block $d\in[-5,4]$ the words $\equiv3\pmod4$ are exactly $d=-5,-1,3$; they are out of reach of $h\le1$ and of the $h=2$ hits with $n\le2^L-11$. For $d=-1$ and $d=3$ no interior hit exists below $n\approx2^L$ at all (Lemma 2.1 and the parity of $n$), which is why seams are used there.

**Finite certificate.** The script checks every code $v$ of every $L\in[8,16]$ against this table (exact window code recomputed from the block formula, validity $n\ge2$, $n\ge L+h$, seam bounds, and $n\le2^L-11$), and the boundary regions, the middle block and the region ends for every $L\in[17,63]$. The inequality $n<(L+4)2^{g+1}\le4(L+4)(L+g+3)<2^L-11$ gives the small/large regions for all $L\ge14$.

## 5. The necessity side: $N_{\min}(L)\ge T_{2^L-18}-2$

For $r\ge2$ let

```math
w_{L,r}=0\,1^{L-2-r}\,0\,1^{r},\qquad v_{L,r}=2^{L-1}-2^r-1 .
```

($r=2$ is the word of §4; $r=3$ gives $2^{L-1}-9$.)

**Proposition 5 (Paper proof).** Let $L\ge16$ and $r\in\{2,3\}$.

(a) *Interior hits.* The only $(n,h)$ with $n\ge2$, $n\ge L+h$ and code $v_{L,r}$ and $n\le2^L$ is $(2^L-2^{r+1}-2,\,2)$. All other interior hits have $n>2^L$.

(b) *Seam hits.* A seam window equal to $w_{L,r}$ exists iff there is an odd $n$ with

```math
n-\ell_n=L-2-r,\qquad \mathrm{bin}(2n)\ \text{begins with}\ 1\,0^r .
```

Call $(L,r)$ **type A** in that case. The window is then the last digit of block $n-1$ together with the first $L-1$ digits of block $n$.

(c) For every $L\ge16$ at least one of $r=2,3$ is not type A.

(d) Hence if $(L,r)$ is not type A, $w_{L,r}$ first occurs at $J=T_{2^L-2^{r+1}-2}-2$, and $N_{\min}(L)\ge T_{2^L-18}-2$.

*Proof of (a).* $v=v_{L,r}$ is odd. For $n$ even, $q=\lfloor2n/2^h\rfloor\equiv v\pmod{2^L}$: $h=0$ gives the even value $2n$, $h=1$ the even value $n$, impossible. $h=2$ gives $n=2q$, minimal at $q=v$: $n=2v=2^L-2^{r+1}-2$ (next solution $n+2^{L+1}$). $h\ge3$ gives $n\ge q2^{h-1}\ge4v>2^L$. For $n$ odd the code $-c$, $c=\lceil(2n+1)/2^h\rceil$, must have $c\equiv2^L-v=2^{L-1}+2^r+1\pmod{2^L}$. $h=0$: $n=(c-1)/2\equiv2^{L-2}+2^{r-1}$ is even, but $n$ must be odd. $h=1$: $2n+1\in\{2c-1\}$, $n=c-1$ even, again impossible. $h=2$: $n=2c-1\ge2^L+2^{r+1}+1$. $h\ge3$: $n\ge4(c-1)>2^L$.

*Proof of (b).* Maximal runs of ones in the digit string have the following possible lengths: the leading run $1^{n-\ell_n}$ of an odd block (preceded by $0$, the last digit of block $n-1$), and runs inside $\mathrm{bin}(2n)$ or its complement, of length $<\ell_n$. The word $w_{L,r}$ contains a maximal run of length $a=L-2-r\ge11$ flanked by zeros, and contains no `00`. Suppose the window crosses a boundary $T_{n-1}$ with $n\ge7$, with $|x|$ digits before it. If $|x|\ge2$, $x$ ends `00` ($n-1$ even, excluded since $w$ has no `00`) or `01` ($n-1$ odd). In the latter case block $n$ is even and starts with $\ge2$ zeros, so the window would hold `00` unless it ends at the boundary plus one digit `0`; but $w$ ends in `1`. A window covering a whole block $n$ plus parts of both neighbours is excluded the same way (block $n+1$ starts with $\ge2$ zeros or the word would end in `0`). So $|x|=1$, $x=0$, block $n-1$ is even, block $n$ is odd, and block $n$ begins $1^a\,0\,1^r$, i.e. $n-\ell_n=a$ and $\overline{\mathrm{bin}(2n)}$ starts $0\,1^r$. Boundaries with $n\le6$ concern windows inside the first $28$ digits, and every window of length $\ge16$ there contains `00` (direct inspection; checked by the script). Conversely type A gives the window explicitly.

*Proof of (c).* If both are type A there are odd $n_2,n_3$ with $n_2-\ell_{n_2}=L-4$, $n_3-\ell_{n_3}=L-5$. Then $n_2-n_3=1+\ell_{n_2}-\ell_{n_3}$ is even and $\ell_{n_2}-\ell_{n_3}\in\{0,1\}$, so $n_2=n_3+2$ and $\ell_{n_2}=\ell_{n_3}+1$. Hence $2n_3=2n_2-4<2^{\ell_{n_3}}$ and $2n_3\ge2^{\ell_{n_3}}-4\ge3\cdot2^{\ell_{n_3}-2}$ (as $\ell_{n_3}\ge4$), so $\mathrm{bin}(2n_3)$ begins `11`, contradicting `1 0 0 0`. The script confirms (c) for $16\le L\le20000$.

*Proof of (d).* By (a) and (b) the first occurrence is the interior one: its end is $T_n-2$ with $n=2v_{L,r}$. For $r=3$, $n=2^L-18$. $\square$

**Finite certificate.** For $5\le L\le18$ the script computes $N_{\min}(L)$ and the first end of $w_{L,2},w_{L,3}$ exactly with an algorithm that uses only Theorem 1 and explicit seams (all window ends of each block in increasing order, constant tails collapsed), and it agrees with brute-force scanning of the independent digits for $L\le11$. It checks (a) by exhaustive enumeration of all $(n,h)$, $n<2^L+40$, for $5\le L\le16$.

## 6. Theorem 2 and Corollary 3

**Theorem 2.** For all $L\ge5$

```math
T_{2^L-18}-2\ \le\ N_{\min}(L)\ \le\ T_{2^L-10}-2 .
```

If $(L,2)$ is not type A, then $N_{\min}(L)=T_{2^L-10}-2$ exactly. For $L\ge6$ type A for $r=2$ happens exactly when there is an odd $n$ with $n-\ell_n=L-4$ and $\mathrm{bin}(2n)$ starting `100` (see [W2-C-Gen §5](w2-c-euler-general-audit-sol.md#proposition-5-hard-words-and-all-seams) for the multi-boundary seam repair lowering the threshold from $16$ to $6$). The exceptional $L\ge16$ below 300 are $17;\ 30,32,34,36;\ 61,63,\ldots,75;\ 124,126,\ldots,154;\ 251,253,\ldots,299$ (as audited in W2-C-Gen §5, the counting proportion of type-A lengths does not tend to zero, but oscillates with lower density $1/8$ and upper density $1/5$). For $L=8,15,17$ (the exceptions below 19) the exact value is $T_{2^L-18}-2$ (**Finite certificate**).

*Proof.* Upper: Proposition 4 ($L\ge8$; $L=5,6,7$ by the finite certificate, where equality holds). Lower: Proposition 5(d) for $L\ge16$, and the finite certificate for $5\le L\le15$. Equality: $w_{L,2}$ is hit first at $T_{2^L-10}-2$ and everything else is hit earlier. $\square$

**Corollary 3 (Paper proof).** Let $N\ge251$ and $m=\max\{n:T_n\le N+2\}$. Then

```math
\lfloor\log_2(m+10)\rfloor\ \le\ U(N)\ \le\ \lfloor\log_2(m+18)\rfloor .
```

Consequently (with $N<N_{\min}(U+1)\le T_{2^{U+1}-10}-2<2^{2U+1}$)

```math
\tfrac12\log_2N-\tfrac12\ <\ U(N)\ \le\ \tfrac12\log_2N+\tfrac12+\frac{18}{\sqrt N}\qquad(N\ge251).
```

The constant 18 is a strict upper bound for $(U-\tfrac12\log_2N-\tfrac12)\sqrt N$ for every $N\ge251$ (proved purely analytically in [W2-C-Gen §5](w2-c-euler-general-audit-sol.md#theorem-2-corollary-3-and-related-statements) via $(88/5)/(\sqrt2\ln 2)<18$, with lower-envelope limit $35/(2\sqrt2\ln 2)\approx 17.85$). Thus $U(N)/\log_2N\to\tfrac12$, **and $U(N)-\tfrac12\log_2N$ is bounded, with $\limsup=\tfrac12$, $\liminf=-\tfrac12$.** The script also checks the displayed sandwich at *every* $N\in[251,2^{21}]$.

For comparison with a "random" sequence, full coverage of all words of length $L$ takes $\asymp2^LL$ digits, so such sequences cover about $\log_2N-\log_2\log_2N$ lengths (heuristic, not proved here). Euler's cube covers about half as many: the covering rate $1/2$ is a quantitative disjunctive-nonnormality statement about $E_2^3$.

**Relation to Theorem 11 of Phase 46.** Theorem 11 gives the count of each fixed mixed word as $\sqrt{2N}\log_2\sqrt{2N}/2^L+O_L(\sqrt N)$ with implied constants depending on $L$, which cannot see coverage at growing $L$. Corollary 3 is the first uniform-in-$L$ statement. It re-proves disjunctivity (GF-04 Theorem B(c)) with an effective rate.

## 7. Brief's capacity route and why the $O(\log\log)$ bound is unnecessary

The quick converse (transitions at fixed length 2 from GF-407) is lossy because it counts all $\asymp\log n$ nonconstant windows per block, including windows with a long leading zero or one run. Restricting to leading `10` removes them (Lemma 2.3).

**Proposition 6 (Paper proof).** Let $S_L$ be the set of words of length $L\ge5$ with prefix `10` and suffix `101` or `110`; $|S_L|=2^{L-4}$. Each word of $S_L$

* has no regular seam occurrence (Lemma 3.3), so only the at most $(L-1)n_0(L)$ seam ends with $n<n_0(L)=L+\lceil\log_2(4L)\rceil$ can hit it (those blocks contribute at most $(L-1)$ seam ends each);
* has interior occurrences only in blocks with $n\ge2^{L-3}$ (Lemma 2.3 with $h\ge0$), and in block $n$ at most $\max(0,\lfloor\log_2n\rfloor-L+3+[n\text{ odd}])$ values of $h$.

Therefore if $M+1<2^{L-3}$ and $2^{L-4}>(L-1)n_0(L)$ some word of $S_L$ never occurs, so $U(N)\le\log_2(M+1)+3$ for $N$ large, with $M=\max\{n:T_n\le N\}$. Counting capacity as well, $|S_L|\le(L-1)n_0(L)+\sum_{n\le M+1}(\lfloor\log_2n\rfloor-L+3+[n\text{ odd}])^+$ forces $L\le\log_2M+O(1)$ with the explicit constant coming from $\sum_{j\le m}(j+1)2^j=m2^{m+1}+1$.

The script verifies the interior inequality of Lemma 2.3 for all $(n,h)$, $n<700$, $4\le L\le9$, and the seam-free property for $6\le L\le12$, and reports the exact covering position of $S_L$ on the independent digits: $L=5,\ldots,11$: $44,\,152,\,1652,\,7380,\,31124,\,127764,\,509544$ — about $2^{L-1.5}$ blocks, so $S_L$ is a factor $\approx1.4$ in $M$ easier than the full set. The single hard word $w_{L,2}$ of §5 is what makes the constant sharp.

The brief's literal set `10…10` fails the seam test: its suffix `10` is realized by the $n$-even, $s=1$ seam words (one per even $n$, all $\equiv2\pmod8$), at most $M/2$ of them. Suffix `110` or `101` avoids this.

## 8. Generalizations

**Radix $b$ (E_b^3, blocks $n\ge1$ with $A_n\bmod b^n$; digits verified against brackets for $b=3,4,10$).**

* *Upper bound, $b\ge3$ (Paper proof, sketch).* Take words with first and last digit in $\{1,\ldots,b-2\}$ (they have no regular seam hit because seam words end in the constant digit $0$ or $b-1$; interior hits need $b^{h+L-1}<2n+1$). This gives $U_b(N)\le\log_bM+c_b$ with $c_b=2$ as soon as $(b-2)^2b^{c-2}>2+\log_b2-c$; e.g. $b=3$: $U_3(N)\le\log_3M+2+o(1)$. For $b=2$ the sharp §5.
* *Lower bound.* Covering by $h$ with $b^h\ge4$ (so that $\lfloor2n/b^h\rfloor$ misses no integer) gives $U_b(N)\ge\log_bM-O_b(1)$ (**Conditional** on carrying out the small/large-code cleanup of §4 in radix $b$; not proved here).
* *Measured, $N_{\min}(L)/b^{2L}$.* $b=3$: $0.444,0.198,0.379,0.270,0.404,0.280$ for $L=1,\ldots,6$ (period-2 oscillation: $0.40$ odd $L$, $0.28$ even $L$, no limit); $b=4$: $0.3125,0.406,0.477,0.494,0.4985$ (tending to $1/2$, as in $b=2$). So $\log_bN_{\min}(L)=2L+O(1)$ in each tested radix. **Finite certificate (measurement).**

**Phase and aligned words (measurement + trivial upper bound).** Let $U_{b,r,a}(N)$ count only starts $j\equiv a\pmod r$. A phase-restricted occurrence is an occurrence, so $U_{b,r,a}\le U_b$. For aligned base $B=b^r$ words of length $k$ in the first $N'$ base-$B$ digits ($rN'$ base-$b$ digits), $U^{(B)}(N')\le\lfloor U_b(rN')/r\rfloor\le\tfrac12\log_BN'+O(1)$ **(Paper proof)**. Measured $N_{\min}^{(r,a)}(L)/4^L$ at $L=9$ for $b=2$: $r=2$: $1.97,1.96$ ($\approx2$); $r=3$: $1.92,0.88,4.37$ (irregular because $T_n\bmod3$ takes only the residues $0,1$); $r=4$: $7.8,7.9,7.9,7.8$ ($\approx8$). With $N=c4^L$ this is $U\approx\tfrac12\log_2N-\tfrac12\log_2c$, a loss $\approx\log_2r$ relative to the unrestricted $c=1/2$. A proof of the $-\log_2r+O_r(1)$ lower and upper bounds (only $h\equiv T_n-L-a\pmod r$ is available at block $n$) is **Open** (plausible next step: the multiplicity of $T_n\bmod r$ over the period $2r$).

## 9. Negative controls

* **Carry omitted** ($A_n=2n+1$ for even $n$): digits differ from the first wrong digit $d_3$ on. See §2.
* **Euler's product itself.** The first $2^{17}$ digits of $E_2$ (pentagonal series, equal to the GF-03 block formula) contain only $2,4,8,13,20,29,37$ distinct words of lengths $1,\ldots,7$; length-4 words `0101`, `0110`, `1010` are missing. So $U_{E_2}(N)=3$ on that range, and $U_{E_2}(N)\le4$ for **all** $N$, since $1\,0^3\,1$ never occurs (Phase 20 Corollary 1). The brief's "$\le1$" should read "$\le4$": $E_2$ is not disjunctive, but its coverage is bounded by $4$, not by $1$. **Finite certificate** for the digits; the bound $4$ for all $N$ is **Paper proof** (GF-04).
* **Word hardness.** In every computed case the latest-first-occurring words are $\equiv3\pmod4$ words near $2^{L-1}$ read at $h=2$ ($w_{L,2}$, $w_{L,3}$, and the odd-side words at $n=2^L-23$, …), matching §5.

## 10. Priority and scope

* **Repository.** Searched `docs/results.md`, `notes/` (GF-04 / phase 20, phase 46 Lane A) for first-occurrence, covering, full-word and complexity statements. GF-04 gives disjunctivity (Theorem B(c)), the finite observation that every binary word of length $\le10$ occurs in the first $2^{20}$ digits, and word frequencies; Phase 46 Theorem 11 gives fixed-word counts with $L$-dependent error terms. No coverage-rate or $N_{\min}(L)$ statement exists in the repository.
* **Literature.** Two web searches (standard mode) found nothing on first-occurrence indices, covering lengths or complexity function of the Jacobi triangular series or of $\prod(1-2^{-n})^3$. Absence of search hits is not a priority proof. The closest classical analogue is the effective disjunctivity of sparse lacunary / Champernowne-type constructions; no result about $P^3$ was located.
* **Scope.** The theorem concerns the single constant $E_2^3$ (and, in measurement form, $E_b^3$); it uses Jacobi's identity as external input and is independent of normality. It does not change the status of any BC benchmark by itself. BC-30 (if that is the Euler-cube entry) is already established disjunctive/non-normal; this is a quantitative refinement. No benchmark file is edited here.

## 11. Lean-readiness (Wave 2)

`EulerPentagonal.lean` already defines `triNum`, `jacobiCubeCoeff` and `eulerCubeSum b` (documented as $E_b^3$ via Jacobi's identity, not formalized), and has `jacobiCube_absMass_le`, `eulerCube_discrepancy_tendsto_one`. The digit-coverage theorem is a **clean, high-impact candidate**, in three independent pieces, none needing Jacobi's *product* identity (it can stay a named hypothesis; the theorem holds verbatim for the series $\sum(-1)^n(2n+1)2^{-T_n}$).

1. **L1 block lemma** (moderate, ~300–500 lines): for $n\ge2$, $h\le n-L$, the floor of $2^{T_n-h}S$ reduces mod $2^L$ to `Int.fdiv (A n) (2^h)` where `A n := if Even n then 2*n else -(2*n+1)`. Needs an explicit alternating tail bound $0<|R_n|<(2n+3)2^{-(n+1)}$ over `ℚ`/`ℝ` and the even/odd fractional-part argument.
2. **L2 covering** (easy–moderate, pure `ℕ/ℤ` arithmetic): define `digit : ℕ → Bool` from the block formula (two's complement bits), prove the nine-row table of Proposition 4 and `N_min ≤ T(2^L-10)-2` for $L\ge8$. `omega`/`decide` for $L\le7$.
3. **L3 necessity** (harder): interior parity argument of Proposition 5(a) (easy) plus the seam classification (b), which needs the run-structure of blocks; recommended simplification: prove necessity for the weaker bound $U\le\log_2M+3$ via Proposition 6 (prefix/suffix classes, no run lemma) in Wave 2 and leave 5(b)–(c) for a later wave.

Suggested statement shapes:

```lean
theorem coverage_upper (L : ℕ) (hL : 8 ≤ L) :
    ∀ w : Fin (2^L), ∃ J ≤ triNum (2^L - 10) - 2, window digit J L = w
theorem hardWord_first (L : ℕ) (hL : 16 ≤ L) (hA : ¬ typeA L 2) :
    firstOcc (2^(L-1) - 5) L = triNum (2^L - 10) - 2
```

## 12. Milestone Checkpoint Card (for Wave 2)

| Item | Status |
|---|---|
| Question: is $U(N)-\tfrac12\log_2N=O(1)$? | **Yes.** $-\tfrac12<U-\tfrac12\log_2N\le\tfrac12+18/\sqrt N$ for $N\ge251$ (Paper proof, Corollary 3) |
| Exact threshold | $N_{\min}(L)=T_{2^L-10}-2$ unless seam-exceptional; always in $[T_{2^L-18}-2,\,T_{2^L-10}-2]$ (Theorem 2) |
| Exceptional $L$ | 8, 15, 17, 30, 32, 34, 36, 61, 63, …, 75, 124, …, 154, 251, … (type A criterion, §5) |
| Verified exactly | $L\le11$ by independent digits ($2^{21}$ digits, bracket method); $L\le18$ by block formula + seams; sandwich at every $N\in[251,2^{21}]$ |
| Proof gaps left | $L=5,6,7$ in Proposition 4 and $L<16$ in Proposition 5 are finite certificates, not paper proofs; type-A exceptional values for $L\ge19$ beyond the sandwich are not computed; radix-$b$ lower bound; $-\log_2r$ phase law |
| Proposed registry entry | `GF-442` (provisional ID; the orchestrator assigns): "Exact coverage threshold of Euler's cube", evidence Paper proof + Finite certificate, inputs: Jacobi's identity, proof `notes/phase47/w1-c-euler-cube-coverage-sonnet.md`, computation `scripts/phase47_c_euler_cube_coverage_sonnet.py`, related GF-04, Theorem 11 of `notes/phase46/w1-a-digit-recurrence-sol.md` |
| Proposed survey line | "In base 2 the cube of Euler's product covers every word of length $L$ exactly once the block index reaches $2^L-10$; $U(N)$ is within $1/2$ of $\tfrac12\log_2N$." |
| Next steps | (i) Lean L1+L2; (ii) independent review of Proposition 5(b); (iii) paper-proof the $\log_2r$ phase law; (iv) radix $b\ge3$ exact table; (v) extend the exact structured computation to $L=19,20$ (about $10^6$ blocks); $L=30$ and beyond are out of range, so the exceptional list there rests on the type-A criterion alone |
| Caveat | Single-model derivation; cross-model review is not independent human peer review. |

## 13. Reproduction

```sh
python scripts/phase47_c_euler_cube_coverage_sonnet.py      # about 30 s
python -O scripts/phase47_c_euler_cube_coverage_sonnet.py   # identical output
```

The script uses integers only (no floats), no `assert` statements (a `check()` helper records failures and exits nonzero), and passes 238 checks under both modes: Jacobi coefficients to $q^{600}$; independent bracket digits vs block formula ($2^{21}$ digits; bases 3, 4, 10 to $2\cdot10^4$); brute-force $N_{\min}(L)$ for $L\le11$; structured exact $N_{\min}(L)$ for $L\le18$ vs the closed form and the type-A prediction; sandwich at every $N\in[251,2^{21}]$; Proposition 4 rows for all codes at $8\le L\le16$ and regions for $L\le63$; Proposition 5(a) by exhaustive enumeration for $5\le L\le16$; part (c) for $16\le L\le20000$; the run structure of blocks $5\le n<1500$; the prefix-`10` inequality and seam-free suffixes; negative controls (carry omitted; $E_2$ itself); and finite tables for $b=3,4$ and strides $r=2,3,4$ (measurements only).
