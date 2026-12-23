# Phase 87 substantive repair recheck

**Verdict — the short-denominator proof and both quadratic examples pass. The five-digit period exclusion passes as a finite certificate.** The improvement to every fixed $0<\kappa<1$ remains **Conditional** on the prime-part denominator estimate. The general circular-arc application still needs an explicit tail guard at arbitrary cuts. Replay matches the committed LF fixture byte for byte on Hail.

I read [AGENTS](../../AGENTS.md) and the [dispatch](../../docs/phase87-dispatch.md) at `11b972675c62df8627d24d22b28bee07d26ae250` (tree `b3d3adf1200dab658efdb706cede1e25afb213f2`) and compared it with `77c2d48031be443c362c4f8c133a0fe3d50704f9` (tree `d3008ff09971497d815854becea44bda5f607d49`) and that commit's parent. This is a targeted model recheck of the repairs. Cross-model review is not independent human peer review.

## D · Earlier denominator and the terminal step

Use $y_n=\|2^nx\|$, the exclusive end $T=t+1$ of a miss interval and the notation of [ShortDenominator](../../notes/phase87/Transfer/ShortDenominator.md). The retained sample at index $v$ has a right predecessor at each earlier depth. At spacing $u=2^i$ these predecessor steps subtract $u-1$ in all, so $q=v-u+1\ge p$. Composing the predecessor maps $H_b(z)=f+d_bz/b$ gives the increasing affine $L_i$, with slope $2D_i/b$, $L_i(f)=1-D_{i+1}$ and $L_i(h)=2c_r$, where $b=2^u$, $f=b/(b+1)$ and $h=h_b(r-i)$. The integer numerator exists because $(b+1)c_i$ is integral by the odd product formula. Replacing $y_q$ by $c_i$ with the original sign and nearest integer gives exactly

~~~math
Q=2^q(b+1)=2^v(2+2/b)\le3\cdot2^v,\qquad
|x-P/Q|=2^{-v-1}D_i|z-f|,\qquad v_2(Q)=q.
~~~

Retain this possibly unreduced representation. All denominators used are within the stated cutoff. At a terminal right sample $w$ at index $l$, unfolding at the retained index and folding one original step gives $2y_{l+1}=1-2D_i(w-1/2)$. On the right, $L_i(F_b(w))$ has the same value at $f$ and the same slope $-2D_i$. Hence if $l<t$, both $w<h$ and $F_b(w)<h$ hold. At full depth $h=f$, which makes those inequalities impossible together. At smaller depth, $h-f=d_bh_{b^2}(r-i-1)/b<d_b/b$. Using $F_b(w)-f=-b(w-f)$ yields

~~~math
-d_b/b^2<w-f<d_b/b.
~~~

The negative side is essential. At $x=29/73$, $r=2$, $p=0$, $t=2$, the folded values are $58/73,30/73,60/73<14/17$. The depth-one terminal sample is $56/73<4/5$ at $l=1<t$. A fresh exact-fraction Hail control reproduced the [D-boundary](D-boundary.md) counts below, equal and above $f$ for $l<t$. With odd denominators through 55 it gave $0,534,82$, and with all denominators through 73 it gave $11,2198,288$. It checked the two-sided bounds throughout the same numerator, depth and prefix ranges. When $l=t$, the surviving right sample gives $|w-f|\le d_b/2$ and the deadline needs just one more original step. When $l<t$, $|w-f|<1/b$ pays for the whole final spacing even though the sample at $l+u$ is unavailable.

**Conditional.** Under $|x-P/Q|>2^{v_2(Q)}Q^{-2-\eta}$, write $\lambda=1+\eta$. The lower bound at a right start $v$ is greater than $3^{-2-\eta}2^{-\lambda v-u+1}$. A return after $m$ right samples has error at most $2^{-v-1-um}$, giving $v+um<\lambda v+u+(2+\eta)\log_2 3-2$. If $l<t$, the terminal bound gives the same charge on $l+u$ and $T\le l+u$. If $l=t$, expanding through $m-1$ steps and adding one time unit fits within $\lambda v+u+5$. At full depth use $T=v_r+1$. The root dyadic estimate bounds the initial left run in terms of the fixed admissible $p$. Padding the recursion gives $T\le O_{p,\eta}(\lambda^r)+(2^r-\lambda^r)/(2-\lambda)$. Fix $0<\kappa<1$, then take $0<\eta<1-\kappa$ and the least dyadic $s=2^r\ge\kappa N/2$. For large $N$, $s<\kappa N$ and the bound is at most $\kappa N/(1-\eta)+o(N)<N$. The strict product gap $0<\theta-c_r<2^{-2s}$ gives the strict one-sided target with tolerance $2^{-\kappa N}$, including equality in $2s\ge\kappa N$. This recheck uses the unrefereed estimates in [Sources](../../notes/phase87/Transfer/Sources.md) as premises. The argument gives every fixed coefficient below one.

## D · Quadratic bounds and moving examples

For the quadratic bound $c/Q^2$, put $a=\log_2(1/c)$ and $B=\log_2(9/(2c))$. Root doubling bounds the first right start by $2p+a$, and an all-left interval already satisfies $T\le2p+a$. At a return compare $c2^{-2v}/9$ with $2^{-v-1-um}$ to get $v_{i+1}\le2v_i+B$. At a terminal run compare with the same error bound using $m-1$ steps to get $l\le2v_i+B$. Thus $v_i\le2^i(2p+a+B)-B$. For an early termination $T\le l+u$, and at depth $r$ use the singleton and $T\le v_r+2^r$. This gives $T\le2^r(2p+a+B+1)$ independently of the conditional terminal repair. For $\sqrt2$, $c=1/4$ follows from $|2Q^2-P^2|\ge1$ and $|\sqrt2+P/Q|<4$ for approximation error below one. For $p=0$, $2p+a+B+1=3+\log_2 18<8$. The largest dyadic $s\le N/8$ exists at $N=8$ and satisfies $N<16s$. A miss through $N-1$ contradicts $T<8s\le N$, and $2s>N/8$ gives the claimed tolerance. The hit has $y_n\ge c_r\ge1/3$, so the exact identity $\|3\cdot2^nx\|=3y_n-1$ supplies the simultaneous inequality. This example permits $n=0$, which already exceeds $\theta$ for $\sqrt2$. The uniform estimate with any fixed admissible starting cutoff is the substantive short-denominator conclusion.

The distinct [Boundary](../../notes/phase87/Transfer/Boundary.md) example requires a growing start. With $h=\lfloor\log_2N\rfloor\ge11$, choose the greatest $s=2^r$ with $12hs\le N$. It exists since $12h\le2^h$ and satisfies $r\le h$ and $N<24hs$. For the chapter's $L=2$, $23+4L=31\le3h$. Its quadratic deadline at $p=h$ is strictly below $12hs$ since $4h+31+5r\le12h$ and the deadline subtracts four. Therefore $h\le n<N$, and $2s>N/(12h)$ gives the strict target with tolerance $2^{-N/(12h)}$. The updated Boundary cross-reference correctly retires the fixed-start open question. The earlier Lean replay is recorded in D-boundary. This recheck reconstructed the implication from its stated deadline.

## B · Exhaustive finite period exclusion

The word occupies positions $S+1$ through $S+4128$, with $S=4{,}562{,}537$. Its last five digits begin at $S+4124$. For each $1\le h\le4096$, the copy beginning at $S+4124-h$ fits within the word. When $L\le S+4123-h$, all its positions lie strictly after the preperiod. Periodicity forces equality at all five positions, including overlapping copies and terminating expansions. Both programs certify a mismatch at each shift, so the full uniform exclusion is $0\le L\le4{,}566{,}660-h$. The finite result leaves the natural-order sum unclassified.

The main checker floors 665,097 scaled terms using decimal scale $10^{4144}$, adds one error unit for each of 665,095 nonzero remainders and allows two units for the omitted tail. The reverse checker independently uses a full sieve, an exact rational sum over 1,242 future slots and a binary scale $2^{13760}$. Both certify a single 4,128-place word with SHA-256 `730ade8b30b9105a840e857b6ebeba4f7f69463c7ca7333c7046a759e124eb17`. The [B-check](B-check.md) rounding correction is present in the proof and already held in the code. The `increment` docstring still describes rounding by nonzero residue, an editorial mismatch. The remainder, including exact division at nonzero residue, controls the ledger.

The [B-arcs](B-arcs.md) strict first-prime guard was added to the run. For §4's extension to arbitrary strings, the exact congruence holds with the actual terminal value $z$. A necessary test using the relaxed interval $(1/b,1)$ requires that actual value to lie in it. The note specifies that interval for the free variable but still needs the guard explicitly when using it at an arbitrary cut. A cut just before prime 5 in base 5 yields a tail greater than $1+1/35$. The large-class proof and the stated finite witnesses lie within the guarded domain.

## A, E and F · Repairs against the review findings

- [A-sharp](A-sharp-review.md) and [A-blind](A-blind.md). The integer charges use $C_i<A_i+1$. At depth two, $8<4259571/524288<16$ gives $3<C_2<4$, so the integer increment over $6v$ is at most three and the modulus four removes it at $v=E_2$. The written $C_i<3$ is confined to later depths. The true remainder exponents $2^m$ are separated from the geometric majorant $2m$. The strict $6^{r+1}p$ deadline uses the integer envelope, and the logarithm integral is explicitly a PNT specialization with its neighborhood estimate.
- [A2-interpolation](A2-interpolation.md) and [Frequency](../../notes/phase87/Visits/Frequency.md). The positive integer $T$ makes integral weighted-degree clearing valid. Local membership on the unique reduced component justifies tangency of the fixed-$Y$ translated arc. The ample-class citation and the ordinary Rees algebra pushforward identify the reviewed results, and the exception set explicitly ranges over positive integer shifts. These changes preserve the interpolation conclusion under its stated margins.
- [E-direct](E-direct.md), [E-linear](E-linear.md) and [Separation](../../notes/phase87/Separation/README.md). Clamping a negative gap exponent to zero gives $\delta=2^{-\beta}\le1$. Then the subtraction estimate is at most $2\varepsilon(1+S)\delta^{-2}$ and the printed bit budget makes it strictly less than $2^{-t}$ while keeping $\varepsilon\le\delta/2$. The oscillatory integral now includes the variation term $(b^2-a^2)/(2\pi|C|)$ in addition to the two boundary contributions. The Early guard follows from $22\cdot64=1408>1215$ and positive later terms. The scope of the separation results is unchanged.
- [F-check](F-check.md) and [Reconstruction](../../notes/phase87/Reconstruction/README.md). For every integer pair, $3(a-b)-2\equiv1\pmod3$. The nine pairs tested by the checker cover all pairs modulo three. The note now gives the congruence and specifies the LF Git fixture.

## Hail replay receipt

On Hail, Linux `7.0.0-43-generic` x86_64, Python `3.14.4`, I streamed the three raw Git blobs at `11b97267` into fresh scratch and ran the following with exact byte comparison. All four commands exited zero and had empty stderr. Both reverse runs had empty stdout. Source and fixture hashes were unchanged by the run.

~~~sh
python3 -I -B checker.py > checker.normal
python3 -I -B -O checker.py > checker.optimized
cmp expected.txt checker.normal
cmp expected.txt checker.optimized
cmp checker.normal checker.optimized
python3 -I -B reverse.py > reverse.normal
python3 -I -B -O reverse.py > reverse.optimized
test ! -s reverse.normal
test ! -s reverse.optimized
~~~

| Artifact | SHA-256 |
| --- | --- |
| `checker.py` | `b96077b9a3135b5a88e1fbba9ef57ec033f69c28ff167939956e1b8b51043bee` |
| `reverse.py` | `d31c320f12f25bc51735ed4eaa0679542e6400d2cf279442a189a2948624137f` |
| `expected.txt` and both main outputs | `b62d17ef230d72c815ada5215038f20df7bd21411d295913aab483ad09b759f3` |
| Both reverse outputs | `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` |

The first transfer used `git archive` from Windows, whose CRLF fixture failed raw `cmp` at byte 56. Both raw Git fixture blobs contain 67 LF endings and zero CRLF endings. A line-ending-aware comparison passed in both modes and the fresh raw-blob replay above passed exact comparison. Exporting via `git cat-file blob` reproduced the documented Linux fixture from this Windows host.
