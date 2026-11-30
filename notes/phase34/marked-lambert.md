# Completed binary words in stretched Lambert series

**Theorem (Paper proof using published analytic inputs).** Fix an integer $k\ge1$, a nonempty binary word $w$ of length $\ell$, and $7/12<\alpha\le1$. For each of

~~~math
E(2^k)=\sum_{r\ge1}\frac1{2^{kr}-1},\qquad
E_+(2^k)=\sum_{r\ge1}\frac1{2^{kr}+1},\qquad
E_{\rm odd}(2^k)=\sum_{r\ge1,\ r\ {\rm odd}}\frac1{2^{kr}-1},
~~~

there is a constant $c>0$ such that every sufficiently late window of integral length $N^\alpha\le H\le N$ immediately after binary place $N$ contains at least $cH$ occurrences of $w$ wholly inside the window. This includes ordinary $E(4)$, signed $E_+(2)$ and $E_+(4)$, and stretches with repeated prime factors. In particular every fixed binary word has positive lower prefix frequency in all three families.

The same window assertion holds for the squarefree-index $E^*(2^k)=\sum_{r\ge1}\mu^2(r)/(2^{kr}-1)$ for each word with at most one 1. The proof for a single 1 uses an exact left endpoint and a nonnegative residual of controlled size.

Mira Cult's unrefereed public claim 0002 proves the ordinary $k=1$ assertion. Phase 33 reconstructed the marked estimates with a different prime-bank cutoff and deduced the signed $k=3$ case. The proof below reuses the reconstructed short-interval prime progression and sieve estimates, with a new cofactor family and coefficient comparison. The published inputs are the Huxley–Iwaniec range as printed on pp. 529–530 of Perelli–Pintz–Salerno, the upper-bound sieve and standard elementary prime estimates. The separate Phase 33 cross-model review pertains to that reconstruction and its signed case. Cross-model review is not independent human peer review. [Claim 0002 at commit 149831943806a656c9efaa14cacbd9c915b2a2ba](https://github.com/Mira-Cult/math/blob/149831943806a656c9efaa14cacbd9c915b2a2ba/notes/number-theory/normal-numbers/0002-erdos-borwein-positive-word-density.md) · [Pinned proof files](https://github.com/Mira-Cult/math/tree/149831943806a656c9efaa14cacbd9c915b2a2ba/notes/number-theory/normal-numbers/erdos-borwein-positive-word-density) · [Published progression estimate](https://www.numdam.org/item/ASNSP_1984_4_11_4_529_0.pdf) · [Phase 33 reconstruction](../phase33/mira-audit.md) · [Independent Phase 33 review](../phase33/reviews/mira-signed.md)

## A fixed cofactor with arbitrary prime powers

Fix positive integers $A,M$ with each prime dividing $A$ also dividing $M$, and a fixed nonnegative integer $h$. Work in physical binary positions $N<n\le N+H$ and set $T=\log\log N$. Choose $\theta>0$ with $\theta<\alpha/4$ and $(\alpha-\theta)/(1-\theta)>7/12$. The proposed incidences are

~~~math
b=Am\le N^\theta,qquad \mu^2(m)=1,qquad (m,M)=1,qquad
j_0=\omega(m)+h,qquad n=bp-j_0,
~~~

where $p$ is prime. Clip at $j_0\le C T$ for a large fixed $C$. Choose $J=\lceil C'T\rceil$ with $C'\ge\max(C,10)$. The prime interval has height $X\asymp N/b$ and length $Y=H/b$. Uniformly $Y\ge X^{a_1}$ with a fixed $a_1>7/12$, allowing a small slack in the exponent. The translated short Bombieri–Vinogradov estimate in the reconstruction applies on this range, including the modulus-one prime count. In particular $p>b$ for large $N$, and it is the unique prime greater than $\sqrt{bp}$. The forms at unmarked columns are the same stripped affine forms

~~~math
s=n+j=bp+j-j_0,qquad g=(b,j-j_0),qquad
s/g=(b/g)p+(j-j_0)/g .
~~~

They are primitive for $j\ne j_0$. Tests at primes dividing the stripped slope are ineligible. If a prime greater than $J$ hits two different stripped offsets, it divides the difference of the offsets, since it cannot divide either gcd $g$ at those offsets. Thus the single-label property of the later banks persists. Primes dividing $b$ are excluded in the Gaussian lower-variance calculation, at the existing cost $O(\log T)$ in reciprocal-prime mass. This bound follows by splitting at $(\log N)^2$ and using $b\le N^\theta$. The bounded-order tests on prime powers, bank exponent budgets and uniform envelope in the reconstruction apply to these forms. They use primitivity, the shift bounds and $b\le N^\theta$. They allow any fixed $A,M,h$ above. [Weighted bank comparison](../phase33/mira-audit.md#weighted-prime-counts-with-a-polynomial-terminal-cutoff)

Let $F(n)$ count the incidences and use the unweighted incidence measure, under which each pair $(m,p)$ receives equal mass. For $d_M=\zeta(2)^{-1}\prod_{q\mid M}q/(q+1)$, squarefree harmonic summation gives

~~~math
\sum_{m\le x,\ (m,M)=1}\frac{\mu^2(m)}{m}=d_M\log x+O_M(1).
~~~

Indeed the squarefree indicator is the sum of $\mu(d)$ over $d^2\mid m$. Counting coprime integers in the resulting sums gives count $d_M x+O_M(\sqrt x)$, followed by partial summation. Using the modulus-one estimate and then integrating against $1/\log(N/(Am))$ gives

~~~math
\lambda=\mathbb E_n F(n)\longrightarrow
\lambda_\infty=\frac{d_M}{A}\log\frac1{1-\theta}>0.
~~~

The clipping costs $o(1)$ by the squarefree harmonic exponential moment, bounded by the Euler product $\prod_{q\le N^\theta}(1+z/q)\ll_z(\log N)^z$ for fixed $z>1$ and then large $C$. Individual $m$ have normalized mass $O_{A,M,\alpha,h}(1/(m\log N))$. Uniformly for squarefree $d$, the total mass of $m$ divisible by $d$ is $O_{A,M,\alpha,h}(1/d)$ by the harmonic upper bound on multiples. This last upper bound concerns the ambient incidence measure. The avoidance denominator will be bounded for each cofactor separately.

The incidence second moment is bounded. To verify the dependence on $A,M,h$, write two cofactors as $A g_0 m_1, A g_0 m_2$ with $g_0=(m,m')$ and $(m_1,m_2)=1$. For distinct incidences at the same $n$ the difference $D_0=\omega(m_1)-\omega(m_2)$ is nonzero and $A g_0\mid D_0$, $|D_0|\le CT$. Equal offsets would force identical incidences by uniqueness of the large prime. The two affine prime variables have slopes $m_2,m_1$ on an integer parameter interval of length $H g_0/(Amm')+O(1)\gg_A N^{\alpha-2\theta}$. The upper-bound sieve in Phase 33 gives this length times $O_\alpha((\log N)^{-2})$ with the local correction $\prod_{q\mid m_1m_2D_0/(A g_0)}(1+C_0/q)$ for a fixed $C_0$. The determinant factor expands over squarefree $d\mid D_0/(A g_0)$, hence $g_0d\le CT$. The slope factors give squarefree harmonic weights $\prod_{q\mid m_i}(1+C_0/q)/m_i$. Their Euler majorants may drop the restrictions from $M$ and mutual coprimality. Omitting $q\mid g_0$ still leaves variance $\asymp T$ for the difference of their independent divisor counts, since $g_0\le CT$. Its probability of divisibility by $g_0d$ is $O((g_0d)^{-1}+T^{-1/2})$ by the same character bound. The Euler normalizers are $O(\log N)$ each. The normalized off-diagonal sum is thus bounded by a constant times

~~~math
\sum_{g_0d\le CT}
\frac{\mu^2(d)C_0^{\omega(d)}}{g_0d}
\left(\frac1{g_0d}+\frac1{\sqrt T}\right)=O(1).
~~~

In the probability majorant one admits zero difference only after keeping the restriction $g_0d\le CT$. The first term converges. The second is bounded by $T^{-1/2}$ times a fixed power of $1+\log T$. Including the diagonal gives $\mathbb E_n F^2\le B_2$ for some fixed $B_2$. [Original incidence calculation](https://github.com/Mira-Cult/math/blob/149831943806a656c9efaa14cacbd9c915b2a2ba/notes/number-theory/normal-numbers/erdos-borwein-positive-word-density/fixed-word-incidences.md) · [Reconstructed second moment](../phase33/mira-audit.md#affine-prime-incidences-in-the-physical-window)

## The complementary terms on the retained event

Suppose the target series is $\sum_{r\ge1}a(r)2^{-kr}$ with integer coefficients. Write $B(s)=a(s/k)$ when $k\mid s$ and $B(s)=0$ otherwise. For $B(s)\ne0$ put $V=v_2(\tau(s))$ and $D(s)=\Omega(s)-\omega(s)$. The sufficient comparisons, with a fixed constant $K$, are

~~~math
|B(s)|\le\tau(s),\qquad
|v_2(B(s))-V|\le D(s)+K,\qquad
\log_2|B(s)|\le V+2D(s).
~~~

The last inequality follows from the first and $\log_2(\tau(s)/2^V)\le2D(s)$, by the bound $\log_2(e+1)\le2(e-1)$ for prime exponents $e\ge2$. We read at shift $t=n-1$. All terms at $s<n$ are integral and at $s=n+j$ the phase is $B(s)2^{-j-1}$. For $j\ne j_0$, its chord cost is $|\exp(2\pi i B(s)2^{-j-1})-1|$. If the coefficients are all nonnegative powers of two or zero, we can instead bound the nonnegative fractional part of each term. In either case a zero coefficient has zero cost. If the two-adic order of the term is nonnegative, its cost is zero. If its magnitude is at most $\epsilon$, its cost is at most $2\pi\epsilon$ in either estimate.

For fixed large $W$ use the central strip $I_b=\{0\le j\le J:j\ne j_0,\ |j-T|\le L\sqrt T\}$ with $L=e^{20W}$. Use the same truncated distinct-prime count $U_j$ of $s/g$, bank deficit $b_j=j+1-U_j$, and avoidance event $\mathcal A_b=\{|b_j|>W\text{ for every }j\in I_b\}$ as in Phase 33. The denominator is uniformly $\Pr_b(\mathcal A_b)\ge P_0/2$ on the actual prime interval for each $b$, with $P_0\ge e^{-4W}$. Here $\Pr_b$ is the ordinary prime measure conditional on the cofactor. Deleting the one designated offset changes the central Gaussian mass sum by $o(1)$ uniformly. The lower bound comes from the same finite Bonferroni estimates. In the marked upper bound at a specified $b_j$ outside the forbidden interval, that coordinate already avoids the event, so only that coordinate is deleted from the Bonferroni product. The marked main term retains the factor $P_0$.

For completeness, the polynomial majorants for these costs stay within the same order of tests. Let $G=\Omega(g)$. Away from the same exceptional prime powers let $P$ count the supplementary large primes through $X^\eta$, and let $R'$ count the tested repeated powers in $s/g$. The reconstruction gives $|V-U_j|\ll 1+G+P+R'$ and $D(s)\le G+R'+O(1)$, charging primes above $X^\eta$ by their bounded total multiplicity. The displayed coefficient comparisons give a central cost bounded by a constant depending on $K$ times

~~~math
2^{-|b_j|/2}+\frac{(1+G)^2+P^2+(R')^2}{b_j^2}\qquad (b_j\ne0).
~~~

If the deficit is negative and larger in magnitude than twice the order error, the phase is integral. If the deficit is positive and exceeds twice the magnitude error, the term is geometrically small. Otherwise the quadratic mark pays the bounded cost. Bounded-order supplementary tests are therefore sufficient even for coefficients of either sign. Their comparator mass is $O((1+G)^2+1+\log^2(W+2))$. Exceptional prime powers have negligible total cost by the same uniform integer-progression count in the prime intervals.

The gcd summation works with arbitrary exponents in $A$. Indeed, $g$ divides $Am$, so $G\le\Omega(A)+\omega((m,j-j_0))$. Expand $(1+G)^l$ for $l=2,4$ by a positive upper sum supported on squarefree divisors $d$ of $(m,j-j_0)$ with $\omega(d)\le l$. The fixed $\Omega(A)$ costs a constant. For each $m$ sum on the stride $j\equiv j_0\pmod d$ first, which forces $d\le J$ because $j\ne j_0$. The translated Gaussian stride bound is $O(1/d+T^{-1/2})$, and the constant weight $T^{-1/2}$ on the strip has stride bound $O(L/d+T^{-1/2})$. Then apply the $O(1/d)$ incidence bound on $d\mid m$. The main sum with $1/d^2$ converges and the error with $T^{-1/2}/d$ vanishes. Consequently the central marked numerator on $\mathcal A_b$, averaged over the cofactors, is

~~~math
O\left(P_0\frac{1+\log^2(W+2)}{W}\right)+o_{N;W}(1)
~~~

for $W<|b_j|\le e^{50W}$, summed over sites and deficits. For larger $|b_j|$ the unconditional one-coordinate bound and the same summable weights give $O(e^{-30W}(1+\log^2(W+2)))+o_{N;W}(1)$. These are the quadratic marked numerator estimates from Phase 33 with the preceding stride calculation. Their proof uses the uniform short-interval prime comparison with the marks included, rather than a density calculation for cofactors after avoidance. [Conditional marked estimates](../phase33/mira-audit.md#conditioning-on-the-same-event-in-both-counts)

For the exterior strip, put $R_0=D(s/g)$ and $y=j+1-V$. A bound valid for both signs of $y$ is a geometric cost $O_K(2^{-|y|/2})$ plus a bounded cost on $1+G+R_0\ge c_K |y|$ with $c_K>0$. Use the Phase 33 true-valuation envelope with its own fixed cutoff independent of $W$. At $V=O(T)$ this gives a per-deficit bound

~~~math
\frac{O_K((1+G)^4)}{\sqrt T\big(1+(j+1-y-T)^2/T\big)}
\left(2^{-|y|/2}+\frac1{1+y^2}\right)
~~~

up to the exponentially small additive comparison errors in $t'=\log\log X$. There are $O(T^2)$ site and valuation pairs after the clip. The higher $V$ are negligible since $F(n)\le J+1$, $\tau(s)\ge 2^V$, and the mean of $\tau(n+j)$ over physical starts is $O(\log N+\sqrt N/H)$ by counting divisor pairs. In the first sum over $j$ on the divisor stride, the exterior envelope is $O(1/(Ld)+T^{-1/2})$ for $|y|\le L\sqrt T/2-O(1)$ by its tail integral. For larger $|y|$, sum the full stride bound $O(1/d+T^{-1/2})$ against the summable deficit weights. The incidence average with $d\mid m$ gives total exterior cost $O_K(1/L)+o_{N;W}(1)$. Finally the real far tail for $j>J$ is bounded using $|B(s)|\le\tau(s)$. The divisor-pair mean through $j=3\log_2 N$, the bound $\tau(n+j)\le n+j$ beyond this, and $F(n)\le J+1$ give $o(1)$ in the incidence measure. The same far-tail bound pays the sum of positive fractional parts when that cost is used. [Exterior and far-tail comparison](../phase33/mira-audit.md#the-sites-outside-the-central-band)

Average the per-cofactor denominator to obtain $\Pr(\mathcal A)\ge P_0/2$ in this incidence family. Dividing the preceding numerators by it gives the conditional mean total cost

~~~math
O\left(\frac{1+\log^2(W+2)}{W}+e^{-16W}
       +(1+\log^2(W+2))e^{-26W}\right)+o_{N;W}(1),
~~~

where constants may depend on the fixed parameters. The cofactor $A$ already contains the full stretch. The upper numerators can discard every unneeded $s\not\equiv0\pmod{k}$ because all costs are nonnegative. The uniform denominator and the incidence mass limit apply directly to the family with the required prime powers.

## Exact midpoints and coefficient comparisons

Let $u$ be the value of $w$ as an $\ell$-bit integer. In the three cases below take $h=\ell+1$, $A=kq^a$ with the specified $q,a$, and $M=2kq$. The selected source is $r_0=bp/k=q^a mp$. The prime $p>b$ is distinct from every prime in $m$ and from the fixed primes for large $N$. At shift $t=n-1$ the marked column is $kr_0-t=j_0+1=\omega(m)+\ell+2$.

- **Ordinary.** The coefficients are $a(r)=\tau(r)$. Take $q=2$ and $a=2u$. The marked coefficient is $(a+1)2^{\omega(m)+1}$.
- **Signed.** Expanding each reciprocal as an alternating geometric series gives $a(r)=\sum_{d\mid r}(-1)^{d-1}$. For $r=2^e v$ with $v$ odd this is $(1-e)\tau(v)$. Take $q=2$ and $a$ the even least nonnegative residue of $-2u$ modulo $2^{\ell+1}$. The marked coefficient is $(1-a)2^{\omega(m)+1}$, which is nonzero. Negative coefficients are interpreted modulo one after division by $2^{j_0+1}$.
- **Odd-index.** The coefficients are $a(r)=\tau(r/2^{v_2(r)})$, by summing over odd divisors. Take $q=3$ and $a=2u$. Since $m$ and $p$ are odd, the marked coefficient is $(a+1)2^{\omega(m)+1}$.

In each case the marked phase is $(2u+1)/2^{\ell+1}$ modulo one. In particular the signed case uses the congruence $1-a\equiv2u+1\pmod{2^{\ell+1}}$. The formulas also apply to $u=0$ and $u=2^\ell-1$. The physical shift $n-1$ is common to these three constructions. For $k=3$ the signed Phase 33 choice instead placed 3 inside the squarefree variable, so its $j_0$ was larger by one for the same selected source and it read at shift $n$. Both choices read at physical shift $3r_0-\omega(m)-\ell-2$ with $m$ coprime to 3.

To prove the coefficient comparisons at every other column, set $s=kr$ and let $e_q=v_q(r)$, $f_q=v_q(s)\ge e_q$. For the ordinary, signed (in absolute value when nonzero), and odd-index families the factor of $|a(r)|$ at $q$ is one of $e_q+1$, $|1-e_q|$ at 2, or 1 at 2. Each nonzero factor is between 1 and $f_q+1$, so the magnitude is bounded by $\tau(s)$. Outside the finite set of primes dividing $2k$ the factor is exactly $f_q+1$. Inside that set both factor valuations lie in $[0,\log_2(f_q+1)]$. For $f_q\ge1$ their difference is at most $f_q=(f_q-1)+1$. Summing gives $|v_2(B(s))-V|\le D(s)+\omega(2k)$, including repeated prime factors of $k$. For a signed coefficient with $e_2=1$, $B(s)=0$ and the cost vanishes. These bounds pay for the integral phases lost in passing from $\tau(kr)$ to the actual coefficient.

For a fixed finite set of primes one can also restrict the Lambert summation to indices coprime to their product $Q$. The coefficient is the divisor count after deleting these prime factors from $r$. Choose $q\nmid Q$, take $a=2u$ and $M=2kqQ$. The same proof uses $D(s)+\omega(2kQ)$ in the valuation comparison. The odd-index family is $Q=2$.

## One-sided squarefree residual

For $E^*(2^k)$, $a(r)=\sum_{d\mid r}\mu^2(d)=2^{\omega(r)}$. Take $A=k$, $M=2k$ and $h=d$ where $d\ge1$ is a fixed digit position relative to the start. The selected $r_0=mp$ is squarefree. Its marked phase at shift $n-1$ is

~~~math
2^{\omega(m)+1-(j_0+1)}=2^{-d}.
~~~

The comparison $a(r)\le\tau(kr)$ follows prime by prime. At $q\mid k$ the valuation difference at $s=kr$ is at most $f_q$ by the same bounds in $[0,\log_2(f_q+1)]$. At $q\nmid k$ there is no difference when $f_q\le1$. When $f_q\ge2$, $|1-v_2(f_q+1)|\le f_q-1$ since $0\le v_2(f_q+1)\le f_q$. Thus the bound $D(s)+\omega(k)$ suffices. Apply the one-sided cost estimate to the sum of all the other terms' nonnegative fractional parts. After removing integer terms, this sum and the marked phase give the true phase modulo one.

For $w=0^\ell$, choose $d=\ell+1$ and require residual less than $2^{-\ell-1}$. For a word with a 1 at position $d\le\ell$ and zeros elsewhere, the marked phase is the left endpoint $2^{-d}$ of its half-open cylinder. A residual in $[0,2^{-\ell})$ stays inside it, even if the residual vanishes. The positive real bound prevents wraparound. A small centered chord alone would give no direction at that endpoint.

The same midpoint argument can cover a mixed multiplicative example. Fix a nonempty finite prime set $\mathcal Q$, and sum $(2^{kr}-1)^{-1}$ over indices $r$ for which $q^2\nmid r$ at every prime $q\notin\mathcal Q$. In the resulting coefficient the local factors are $e_q+1$ on $\mathcal Q$ and $2^{\mathbf1_{e_q\ge1}}$ elsewhere. The valuation arguments above give the bound $D(s)+\omega(k)$. Choose $q\in\mathcal Q$, $a=2u$, $A=kq^a$, $M=2kq$, and $h=\ell+1$. At the selected source, all exponents apart from the one at $q$ are one. Its phase is the desired midpoint, so every fixed word satisfies the window theorem for this family as well.

## From retained incidences to complete occurrences

For the midpoint applications the aperture is $\delta=2\sin(\pi/2^{\ell+1})$, the chord distance to either cylinder endpoint. The full residual chord is bounded by the sum of individual chord costs by telescoping the unit-modulus factors. For the squarefree application use the indicated one-sided residual bound as $\delta$. Take $W$ sufficiently large that the conditional mean cost is less than $\delta/2$ for all sufficiently large $N$, uniformly in $H$. Markov then gives a fraction at least $P_0/4$ of all incidences with cost strictly less than $\delta$.

Write $F_{\rm ok}(n)$ for the successful incidences. Since $\lambda\ge\lambda_\infty/2$ for late $N$, Cauchy–Schwarz gives at least $H\lambda_\infty^2 P_0^2/(64 B_2)$ distinct $n$ with $F_{\rm ok}(n)>0$. A word starting at $n$, read at shift $n-1$, occupies positions $n,\ldots,n+\ell-1$. Discard up to $\ell-1$ distinct starts beyond $N+H-\ell+1$. For all large $N$ one can take $c=\lambda_\infty^2 P_0^2/(128 B_2)$. This retains the same physical window and exponent even at $H=N$, and a window with $N=H=\lfloor X/2\rfloor$ lies in each sufficiently long prefix of length $X$. The constants in the assertion are for fixed parameters. Evaluating $c$ and the onset would require explicit constants in the analytic estimates.

This is an arithmetic assertion in the binary expansion. The separate finite spacer transfer handles alignment in power-of-two radices for an every-word hypothesis. The squarefree conclusion asserts the zero word and one-1 words. All four families have positive lower density of the period-breaking word $0^s1$ for every fixed $s\ge1$, so the existing periodic-block bound yields $D^+<1$ in each base $2^s$. Limiting digit frequencies and the previously unresolved simple-normality classifications remain open. [Periodic-block discrepancy bound](../phase32/lambert-power-radices.md#a-word-absent-from-the-periodic-blocks)

For the squarefree-index series, a single selected term is a power of two. A sufficient next input for general words would count incidences with several prescribed *true* arrival columns $kr-\omega(r)$, with a conditional residual bound on that same event. One could then assign a source to each 1 and a guard source at relative place $\ell+1$ to place the sum at a midpoint. Fixing several truncated count atoms leaves the untested larger primes free to move each arrival. The argument above controls this displacement for exclusion of unwanted contributions. Shortening the window below exponent $7/12$ would require a stronger progression comparison or a different counting argument.

## Finite checks

The exact script checks the coefficient formulas against the divisor sums, then tests the magnitude and valuation comparisons for $1\le r\le1024$ and eleven stretches including $36$, $72$ and $108$. It also checks all midpoint congruences through word length eight at each stretch, and the squarefree endpoint and available positive margin for each digit position. Hail reproduced 45,056 coefficient comparisons, 16,830 midpoint identities and 484 squarefree endpoint identities. The analytic argument supplies the asymptotic window counts. [Exact finite checks](../../scripts/phase34_marked_lambert.py)
