# The fourth divisor series favors binary zero

Let $d_4(n)$ be the number of ordered quadruples of positive integers of product $n$. Thus $d_4(1)=1$, $d_4(p)=4$ and $d_4(p^2)=10$ for prime $p$. Put
$$
x_k=\sum_{n\ge1}d_4(n)2^{-kn}\qquad(k=1,2,\ldots).
$$

**Paper proof with finite certificate and external input.** For each fixed $k$ the limiting frequency of binary zeros in $x_k$ exists and is strictly greater than one half. Consequently $x_k$ is not simply normal in **any** radix $2^\ell$, $\ell\ge1$. For $k=1,2,3$ the zero frequencies at odd and even digit positions are different. Positions start at one after the radix point.

| Stretch | Odd positions | Even positions | All positions |
|---|---|---|---|
| 1 | [0.5023685011, 0.5024280345] | [0.5024689836, 0.5026093808] | [0.5024187423, 0.5025187077] |
| 2 | [0.5828926522, 0.5902482235] | [0.5484302426, 0.5511253599] | [0.5656614474, 0.5706867917] |
| 3 | [0.6255780126, 0.6298672126] | [0.6595969089, 0.6653369153] | [0.6425874608, 0.6476020639] |

For clarity, $d_4$ counts ordered factorizations, not divisors that are fourth powers. The [external arithmetic input](https://hexagonmath.org/pdf/2612.01141v1) is Stefan Ringer's Theorem 3.6 with Definition 3.1 and the local density formula. Corollary 9.1 already gives full nonnormality. [Proposition D.2](https://github.com/StefanRinger/erdos-borwein-lambert-digits/blob/c71cbfc0124c4b0a50bb669d94f092af56ac11f6/paper/sections/carry_certificates.tex#L172-L232) separates two phase laws at stretch one using Fourier coefficients. Ringer [explicitly distinguishes that result from separating one-digit marginals](https://github.com/StefanRinger/erdos-borwein-lambert-digits/blob/c71cbfc0124c4b0a50bb669d94f092af56ac11f6/paper/sections/binary_digit_laws.tex#L1091-L1106). Here the **single bit** suffices. The result is a deduction using the preprint, separate from its named endpoints. No historical priority or independent human peer review is claimed.

## Which phase governs a bit?

Write $f(v)=\binom{v+3}3=2^{e(v)}u(v)$ with $u(v)$ odd. For independent geometric valuations $V_p$ with probabilities $(1-1/p)p^{-v}$ define
$$
 U=\prod_p u(V_p),\qquad A=\left(\sum_p(e(V_p)\bmod2)-k\,1_{V_2=0}\right)\bmod2,\qquad
 \pi_{a,u}=\Pr(A=a,U=u).
$$
Only finitely many terms affect either quantity almost surely, since $f(0)=1$, $f(1)=4$ and $\sum_p p^{-2}<\infty$. The sign from source parity is present only for odd $k$. These are the actual limiting local densities by the Chinese remainder theorem with the same summable tail.

In [the resonant model](https://github.com/StefanRinger/erdos-borwein-lambert-digits/blob/c71cbfc0124c4b0a50bb669d94f092af56ac11f6/paper/sections/binary_digit_laws.tex#L478-L505), use $c=2$, $\mathsf r=k$, $\mathsf t=2$. Purity holds since $f(v)$ is polynomial and its odd part is bounded by $f(v)$. The base-$2^k$ cut $h$ has phase $\psi=h\bmod(2/\gcd(2,k))$. Its subcolumn $(j,\rho)$, $j\ge1$, $0\le\rho<k$, has independent Poisson counts for mark $u$ with mean
$$
(2/k)\pi_{(\rho-k(\psi+j))\bmod2,u}.
$$
It contributes at binary position $i=kj-\rho$. These positions enumerate the positive integers exactly once. Hence after any binary cut $q$ of parity $s$, the limiting fractional law is that of
$$
\left\{\sum_{i\ge1}2^{-i}S_i\right\},\qquad
S_i=\sum_u u P_{i,u},\qquad P_{i,u}\sim {\rm Pois}\!\left((2/k)\pi_{(s+i)\bmod2,u}\right)
$$
independently. Indeed the formula first holds at $q=kh$ since subtraction equals addition modulo two. For $q=kh+d$, $0\le d<k$, apply multiplication by $2^d$ modulo one to the limit. The vanished columns are integers and the remaining classes shift by $d$. Every progression of cuts used this way has a natural law by Theorem 3.6. The limits have no atoms. Grouping the finitely many progressions by parity proves the asserted two laws. Cut parity zero means **odd** digit position.

## All stretches from four on

Let $s_2$ denote binary popcount. The product bound $s_2(ab)\le s_2(a)s_2(b)$ follows by distributing the bits and carrying. We have
$$
 \mathbb E s_2(U)\le \prod_p\mathbb E s_2(f(V_p))<9/5.
$$
For the first inequality use $s_2(u(v))=s_2(f(v))$, take finite products and apply Fatou's lemma. For the second, $s_2(f(v))\le v+1$: check $0\le v\le4$, then $f(5)=56<64$ and $f(v+1)/f(v)=(v+4)/(v+1)<2$ thereafter. For $p\le31$ the checker sums through valuation 15, using the geometric tail for $v+1$ thereafter. At larger primes the factor is at most $1+3/p^2$ because both initial popcounts equal one and $(1-x)\sum_{v\ge2}v x^v=x^2(2-x)/(1-x)$ at $x=1/p$. Their product is at most $\exp(3/31)\le31/28$. The final comparison uses rational arithmetic only.

If $C_m$ is the integer carry from beyond position $m$, the first $m$ bits are the low $m$ bits of $\sum_{i=1}^m 2^{m-i}S_i+C_m$. Their total popcount is at most the sum of the popcounts of all jumps plus $s_2(C_m)$. By the moment estimate in Proposition D.2, $\mathbb EU<1762$, so $\mathbb E C_m<3524/k$ uniformly. Averaging over the two cut parities preserves the one-bit distribution at every offset because shifting by one bit interchanges the two laws. The average expected popcount at each position is the same limiting one probability, while the expected jump cost per position is $\mathbb E s_2(U)/k$. Divide by $m$ and let $m\to\infty$. Thus the limiting one probability is below $9/(5k)$, strictly below half for $k\ge4$.

## Small stretches and the parity certificate

Use [fourth.py](fourth.py), standard-library Python. The exact quantities are in units $Q=2^{88}$. The output intervals are rounded out to ten decimal places.

1. Products of lower probability masses keep only odd marks up to $L$, with phase addition modulo two. Beyond the small prime cutoff $P$, let $s$ be the rounded-down sum of $p^{-2}$ for $P<p\le5\,000\,000$ and $h$ the upper bound for all $p>P$ after allowing a rounding unit per prime and an integral-test tail. The mass of no exceptional valuation is at least $1-h$. A single valuation two and no other exceptions has probability at least $s-h/P-h^2$, by subtracting valuations at least three and joint exceptions. Its mark is 5 and its phase increment is one. No discarded mass is restored.
2. Each column's true rate is bracketed by twice its retained class mass divided by $k$, and $2(1-m_{1-a})/k$, where $m_{1-a}$ is the other retained class mass. Start its mass at zero using a degree-33 lower Taylor bound for the exponential of minus the upper rate. Convolve with lower mark intensities and divide by the next jump count through 23. All entries are nonnegative. The 184-bit packing is exact since each scaled raw convolution coefficient is at most $2Q^2$. Truncate and floor only after multiplication.
3. Initialize the distant carry to zero. Working backwards, convolve with the next independent column and map the sum to its floor half. Classes alternate, starting at class zero. At the last two depths $N-1,N$ for even $N$, the next fresh column has class one and zero respectively. For each processed class $a$, put $r_a=(1+\exp(-2\lambda_a))/2$ where $\lambda_a=(2/k)\Pr(A=a)$. All marks are odd, hence $r_a$ is the maximum mass of a parity. Conditioning successively on the least significant column bounds each residue of a depth-$j$ block modulo $2^j$ by the product of the corresponding $r_a$. Altering its distant carry by $C$ changes the output only in at most $C$ residues. Independence and the moment bound therefore give coupling loss at most 3524 times that product. The checker rounds this loss upwards. Missing paths are already charged by working with lower masses.
4. With the current carry $C$ and the independent next column of class $a$, the zero probability is exactly
$$
 \tfrac12\left(1+e^{-2\lambda_a}\left(2\Pr(C\ {\rm even})-1\right)\right).
$$
Use retained even and odd masses separately and subtract the coupling loss from each lower bound. Enclose the exponential by alternating Taylor polynomials at the appropriate rate endpoints. All exponential arguments have magnitude at most four and the omitted terms decrease at the degrees used. The code also intersects with the direct bit-mass interval. Applying the parity identity **before** charging the unknown carry mass gives the tighter stretch-one enclosure. In the code, class 1 governs odd positions and class 0 governs even positions. Output labels 0 and 1 denote the parity of the preceding cut.

The last operation averages the two interval bounds, retaining full precision. Simple normality in any power-of-two radix would make the mean number of ones in its aligned binary groups exactly half their length. The proved one-bit bias rules this out. There is no claim of an effective onset for the original arithmetic digit sequence.

## Reproduction

Run the checker with Python 3.11 or later from this directory. It uses no third-party packages. Compare both output streams with the [fixed transcript](fourth.txt).

~~~sh
python3 -I -B fourth.py > ordinary.out
python3 -I -B -O fourth.py > optimized.out
cmp ordinary.out optimized.out
cmp ordinary.out fourth.txt
~~~

The finite checks test the local factors, a direct convolution, truncation, alternating exponential bounds, the sign of the bias and the separation of the marginal intervals. Suppressing the phase contribution from valuation zero at the prime two is a deliberate negative control. These are enclosures of the limiting laws, not observations of a digit prefix. The program takes the marked law as input. It does not prove the external arithmetic theorem. The work was AI-assisted and has not had independent human peer review.
