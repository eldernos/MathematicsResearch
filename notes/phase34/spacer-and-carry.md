# Power-radix word frequencies and digit-sum deficits

Two consequences of the Phase 33 arithmetic inputs extend to observation radices beyond the original statements. The spacer construction and grouped-carry inequality are inherited. The new conclusions concern positive word frequencies in power radices and intrinsic digit deficits across a two-parameter Lambert family.

## Word frequencies on aligned windows

Write a digit window as $[N,N+H)$, using positions starting at zero. An occurrence is complete if all its digits lie inside the window. Let $b\ge2$, $s\ge1$ and $B=b^s$. The canonical base-$B$ expansion of a real is obtained by grouping successive blocks of $s$ canonical base-$b$ digits. This includes the terminating convention at radix rationals, since a terminating base-$b$ expansion groups into a terminating base-$B$ expansion. In the binary case this identity is formalized as [wordAt_two_pow_eq](../../NormalityChecker/LambertDisjunctivity.lean#L1977).

Fix a length-$L$ word $u$ in radix $B$, with $L\ge1$. Write its base-$b$ encoding as a length-$sL$ word $w$, retaining leading zeros. Let $W$ consist of $s$ copies of $w$ with a single zero between consecutive copies. The copies begin at offsets $i(sL+1)$ for $0\le i<s$. The offsets run through all residues modulo $s$.

Given a complete occurrence of $W$ beginning at $p$ in $[sN,s(N+H))$, there is exactly one copy of $w$ at a multiple of $s$. Its aligned base-$B$ occurrence is complete in $[N,N+H)$. A fixed aligned occurrence is charged by at most $s$ occurrences of $W$, since its starting position and the copy index determine $p$. Consequently, if $C_b$ denotes a count of complete word occurrences, then

~~~math
C_b(W;sN,sH)\le s\,C_{b^s}(u;N,H).
~~~

The binary spacer and bounded-multiplicity count are already in GF-57. Its prefix count uses starts below a cutoff and allows a bounded endpoint term. The complete-window count above follows by applying the same association to occurrences that fit inside the window. [Existing spacer count](../../NormalityChecker/LambertDisjunctivity.lean#L2528) · [Real-valued bound](../../NormalityChecker/LambertDisjunctivity.lean#L2575)

**Positive lower frequency.** If every fixed word has positive lower prefix frequency in radix $b$, the same holds in every fixed radix $b^s$. The factors of $s$ cancel in the displayed count after normalization by the window lengths. Passing between complete occurrences and starts removes at most the word length minus one at the right endpoint. In the other direction, pad the base-$b$ word with zeros to a multiple of $s$ and demand the corresponding base-$b^s$ word. Its aligned starts form a positive lower fraction of the base-$b$ prefix after dividing that frequency by $s$. Thus the property for all words is equivalent in these radices.

**Moving-window application.** Fix $7/12<\alpha\le1$ and a target word $u$ in a fixed radix $B=2^s$. For $N^\alpha\le H\le N$ set the binary starting point to $sN$ and binary length to $sH$. Then

~~~math
(sN)^\alpha\le sN^\alpha\le sH\le sN.
~~~

The Phase 33 completed-word theorem for $W$ gives $C_2(W;sN,sH)\ge c\,sH$ with $c>0$ depending on $W$ and $\alpha$. Dividing by $s$ gives at least $cH$ complete copies of $u$, uniformly over all sufficiently late windows in the same exponent range. This includes $H=N$ at $\alpha=1$. Ordinary $E(2)$ and signed $E_+(8)$ therefore have positive lower frequency for every word in every fixed power-of-two radix, with the stated moving-window strengthening. The arithmetic input for the ordinary case is Mira Cult's theorem as independently reconstructed with published prime-sieve inputs. The signed arithmetic input is the Phase 33 extension. Uniform word frequencies and binary simple normality do not follow. The known signed nonnormality and base-256 simple nonnormality are consistent with positive lower frequencies. [Ordinary reconstruction](../phase33/mira-audit.md) · [Signed completion and endpoints](../phase33/signed-isolation.md) · [Signed classifications](../../docs/results.md#gf-66)

## Mean digits of the weighted squarefree Lambert family

**Theorem.** Let $b\ge2$ and $k\ge1$ be fixed integers. Define

~~~math
F_{b,k}=\sum_{n\ge1}b^{\omega(n)-kn}
=\sum_{m\ge1}\frac{\mu(m)^2(b-1)^{\omega(m)}}{b^{km}-1}.
~~~

Here $\omega(n)$ counts distinct prime factors and $\mu$ denotes the Möbius function. The upper mean of the base-$b$ digits of $F_{b,k}$ is strictly less than $1/k$. In particular, if $1/k\le(b-1)/2$, the number is simply nonnormal in every radix $b^s$, $s\ge1$. The eligible parameters are all $k\ge1$ for $b\ge3$ and all $k\ge2$ for $b=2$. The condition leaves $F_{2,1}$ outside the simple-nonnormality conclusion.

The second series identity follows by summing the nonnegative geometric series first over divisors of $n$. Every squarefree divisor chooses a subset of the distinct prime factors of $n$, so the sum of its weights is $(1+(b-1))^{\omega(n)}$. The two series converge since $\omega(n)\le\log_2 n$.

Put $q(n)=kn-\omega(n)>0$ and $A_j=\#\{n:q(n)=j\}$. For $n\ge4$ the bound $\log_2 n\le n/2$ gives $q(n)\ge n/2$. Hence $q(n)=j$ forces $n\le\max(3,2j)$ and $j\le kn\le j+\log_2(\max(3,2j))$. This gives $A_j=O_k(\log(j+2))$. Similarly every $n\le N/k$ has $q(n)\le N$, and the sources with $q(n)\le N$ lie below $(N+\log_2(\max(3,2N)))/k$. In particular,

~~~math
\sum_{j=1}^N A_j=N/k+O_k(\log(N+2)).
~~~

With $c_j=\lfloor\sum_{t>j}A_t b^{j-t}\rfloor$, the canonical digit $d_j$ at position $j\ge1$ satisfies $A_j+c_j=d_j+b c_{j-1}$. This follows by splitting $\lfloor b^j F_{b,k}\rfloor$ into the finite integer contribution and its remaining tail floor, then subtracting $b\lfloor b^{j-1}F_{b,k}\rfloor$. Thus $c_0$ includes the integer part, and $c_N=O_{b,k}(\log(N+2))$ by the geometric tail bound with $A_t=O_k(\log(t+2))$. Summing the carry recurrence gives

~~~math
\sum_{j=1}^N d_j=\sum_{j=1}^N A_j-(b-1)\sum_{j=0}^{N-1}c_j+c_N-c_0 .
~~~

Use GF-117 with multiplicity $b$ on $(X/2,X]$, where $X=\lfloor N/k\rfloor$. For all sufficiently large $N$ it gives at least $\gamma X$ pairwise source-disjoint groups, for some $\gamma>0$. All their arrivals are at columns at most $N$. If $g_j$ groups land in column $j$, then $A_j\ge b g_j$ by source disjointness, and $c_{j-1}\ge\lfloor A_j/b\rfloor\ge g_j$. This pays for the groups even when several share a column. Therefore the sum of digits is at most $N/k-(b-1)\gamma X+O_{b,k}(\log(N+2))$. There is a fixed $\delta_{b,k}>0$ with prefix mean at most $1/k-\delta_{b,k}$ from some prefix onward. The result uses ordinary counts on every sufficiently large scale. It gives neither a numerical asymptotic gap nor an explicit onset from the existing collision theorem. [Many-source arithmetic proof](../phase33/e-star.md#arbitrary-fixed-multiplicity-and-a-base-three-application) · [Finite grouped-carry inequality](../../NormalityChecker/LambertTransitionWindows.lean#L656)

### Digit-sum and discrepancy in the power radices

Let $B=b^s$ and give a radix-$B$ digit $a$ the weight $S(a)$ equal to the sum of the digits in its length-$s$ base-$b$ encoding. The sum of these weights along a prefix of $M$ radix-$B$ digits is exactly the sum of the first $sM$ radix-$b$ digits. Simple normality in radix $B$ would give mean weight $s(b-1)/2$. Thus the base-$b$ deficit excludes simple normality simultaneously in all these radices.

One also gets a quantitative lower discrepancy bound relative to the unspecified arithmetic gap. Along $a=0,\ldots,B-1$, a positive jump of $S(a)$ occurs exactly when the increment of $a$ carries no digit. Each positive jump has size one. An increment across $r\ge1$ trailing digits $b-1$ instead has size $1-r(b-1)\le0$. Therefore the superlevel sets $\{S\ge t\}$, $1\le t\le s(b-1)$, have altogether $(b-1)b^{s-1}$ interval components when viewed as unions of canonical digit cells in $[0,1)$. Indeed $S(0)=0$, and each positive jump opens a component for one threshold. Estimating empirical excess or deficit on each component by the extreme interval discrepancy $D_M(F_{b,k};B)$ gives

~~~math
\liminf_{M\to\infty}D_M(F_{b,k};b^s)
\ge\frac{s}{(b-1)b^{s-1}}
\left(\frac{b-1}{2}-\frac1k+\delta_{b,k}\right).
~~~

This estimate is useful when the expression in parentheses is positive. It is a bound on digit-sum weight in radix $B$. It does not require a bound on the numerical mean value of a single radix-$B$ digit.

## Verification scope

The arithmetic word and collision hypotheses are written proofs. The finite binary spacer and grouped-carry consequences are inherited formal statements. The explicit moving-window accounting, infinite-tail estimate, and power-radix digit-sum classification are written deductions here. The Hail replay checks 336 complete spacer windows, 28 digit-sum layer counts and 2,240 carry recurrences on exact rationally enclosed prefixes. These finite checks exercise the mechanisms used in the proofs. [Exact script](../../scripts/phase34_spacer_carry.py)
