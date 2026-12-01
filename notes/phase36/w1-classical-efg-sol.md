# Phase 36 Wave I — factorial residues and classical convergence paths

Baseline `4f395ec6d521132d9c0a890c9ed2c083138691c0` (repaired per [R3 review](reviews/r3-classical-efg-e-sonnet.md)). The results below concern the original factorial, BBP, Markov–Apéry and quadratic paths except where an explicit translation is used as a control. Cross-model review is not independent human peer review.

## F1. Euler triples and signed factorial residues

**Paper proof.** Write $P_j/Q_j$ for the convergents of Euler's continued fraction with integer part at $j=0$ (**External input**). For $k\ge 1$ set

~~~math
D_k=Q_{3k-2},\quad E_k=Q_{3k-1},\quad C_k=Q_{3k}.
~~~

The triple is antiperiodic with step $M$ modulo every odd $M>1$ (hence periodic with step $2M$), meaning that all three entries change sign, and periodic with step $2^a$ modulo $2^a$ for $a\ge 1$. In particular it is periodic modulo $2^a M$ with period dividing $\mathrm{lcm}(2M, 2^a)$ (omitting any trivial factor).

Indeed $D_0=D_1=1$, $D_{k+1}=(4k+2)D_k+D_{k-1}$, and $2C_{k-1}=D_k+D_{k-1}$, including $C_0=Q_0=1$. For an odd modulus, extend the recurrence to $D_{-1}=-1$. Define $T(c)=[[c,1],[1,0]]$ and $J=T(0)$. The coefficients $4k+2$ for $0\le k<M$ reverse to their negatives modulo $M$, with middle coefficient zero. Since $T(-c)JT(c)=J$, the ordered product of the $M$ updates is $J$. This swaps $(1,-1)$ to $(-1,1)$. The coefficient phase resets, giving the antiperiod for $D_k$, then for $E_k=2kD_k+C_{k-1}$ and $C_k=E_k+D_k$ by invertibility of 2.

For powers of two, use the integral state $(D_k,C_{k-1})$, with update matrix $[[4k+1,2],[2k+1,1]]$. Each such matrix modulo 2 equals $[[1,0],[1,1]]$, whose square is the identity. For $a\ge 2$ the matrices repeat with step $2^{a-1}$ modulo $2^a$. By induction the product of $2^{a-1}$ consecutive matrices is the identity modulo $2^{a-1}$. Its square is the identity modulo $2^a$, proving the result, also for the recovered triple.

**Finite certificate with periodic extension.** The following zero classes use the half-period $1\le k\le p$.

- $p=7$. For $D,E,C$ they are $\{2,4\}$, $\{5,7\}$, $\{6\}$.
- $p=11$. They are $\{4,6\}$, $\{9,11\}$, $\{10\}$.
- $p=13$. They are $\{4,8\}$, $\{11,13\}$, $\{2,9,12\}$.

The same recurrence gives the full simultaneous classes modulo composite radices and prime powers. Consecutive denominators are coprime. In fact each pair within one triple is coprime, since $C_k-E_k=D_k$. For any fixed odd modulus coprime to 6, all three are units on the class of $k=1$ modulo its period, where the triple is $(1,3,4)$. For an even modulus, the first denominator is odd and exactly one of the other two is even. If $i$ is a multiple of a fixed modulus $d$, the whole signed triple $F_{i,j}=i!P_j-U_iQ_j$ is congruent to the negative denominator triple modulo $d$. More generally, $U_{i+d}\equiv U_i\bmod d$ follows by restarting $U_i=iU_{i-1}+1$ at the last index divisible by $d$. For $i\ge d$ the signed state modulo $d$ is therefore periodic in both indices, using triple indices in the Euler direction. At $p\mid i$ and $v_p(Q_j)<v_p(i!)$ its exact valuation still equals that of $Q_j$.

A consequence for approximation is that the Phase 35 bound

~~~math
\left|e-\frac{a}{m b^n}\right|>\frac1{3m^2 b^{2n}}\qquad(1\le m\le b^n)
~~~

holds for every sufficiently large $n$ in **any radix divisible by at least one of 2, 3 or 5**, with other prime divisors allowed. Reduce the comparison fraction to denominator $q$. A convergent followed by a quotient greater than 1 has denominator $D_k$, prime to the chosen $p\mid b$ in $\{2,3,5\}$. Hence $q\le m b^n/p^{n v_p(b)}$, so the general Euler lower bound $c/(q^2\log(2q))$ absorbs the exponential saving uniformly. For a convergent followed by 1 use the bound $1/(3q^2)$. For other fractions use Legendre's criterion. The same period-block cap as in Phase 35 follows. [Euler's continued fraction](https://arxiv.org/abs/math/0601660) · [Phase 35 bound and initial residue classes](../phase35/classical-intersections.md#3-the-euler-denominators-and-factorial-blocks-of-e)

**Where the exact signed test stops.** At the right end of the GF-153 guarded packet, the interval for each actual $F_{i,\pm}$ has length $\gg_b\sqrt{i!}/i^2$. Even retaining all the congruences $F_{i,j}\equiv -U_iQ_j\bmod p^{v_p(i!)}$ for a fixed finite set of primes specifies a single class modulo a number of size $\exp(O(i))$. Each individual interval of that size from GF-153 contains representatives of every such class for large $i$. This spacing argument applies to the individual intervals. With the **integer** signed determinant imposed, two solutions instead differ by $t(Q_-,Q_+)$ for integral $t$, and the prime congruences require $t$ to be a multiple of their product modulus. The actual short intervals consequently admit at most one pair. The pair still has to be located relative to the real endpoints. At the left end both intervals can already have width below one. Testing their sole integer candidates requires the actual signed state. The nested bracket argument from GF-153 applies to these periodic congruences as well. The common fractional factorial lift of GF-121 fails when both actual adjacent Euler denominators and their convergent-scale errors are required, by coprimality and the GF-139 argument. [Guarded intervals and determinant](../phase34/factorial-residue-followup.md) · [Lift obstruction](../phase34/factorial-coupling.md#continued-fraction-restrictions-and-an-endpoint-residue-test)

**Open.** An unbounded sequence of starts with no intersection for the two-guard bracket would suffice to rule out the eventual-zero source in a prescribed radix. Binary and decimal both still lack that estimate on the actual signed residues. The same is true of the additional moduli above. The stronger restricted approximation bound controls errors at reciprocal-square scale, whereas the comparison with the unshifted radix anchor of a zero packet has error of order $1/(i b^{K_i})$.

## F2. Non-dividing powers and the exact conditional counts

**Paper proof.** Fix a base $b\ge 2$ and distinct integer exponents $s\ge 2r\ge 2$. Write $I_{b^r}(N)$ for unequal adjacent rational digits through position $N$ of the original source whose two places belong to the same stage. Then

~~~math
I_{b^r}(\lfloor N/r\rfloor)+I_{b^s}(\lfloor N/s\rfloor)
\ge \log_2 N-O_{b,r,s}(1).
~~~

This includes $(4,32)$ and $(9,243)$. To see the alignment, write $t_i=K_i^{(b)}+1$ and set $H_i^{(v)}=vK_i^{(b^v)}=t_i-v-(t_i\bmod v)$ for each exponent $v$. With $g=\gcd(r,s)$, use radix $\beta=b^g$ and express all positions in its digits by dividing the endpoints by $g$. The later endpoint $H_i^{(r)}$ always exceeds $H_i^{(s)}$ by at least $g$. Their separation is bounded, while the stage widths tend to infinity.

Mark a stage if either original block is nonconstant. Writing $h_i^{(r)}:=H_i^{(r)}/g$ and $h_i^{(s)}:=H_i^{(s)}/g$ in fine $\beta$-digits (so $h_i^{(r)}-h_i^{(s)}=(H_i^{(r)}-H_i^{(s)})/g\ge 1$ is bounded, and all stage lengths tend to infinity), the unconditional transfer breaks into four explicit lemmas for all sufficiently late stages $i$:

- **Lemma L1 (Constant fine digit on an unmarked stage).** On an unmarked stage $i$, the two expanded constant blocks on $(h_{i-1}^{(r)}, h_i^{(r)}]$ and $(h_{i-1}^{(s)}, h_i^{(s)}]$ have periods $r/g$ and $s/g$ in radix $\beta$ and both read the same rational prefix $S_i$ on their overlap $(h_{i-1}^{(r)}, h_i^{(s)}]$. For large $i$ the overlap length exceeds $r/g + s/g - 1$, so by Fine–Wilf their periodic extensions agree everywhere and have period $\gcd(r/g, s/g) = 1$. Hence the union $(h_{i-1}^{(s)}, h_i^{(r)}]$ reads a single constant $\beta$-digit $d_i\in\{0,\dots,\beta-1\}$ in $S_i$.
- **Lemma L2 (Allowed symbol changes across consecutive unmarked stages).** If stages $i-1$ and $i$ are both unmarked, the fine place $h_{i-1}^{(r)}$ lies inside both unions, because $h_{i-1}^{(s)} < h_{i-1}^{(r)} < h_i^{(s)}$. Passing from $S_{i-1}$ to $S_i$ adds $1/i!$, whose scaled value at $h_{i-1}^{(r)}$ lies strictly in $(0, \beta^{-1})$ (since $r + (t_{i-1}\bmod r) \ge g$ implies $\beta^{h_{i-1}^{(r)}}/i! < \beta^{-1}$). Hence the integer prefix $\lfloor \beta^{h_{i-1}^{(r)}} S_i\rfloor$ exceeds $\lfloor \beta^{h_{i-1}^{(r)}} S_{i-1}\rfloor$ by $0$ or $1$. If it increases by $0$, the shared fine digit at $h_{i-1}^{(r)}$ is unchanged ($d_i = d_{i-1}$); if it increases by $1$, the fine digit of $S_i$ at $h_{i-1}^{(r)}$ is strictly smaller than that of $S_{i-1}$, and since $S_i$ is constant on $(h_{i-1}^{(s)}, h_i^{(r)}]$ while $S_{i-1}$ has a constant suffix ending at $h_{i-1}^{(r)}$, a carry of $+1$ at $h_{i-1}^{(r)}$ can preserve constancy only when $d_{i-1} = \beta - 1$ and $d_i = 0$. Thus the only permitted symbol transition between consecutive unmarked stages is $(\beta - 1) \to 0$.
- **Lemma L3 (At most two consecutive zero unmarked stages).** At every sufficiently late endpoint $h_i^{(r)}$, the scaled true tail $\beta^{h_i^{(r)}}(e - S_i)$ lies strictly in $(\beta^{-3r/g}, \beta^{-1})$ (since $H_i^{(r)} = t_i - r - (t_i\bmod r) \in [t_i - 2r + 1, t_i - r]$ and $b^{-t_i} \asymp 1/(i+1)!$). Suppose three consecutive late stages $i-1, i, i+1$ are all unmarked with $d_{i-1} = d_i = d_{i+1} = 0$. The true $\beta$-expansion of $e$ on each block $(h_{j-1}^{(r)}, h_j^{(r)}]$ equals its rational block $0\cdots 0$ plus an incoming carry of $0$ or $1$ at $h_j^{(r)}$. Because $\beta^{h_i^{(r)}}(e - S_i) > \beta^{-3r/g}$ while stage $i+1$ has rational digits all $0$ of length $> 3r/g$, the true block on stage $i$ cannot be all zeros (otherwise $\beta^{h_i^{(r)}}(e - S_i)$ would be bounded by the carry-free tail $< \beta^{-(h_{i+1}^{(r)}-h_i^{(r)})} < \beta^{-3r/g}$); hence the true block on stage $i$ has carry $+1$ and reads $0\cdots 01$ ending at $h_i^{(r)}$. The same holds on stage $i-1$, so the true block on stage $i-1$ ends with digit $1$ at $h_{i-1}^{(r)}$, whereas $S_{i-1}$ has digit $0$ there, giving $\lfloor \beta^{h_{i-1}^{(r)}} e\rfloor = \lfloor \beta^{h_{i-1}^{(r)}} S_{i-1}\rfloor + 1$. On the other hand, at stage $i$, $S_i$ has fine digits all $0$ on $(h_{i-1}^{(r)}, h_i^{(r)}]$ and $\beta^{h_i^{(r)}}(e - S_i) < \beta^{-1}$, so the true $\beta$-digits of $e$ on $(h_{i-1}^{(r)}, h_i^{(r)}]$ differ from those of $S_i$ by at most $+1$ at $h_i^{(r)}$, whence $\beta^{h_{i-1}^{(r)}}(e - S_i) < \beta^{h_{i-1}^{(r)}-h_i^{(r)}} < 1$ and $\lfloor \beta^{h_{i-1}^{(r)}} e\rfloor = \lfloor \beta^{h_{i-1}^{(r)}} S_i\rfloor$. Combining the two equalities gives $\lfloor \beta^{h_{i-1}^{(r)}} S_i\rfloor = \lfloor \beta^{h_{i-1}^{(r)}} S_{i-1}\rfloor + 1$, contradicting Lemma L2 (which forbids a $+1$ prefix increment between two $d = 0$ stages). Thus at most two consecutive unmarked stages can have symbol $0$.
- **Lemma L4 (Constant true fine run on unmarked stretches).** On any stretch of consecutive unmarked stages with a constant positive symbol $d\in\{1,\dots,\beta-1\}$, discard the final stage. For every earlier stage $j$ in the stretch: if $1 \le d \le \beta - 2$, the next stage $j+1$ starts with rational digit $d \ge 1$ and $\beta^{h_j^{(r)}}(e - S_j) < \beta^{-1}$, so adding the tail cannot overflow stage $j+1$ and produces carry $0$ into $h_j^{(r)}$, making the true block on stage $j$ identically $d$. If $d = \beta - 1$, then either $e - S_j$ overflows stage $j+1$ (turning all digits of stage $j+1$ into $0$, hence forcing the same overflow at $h_{j-1}^{(r)}$) or it does not (leaving the leading digits of stage $j+1$ as $\beta - 1$, hence zero carry into stage $j$); by monotonicity of the carry across the stretch (discarding at most one transition stage where $(\beta-1)\to 0$ switches), every remaining true block reads a single constant $\beta$-digit.

Combining Lemmas L1–L4, any gap between two marked stages with fine endpoints $u < v$ (measured in $\beta$-digits) contains a constant true $\beta$-digit run after trimming at most a bounded number of stages (costing $O(\log(v+2))$ fine digits). The all-radix Euler estimate in radix $\beta$ gives $v \le 2u + O(\log(v+2))$, hence $v = O(u+2)$ and then $v \le 2u + O(\log(u+2))$. There cannot be a final mark by irrationality and Lemmas L1–L4. Iterating gives an exponential envelope and then $u_j = O(2^j)$ by summing $O(j)/2^j$. Converting from $\beta$-digits back to base-$b$ digits multiplies $u_j$ by $g$ (shifting $\log_2 N$ by an $O_{b,r,s}(1)$ constant), and each marked stage supplies a strictly internal witness in either radix $b^r$ or radix $b^s$ before its later endpoint. [Original two-radix argument](../phase34/factorial-coupling.md#counting-marked-stages)

**Conditional.** Suppose the original source in radix $b^r$ is eventually zero. This forces the true base-$b$ digits to be 1 at the late endpoints $H_i^{(r)}$ and zero elsewhere. For **every** $s>r$, even with $s<2r$, the strictly internal directed pairs $(b^h,0)$ in the original radix-$b^s$ source have the counts

~~~math
\frac{N}{\log_{b^s}N}\,
\frac{\#\{0\le t<\ell:d(t)>0,\ -d(t)\equiv h\pmod s\}}{\ell}
+o\left(\frac{N}{\log_{b^s}N}\right),
~~~

where $0\le h<s$, $\ell=\mathrm{lcm}(r,s)$ and $d(t)=s+(t\bmod s)-r-(t\bmod r)$. At least one coefficient is positive because $d(0)=s-r>0$. In particular two distinct powers of the same radix cannot both have eventual zero sources, without any divisibility hypothesis on the exponents.

To prove the count consider stage $i$ in radix $b^s$. Its true reading includes the previous fine marker exactly when $d(t_{i-1})>0$. If present, it produces the digit $b^h$ in a bounded number of places near the left, with $h\equiv -d(t_{i-1})\pmod s$. At the right endpoint, write $\epsilon=H_i^{(s)}-H_i^{(r)}$. If $\epsilon<0$ the phase is at least $b^\epsilon$, above the scaled factorial error $b^{H_i^{(s)}} T_i$, and the carry is zero. Otherwise the next marker is far to the right, so the carry is one by the lower scaled tail bound. The true block then contains the current marker at bounded distance $\epsilon$ from the right, and subtraction of one replaces its contribution $b^\epsilon$ by $b^\epsilon-1$. This leaves a suffix of coarse nonzero digits ending at the right edge or the empty suffix. It produces no strictly internal nonzero-to-zero pair. The long intervening zero stretch separates that suffix from any previous marker. This proves the exact late single-stage classification. The residues of $t_i$ modulo $\ell$ have equal natural densities by the factorial logarithm theorem of Diaconis (**External input**) and the clock error $O_b(1/i)$. The stage count is asymptotic to $N/\log_{b^s}N$, and a cut through one stage affects the pair count by at most a constant. [GF-121 eventual-zero criterion](../phase33/factorial.md#the-string-on-the-original-schedule) · [Diaconis, Theorem 2](https://web.williams.edu/Mathematics/sjmiller/public_html/BrownClasses/197/benford/Diaconis_DistrLeadingDigitsAndUnifDistrMod1.pdf)

The conditional pair counts can all occur through one nonzero marker and bounded terminal corrections per coarse stage. They are consistent with a zero source in the prescribed smaller radix. The unconditional sum bound can also be supplied by just one radix. There is no common digit alignment of this kind for multiplicatively independent radices such as 2 and 3. A simultaneous stage in such radices fixes two different rational grids and the common factorial denominator alone does not place the two real remainders.

## F3. Information and a complexity consequence of the conditional pattern

**Conditional.** Under the zero-tail hypothesis in radix $b^r$, every fixed empirical intrinsic word law in every power radix $B=b^s$, $s\ge 1$, converges to the point mass at the zero word. Lower and strong finite-state dimensions there are zero. This also holds for the rational sources in these powers. For the source the intrinsic comparison follows from GF-110, and it also follows directly from the bounded number of nonzero digits per block in the carry calculation above. That calculation applies to $s\le r$ too. Any fixed mixed word in the intrinsic or rational source has zero limiting frequency. The intrinsic nonzero and transition counts through $N$ are asymptotic to $N/\log_B N$ and $2N/\log_B N$, respectively. There is one isolated nonzero digit per factorial marker, up to the initial finite prefix. In the original zero radix the rational source has only finitely many transitions.

For every integer window length $1\le L=o(\log N)$, the intrinsic with-replacement overlap collision probability satisfies

~~~math
1-Q_L(d;N)\sim\frac{2L}{\log_B N}.
~~~

Discard the first $\lfloor\sqrt N\rfloor$ possible starts and the last incomplete windows. In the remaining range consecutive markers are separated by at least $(1/2+o(1))\log_B N$. Each contributes exactly $L$ nonzero windows except for at most two boundary markers. Thus the mass $p$ off the zero word is asymptotic to $L/\log_B N$. The sum of squares off that word lies in $[0,p^2]$, giving the formula. For the eventually zero original source the off-zero mass is $O(1/N)$, since every nonzero window must start at or before its last nonzero digit. Thus finite collision deficits at width $o(\log N)$ can differ despite equality of the limiting information rates. The GF-110/GF-141 boundary allowance is of order $L/\log N$, which includes the whole leading deficit here.

In the zero radix the *intrinsic* number of distinct words has the lower bound $p_d(L)\gg L^2$. In that radix write $f_i=-\log_B u_i$. Its successive differences are $\log_B(i+1)+O_B(1/i)$. For every large integer $a$, choose an interval of consecutive indices on which $a+1/4\le  f_i-f_{i-1}\le a+3/4$, of length tending to infinity (take $i+1$ between $B^{a+1/3}$ and $B^{a+2/3}$). Each clock gap is then $a$ or $a+1$. Both occur in its interior because the average of the floor differences differs from that of the real differences by at most the reciprocal of the number of steps. At such an occurrence of $a$, the adjacent gaps are at least $a$ too. For every $a\in[2L/3,3L/4]$ this yields all length-$L$ words with just two ones at distance $a$, placing the first one at any of the $L-a$ eligible positions. The preceding and following markers lie outside each word. These words are all distinct. This demonstrates explicitly why superlinear intrinsic complexity alone cannot settle this conditional pattern. It gives no unconditional quadratic complexity bound or positive information rate for $e$. An all-prefix bound on collisions between distinct original stage windows, at a growing width and with the stated boundary losses, is still missing. [GF-110 information comparison](../phase32/factorial-information.md) · [GF-141 signed and mixed words](../phase34/information-transfer.md#e2-signed-rational-stages-and-information-rates) · [Growing-width criterion](../phase34/factorial-coupling.md#growing-widths-and-the-prefix-limit)

## G1. BBP crossing placements with additional prime precision

**Paper proof using the prime number theorem in the class 1 modulo 4.** At a sufficiently late calibrated native shift $n$ of GF-148, put $m=m(n)$ and $J=\lfloor m/16\rfloor$. Let the erased set be the primes $6m<p<7m$ with $p\equiv 1\pmod4$, and write $H$ for their product. Given arbitrary finite integral-precision requirements at primes outside this set, one can impose them on a common translation and still realize any single prescribed next-row crossing between stages $m$ and $m+J+1$, or none. Each translated path keeps all reduced denominators, all BBP increments, and all unscaled principal parts outside the erased set. It keeps the exact valuations of GF-174 throughout the packet. In particular one can require agreement modulo arbitrarily high powers of 2 of every scaled 2-adic normalized prefix.

Take $W$ to be the product of the powers requested at primes outside the erased set. Translate every truncation and its limit by $Wi/H$, where $0\le i<H$. At the retained primes the translation has at least the requested valuations. At 2 the change in $16^{j-1}A_j$ has valuation at least $4(j-1)+v_2(W)$, strictly exceeding $v_2(j)$ for $j\ge 2$. This preserves the valuations and supplies any chosen extra finite congruence of the unit after normalization. At each erased prime the depth is one for the entire window and the principal part of the unshifted path is fixed across it, as proved in GF-148 using the unique linear denominator equal to that prime. At most one class of $i\bmod p$ is forbidden. Since $\gcd(16^nW,H)=1$, the native starting phases still run over a displaced mesh of size $1/H$. Each forbidden class remains a single forbidden class in the mesh index.

For a real arc of length $\lambda$, inclusion–exclusion gives $H\lambda\prod_{p\mid H}(1-1/p)+O(2^{\#\{p:p\mid H\}})$ permitted mesh points. The arc for a prescribed crossing has length $16^{n-j}B_j\gg16^{-J}$ since $16^{n-m}\asymp m^2$ and $B_j\asymp j^{-2}$. A fixed arc away from the next integer gives no crossing. The prime number theorem gives $\log H=(1/2+o(1))m$ and $\#\{p:p\mid H\}=O(m/\log m)$, making the count positive in each case. Since errors relative to the translated limit are unchanged, the arbitrary finite precisions also coexist with the exact hold law at the native shifts. These are local models at a chosen shift, with a translation that can vary with the shift. No common translation for infinitely many moving prime sets is asserted.

The arithmetic boundary is exact at a native prefix of odd reduced denominator. If two such rationals agree in their principal part at *every* odd prime, their difference is integral at every prime, hence an integer. Their real phases must agree. In the models the erased primes are essential. At the original stage the crossing is still exactly the GF-148 least-positive-residue inequality. Native holds constrain the possible shifts but do not provide that inequality. The decimal BBP–Machin band is a separate real comparison and does not use the native phase grid. An infinite sequence of actual native crossings, or of actual ordered decimal band crossings, remains **Open**. [GF-148 model and hold law](../phase34/classical.md#crossing-placement-with-prescribed-rows-and-most-prime-local-data) · [GF-174 valuations](../phase35/classical-intersections.md#4-exact-binary-valuations-of-the-bbp-prefixes-of-π) · [Decimal band and its controls](../phase33/pi-quadratics.md#π-and-the-actual-ordered-band)

## G2. All fixed binary precisions for Apéry prefixes

**Paper proof.** Use the Markov–Apéry truncations $S_M=\sum_{1\le j\le M}u_j$ from GF-175, with $u_j=5(-1)^{j-1}/(2j^3\binom{2j}{j})$. Put $C(j)=2^{-s_2(j)}\binom{2j}{j}$ and $2^k\le M<2^{k+1}$. For each integer $t\ge 1$, the normalized numerator $2^{3k+2}S_M\bmod 2^t$ is, for all $k\ge \lceil t/2\rceil$, a common step function of $M/2^k$. Its possible jumps lie at dyadic points of denominator dividing $2^{\lfloor(t-1)/2\rfloor}$. The function is given by the following finite rule, where the odd denominators are inverted modulo the required power of 2.

For $0\le d\le \lfloor(t-1)/2\rfloor$ take odd $1\le a<2^{d+1}$ with $a/2^d\le M/2^k$, set $\delta=3d+1-s_2(a)$, and include the term below if $\delta<t$.

~~~math
 -5\,2^\delta \big(a^3 C(a2^{k-d})\big)^{-1} \pmod{2^t}.
~~~

Indeed the corresponding term index is $j=a2^{k-d}$. Its 2-adic depth relative to $3k+2$ is $\delta\ge 2d$. All surviving integers $j$ are even at the stated threshold. For even $j$, pair each odd $x\in [1,2j-1]$ with $2j-x$ in the quotient formula for $C(2j)/C(j)$ from Phase 35. The resulting factors are $1+8j^2/[x(2j-x)]$, so the quotient is 1 modulo $2^{2v_2(j)+3}$. This suffices for every retained coefficient because $2(k-d)+3+\delta\ge 2k+3\ge t$. Doubling $j$ consequently leaves every retained term unchanged at its required precision. The dyadic thresholds include their own terms.

**Finite certificate with stable extension.** Modulo 64 the values at the four successive quarter-shells are $49,17,45,29$. Modulo 256 the values at the eight successive eighth-shells are $49,49,145,17,109,237,29,221$. The original mod-16 statement is recovered by reduction. For a general difference $S_{M'}-S_M$, with dominant index $j_0$ of depth $1+3r+s_2(j_0)$, its normalized residue modulo $2^t$ needs only those summands with $v_2(j)\ge r-\lfloor(t-1)/2\rfloor$, by the depth difference of GF-175. Retaining the actual terms at the remaining depths gives the exact higher congruence for the difference. [GF-175 unique dominant term and mod-16 law](../phase35/classical-intersections.md#5-two-exact-refinements-for-quadratic-and-apéry-numerators)

**Paper proof using the prime number theorem.** These congruences and any finite demands on their precision coexist with arbitrary crossing placement within a linear packet of even lower approximants. At a calibrated binary shift $N$ of GF-146 let $M$ be the serving even index and set $J=2\lfloor M/32\rfloor$. Erase the primes $3M/4<p<M$ and let $H$ be their product. For each $M\le j\le M+J+2$ and every such prime one has $\lfloor j/p\rfloor=1$ and $2j<p^2$ at large $M$. GF-146 gives $p^3S_j\equiv S_1=5/4\pmod p$. All depths are exactly three, including the odd stages. A common translation $Wi/H$ with $\gcd(W,H)=1$ therefore preserves the full reduced denominator at every stage, and preserves even the residue of $p^3S_j\bmod p^2$ inside the erased band. Outside it one can preserve arbitrary finite congruence requirements by choosing $W$ divisible by the corresponding prime powers. The full principal parts there and all differences everywhere are preserved. The individual exact 2-adic depths and all valuations and normalized residues of differences are preserved as well.

The even paired increments are positive, of size comparable to $4^{-j} j^{-5/2}$ for $S_{j+2}-S_j$. The calibration implies $2^N4^{-M}M^{-5/2}\asymp1$ by minimality and the ratio bound for successive even stages. The total forward increment scaled by $2^N$ is below $1/2$, and any desired single crossing between consecutive even stages has a real phase arc of length $\gg4^{-J}$. An arc of fixed positive length gives no crossing. The translated phases at $M$ have mesh $1/H$, with no forbidden mesh indices. Since $\log H=(1/4+o(1))M$ and $J\log4\le  M\log4/16$, all these arcs contain permitted points. At a crossing the translated limit has its next binary digit zero because its scaled distance beyond the crossed integer is less than $1/2$. The countermodels keep the true truncation increments and local data specified here, including the deeper binary shell laws. They do not decide the crossing for the unshifted Apéry numerator. A positive lower crossing count or a new completed-run bound for the actual limit is **Open**. [GF-146 calibration and cubic layer](../phase34/classical.md#3-reduced-denominators-of-the-markovapéry-frontier)

## G3. Exact excursion weights and a sign restriction

**Paper proof.** For each of the three prescribed dyadic quadratic orbits write $y_n=\{2^n\alpha\}$ ($n\ge 0$), $z_n=2y_{n-1}-1=2^n\alpha-v_n$ ($n\ge 1$, where $v_n=2\lfloor 2^{n-1}\alpha\rfloor+1$ is the nearest odd integer to $2^n\alpha$), $d_n=|z_n|$ and $J_n=|v_n^2-c4^n|$, with $c=8,12,5$ respectively. Let $R(N)$ count ground visits of $y_n$ on $0\le n<N$. Define the bounded weight

~~~math
W(y)=\log_2\left(\frac{\sin(\pi |2y-1|/2)}{|2y-1|}\right)
~~~

with the continuous value at $y=1/2$. There are constants $0<c_1\le c_2<\infty$ depending only on the ground interval such that

~~~math
c_1 R(N) \le \sum_{n=0}^{N-1} W(y_n) \le c_2(R(N)+1).
~~~

On the ground interval the weight has a positive lower bound by containment in $[1/8,7/8]$. At an arbitrary phase it satisfies $W(y)\ll\|y\|$ by continuity and its linear vanishing at the endpoints. Put $w=\|y_n\|$ and let $h$ be the first $h\ge 0$ with $2^h w\ge 1/4$. After $h$ shifts the phase is in $[1/4,3/4]$, which on the prescribed orbit admits a ground visit within one additional shift by the GF-91 cover. If the next ground visit is $j\ge 2$ shifts away, then $h\ge j-1$ and $w<2^{-h-1}\le 2^{-j}$. Summing this geometrically gives a uniform weight bound between successive returns, also valid for the initial and final incomplete portions of the prefix. This proves the two inequalities.

The finite product identity (correcting the off-by-one shift in GF-129's display, since $\sin(\pi d_n/2)=|\cos(\pi 2^{n-1}\alpha)|$ telescopes from $n=0$ to $N-1$ with terminal factor $|\sin(\pi y_N)|$) now gives

~~~math
\sum_{n=1}^N \log_2(J_n/2^n)
=N\log_2\sqrt c-\sum_{n=0}^{N-1} W(y_n)
+\log_2|\sin(\pi y_N)|+O_c(1).
~~~

The bounded error uses the summability of $\log_2((\sqrt c+v_n/2^n)/(2\sqrt c))$. In particular, the limsup of the **unweighted all-shift** geometric means is strictly below $\sqrt c$ if and only if the actual ground visits have positive lower density. If the density is positive, the weight gives a strict gap and the terminal sine can only help. If the lower density is zero, take a sparse subsequence immediately before the next visits. This can only decrease the density, and the sine is then bounded below. The criterion itself needs no endpoint estimate from Ridout. With that external estimate, the entire mean deficit at every large $N$ is between constant multiples of $R(N)/N$, with additive $o(1)$. This is an equivalent norm formulation of strict upper discrepancy via GF-91, and adds a bounded total weight per excursion.

The signed return law of GF-129 gives an exact formula at consecutive visits. Write $G_i=n_{i+1}-n_i$ and $\varepsilon_i=\mathrm{sgn}(z_{n_i})$. Then

~~~math
2^{G_i}d_{n_i}=1+\varepsilon_i z_{n_{i+1}},\qquad
G_i=-\log_2(J_{n_i}/2^{n_i})+
\log_2\big((\sqrt c+v_{n_i}/2^{n_i})(1+\varepsilon_i z_{n_{i+1}})\big).
~~~

The last term is uniformly bounded. For a full signed block with span $L\ge 2$ and increment $A$, the signed correction satisfies

~~~math
\frac{D_{n_j}-A^2}{2^{L+1}}
\equiv A v_{n_i}\pmod{2^{L-1}}.
~~~

This follows from the GF-175 identity by division and records more of its odd quotient than the valuation alone. In particular it determines the earlier numerator modulo $2^{L-1}$ when the full signed block is supplied.

There is also a sign-specific upper bound on the gap **after** a long incoming excursion. For $\sqrt2$, if $\varepsilon_i=+1$ then $G_{i+1}\le 2$. For $\sqrt3$ and $\phi$, if $\varepsilon_i=-1$ and $G_i\ge 2$, then $G_{i+1}\le 2$ and $G_{i+1}\le 4$, respectively. To prove this, write the relevant ground interval as $(a,b_0)$. For $\sqrt2$, the first step for a positive sign enters $(0,a)$ and then doubles until the return in $(a,2a)$. Its following step either returns or lies between $b_0$ and $4a$. In the latter case one more step lies between $2b_0-1=a$ and $8a-1<b_0$. For $\sqrt3$ and $\phi$, the first step for a negative sign followed by a nontrivial excursion lies above $b_0$. The phase evolves by $y\mapsto2y-1$ until the return in $(2b_0-1,b_0)$. The following phase is above $4b_0-3$ and below $2b_0-1$. For $\sqrt3$ one more doubling of a phase below $a$ is enough, since $2(4b_0-3)>a$ and $2a<b_0$. For $\phi$ at most three extra doublings suffice, since $8(4b_0-3)>a$ and $2a=b_0$. Endpoint equalities do not occur on these prescribed positive-integer orbits.

These bounds exclude arbitrary successive long gaps of the indicated incoming sign. They do not give a bound on the total time in large gaps, or uniform integrability of the gap distribution sampled at returns. Even the exact all-shift product gives no positive lower density of visits without a strict upper gap for its unweighted mean. An all-prefix bound on mean return gap, or a positive lower bound on the average of $W$, would supply the missing input. [GF-91 ground cover and discrepancy](../phase30/pi-factorial-algebraic.md#4-square-root-defects-pell-starts-and-the-orbit-of-1) · [GF-129 product and signed returns](../phase33/pi-quadratics.md#an-all-shift-geometric-mean-on-the-quadratic-orbits) · [GF-175 exact signed valuation](../phase35/classical-intersections.md#5-two-exact-refinements-for-quadratic-and-apéry-numerators)

**Paper proof of a phase-only control.** Put $x=\sum_{k\ge 2}2^{-k^2}$. The first $N$ shifts have $O(\sqrt N)$ ground visits for each of the three intervals. If the next 1 is $j$ positions away, the phase is between $2^{-j}$ and $(4/3)2^{-j}$, using the gaps of at least two digits between ones. Ground containment in $[1/8,7/8]$ restricts each visit to at most three shifts before its next 1. For all late markers the phase immediately before a 1 is near $1/2$ from above, giving infinitely many visits. The weight bound $W(y)\ll\|y\|$ and the geometric sum per marker give a total weight $O(\sqrt N)$, including an incomplete gap. Since $j=O(\sqrt n)$ at shift $n$ and the phases stay bounded away from 1, the terminal sine has logarithm $O(\sqrt N)$ in absolute value. This control therefore obeys the phase product and the bounded weight per excursion with zero return density. The integer quadratic norm identities are additional arithmetic requirements on the prescribed starts.

## G4. Three additional entries in the fixed roster

### BC-17. Reciprocal Euler denominators

**Paper proof.** The bound $|1/e-a/(mb^n)|>1/(3m^2b^{2n})$ for $1\le m\le b^n$ and all sufficiently large $n$ holds if $b$ has a prime factor in $\{2,5,7,11,13\}$. The reciprocal continued fraction is $[0;2,1,2,1,1,\ldots]$, so its large next quotients occur at the reciprocal convergents with denominators $A_k=P_{3k-2}$. The first such denominator is 3. The recurrence in F1 now starts with $A_0=1,A_1=3$, and its backward state is $(A_0,A_{-1})=(1,1)$. The odd-modulus product fixes this vector, so the sequence is periodic with step $M$ modulo every odd $M$. Each entry is odd, and the first periods modulo 5, 7, 11 and 13 contain no zero, as checked by the recurrence in the replay. The next-quotient estimate and Legendre's criterion apply to $1/e$ exactly as in F1. In each listed radix the true constant-run endpoint is at most $2u+O_b(1)$ after shift $u$, and the number of true transitions through $N$ is at least $\log_2 N-O_b(1)$ by iterating this bound. This applies to the true reciprocal digits. The proof uses no reciprocity rule for factorial source digits. [Baseline reciprocal information](../phase34/external-inputs.md#2-deductions-whose-inputs-are-published)

### BC-18. A paired factorial theorem for the actual expansion of e²

**Paper proof.** Use $S_i^{(2)}=\sum_{j\le i}2^j/j!$ and the upper tail proxy

~~~math
u_i^{(2)}=\frac{2^{i+1}}{(i+1)!}\left(1-\frac{2}{i+2}\right)^{-1}\qquad(i\ge1).
~~~

The tail lies strictly below this proxy and their ratio tends to one, by comparison to the first omitted term and the indicated geometric series. Take $K_i^{(B)}=\lfloor-\log_B u_i^{(2)}\rfloor-1$ in each radix $B$, with the same original stage convention as for $e$. The F2 sum bound for $b^r,b^s$ with $s\ge 2r$ becomes $(1-o(1))\log_2 N$ for the sum of strictly internal mixed counts on these actual sources of $e^2$. In particular it holds in $b,b^2$ for every integer $b\ge 2$.

The proof of F2 used four facts about the path. The clock is the floor of a common logarithmic proxy in each radix, the proxy has a relative error tending to zero, the updates are positive, and the gap is $\log_B i+O_B(1)$ with $K_i\sim i\log_B i$. They all hold for $u_i^{(2)}$. The rest of that proof uses a constant true run bound. Here $\mu(e^2)=2$ gives $v\le (2+\eta)u+O_{b,\eta}(1)$ for every fixed $\eta>0$. Trimming the marked-stage gap costs $O(\log v)$, which can be absorbed into an arbitrarily small increase in the factor $2+\eta$. Iteration and then $\eta\downarrow0$ give the claim.

For completeness, $\mu(e^2)=2$ follows directly from integer linear forms. Integrate $e^tP_j(t)$ from 0 to 2 with $P_j(t)=t^j(2-t)^j/j!$. Integration by parts gives $A_j e^2-B_j$ with integer endpoint coefficients, since the nonzero derivatives have order at least $j$ at either endpoint. The integral is strictly positive and at most $2e^2/j!$, and the coefficients are at most $3^j(2j)!/j!$ in magnitude. In the endpoint sum at zero all terms have sign $(-1)^j$. Hence $B_j$, and for large $j$ also $A_j$, have that sign. The ratios $B_j/A_j$ therefore alternate sides of $e^2$. Given a large comparison denominator $q$, take the least $j$ with $j!>36q$. Both integrals at $j,j+1$ are smaller than $1/(2q)$ since $e<3$, and at least one ratio differs from the comparison fraction. The numerator determinant gives an error at least $1/(2q|A_{j+\nu}|)$ for this choice, where $\nu\in \{0,1\}$. Stirling's formula gives $\max(|A_j|,|A_{j+1}|)\le q^{1+o(1)}$. Dirichlet's theorem supplies the reverse inequality for the exponent. As a separate application, the published Bugeaud–Kaneko–Kim theorem gives the true all-radix limsup word-complexity ratio at least $4/3$ for $e^2$ (**External input** for the complexity theorem). [Complexity theorem and provenance](../phase34/external-inputs.md#16-bugeaud-kaneko-and-kim-2026)

### BC-44. Cahen's constant at restricted denominators

**Paper proof.** For every fixed integer $b\ge 2$ there is an effective $c_b>0$ such that for all sufficiently large $n$, all $1\le m\le b^n$, and all integers $a$,

~~~math
\left|C-\frac{a}{m b^n}\right|>\frac{c_b}{m^2 b^{2n}}.
~~~

In particular every constant true run after shift $u$ ends by $2u+O_b(1)$, and there are at least $\log_2 N-O_b(1)$ true transitions through $N$. The unrestricted published exponent is 3. The determinant argument uses the exact denominators and the foreign prime support of the approximating path.

Let $s_0=2,\ s_{k+1}=s_k(s_k-1)+1$, and $C_k$ be the prefix of Cahen's alternating series through $k$. By the reduced-denominator formula in Phase 22, $D_k=\operatorname{den}(C_k)=\prod_{i<k,\ k-i\text{ odd}}s_i$. The Sylvester numbers are pairwise coprime. Thus the full $b$-supported part of $D_k$ is bounded by one integer $H_b$, the product of the supported parts of those finitely many $s_i$ divisible by a prime of $b$. The presence and index of such a factor for a fixed prime are decidable by the finite residue recurrence modulo that prime, and its valuation can then be computed. Also $D_kD_{k+1}=s_{k+1}-1$, so the alternating remainder has magnitude strictly below $1/(D_kD_{k+1})$. Put $R_k=D_{k+1}/D_k^2$. The same identity gives $R_kR_{k-1}=1+1/(s_k-1)$ for $k\ge 1$, and $R_0=2$. Since $s_k-1\ge 2^k$, it follows that $|\log R_k|\le \log2+1$ and $D_{k+1}<6D_k^2$.

Given $X=mb^n$, take the first index $k$ with $D_{k+1}>8H_b^2X$. For large $n$ it has $k\ge 1$, $D_k\le 8H_b^2X$ and $D_k>H_b\sqrt X$. Its part coprime to $b$ exceeds $\sqrt X\ge m$. Hence $a/X\ne C_k$. The determinant and remainder give

~~~math
\left|C-\frac{a}{X}\right|
\ge\frac1{D_kX}-|C-C_k|>\frac1{2D_kX}\ge\frac1{16H_b^2 X^2}.
~~~

Taking $m=b-1$ gives the constant-run cap by repeating the constant digit forever after the starting prefix. The cap implies the transition count by iteration. More generally a period-$d$ block after $u$, $1\le d\le u$, has length less than $u+2\log_b(b^d-1)+\log_b(16H_b^2)$ by taking $m=b^d-1$. This uses no ordinary irrationality-exponent estimate. [Cahen denominator formula and unrestricted exponent provenance](../phase22/classical-targets-and-recon.md#41-cahens-constant-csum_kge0-1ks_k-1064341054628833802618ldots)

### Other entries checked

- **BC-21.** In the path with quotients $1,2,3,\ldots$, the denominator recurrence gives parities $1,1,1,0$ repeating from index zero. Thus the direct unit argument for the unbounded-quotient Euler denominators does not apply at all indices. The Bessel ratio representation has two factorial series, and an approximate quotient does not have the additive stage updates used in F2. A quantitative bound on the radix-supported part of the exceptional denominators, or a direct carried comparison for the quotient, would address these separate issues. [Bessel representation and prescribed comparison](../../docs/atlas/expansions.toml) · [Prior compatibility scan](../phase35/classical-compatibility.md)
- **BC-31 and BC-32.** The fourth Euler convolution and the reciprocal Euler product do not inherit the window laws for the lower Euler powers. The needed quantities remain a carried cancellation estimate for the fourth convolution and a global bound on long-run mass for the partition constant. [Prior compatibility scan](../phase35/classical-compatibility.md#series-products-and-controls)
- **BC-42.** The reciprocal Fibonacci decomposition gives the algebraic multiplier $\phi^2$, whose powers do not align with a fixed integer radix. Its coefficient support does not supply a protected carry estimate on the requested integer-radix orbit. [Landau decomposition](../phase22/classical-targets-and-recon.md#42-reciprocal-fibonacci-constant-psisum_nge11f_n335988566624317755317ldots)
- **BC-50.** Ordinary upper discrepancy on the Stoneham product still needs the actual integral plateau residue gaps. The factorial and $2$-adic local estimates here provide no bound on those plateaus. [ST-35 and the product results](../../docs/results.md#st-35)

## Verification and evidence boundaries

Run `python3 -B scripts/phase36_classical_efg_sol.py`. The exact **Finite certificate** on Hail checked 640 Euler triples, 775 signed valuation resets, 896 guarded starts in eight radices, and 555 translated factorial stages with eligible carry and alignment guards. All 896 starts were excluded by their actual brackets. It verified 18 BBP and 10 Markov–Apéry crossing placements including the no-crossing case, 12,036 binary shell residues and 1,602 normalized difference residues. The quadratic replay checked 1,307 sign-dependent gaps and 36,315 signed blocks. It also checked 47 integer linear forms and 306 factorial endpoints for $e^2$, and 585 Cahen denominator comparisons. The replay uses integers or fractions. The asymptotic results use the written proofs and the identified published inputs. [Replay](../../scripts/phase36_classical_efg_sol.py)
