# A fourth-root remainder for a one-sided sine test

**Paper proof.** Let $x$ be an irrational real root of $x^2=ax+b$ for integers $a,b$. Write $s_i=\sin(2\pi3^ix)$, $S_N=\sum_{i<N}s_i$ and $E_N=2\sum_{i<N}s_i^2$, starting at zero. Write $C_N$ for the count among the first $N$ fractional ternary digits of 2 when $\sigma=1$ and of 0 when $\sigma=-1$. Put $y=\sigma x$, $c=\sigma a$, so $y^2=cy+b$. Define $\rho=1$ if $2\lfloor y\rfloor-c\ge0$ and $\rho=1/2$ otherwise. Then
$$
 \liminf_{N\to\infty}
 \frac{\sigma S_N-E_N/\sqrt2+9 C_N}{N^{1/4}}
 \ \ge\ \frac{(8\rho)^{1/4}}{150}.
 \tag{1}
$$
For √2 and the golden ratio the larger elementary constant applies to the positive sign. An undershoot by a fixed margin $\eta>0$ on arbitrarily late prefixes **without** the count term would prove recurrence of that specified digit. In particular a signed difference that is $o(N^{1/4})$ along a subsequence would suffice. Both sign estimates remain open. This is an arithmetic refinement of [the all-real block inequality](Quadratic.md). It is separate from the Lean proof of that inequality.

## 1. What the sine difference counts

Let $e_i$ be the digits of $y$ in positions $i\ge1$. Reflection complements ordinary digits by irrationality. Thus the twos of $y$ are counted by $C_N$. Let $L=L_N=\sum_{i=1}^{N-2}|e_{i+2}-e_i|$. Set $r=1/\sqrt2$, $f(w)=w(w-r)^2$ and $K=\pi(1+r)^2$. The triple-angle formula gives
$$
 \sum_{i<N} f(\sigma s_i)=\sigma S_N+\sigma(s_0-s_N)/4-E_N/\sqrt2.
$$
Replace every 2 in the infinite expansion of $y$ by 1. Let $v_i$ be the new sines. They belong to $[0,1]$. On this interval $|f'|\le1$ by the quadratic $(w-r)(3w-r)$. For $w<0$ use $f(w)\ge(1+r)^2 w$ and $f(v_i)\le(1+r)^2 v_i$. In either case
$$
 f(\sigma s_i)\ge f(v_i)-(1+r)^2|\sigma s_i-v_i|.
$$
At cut $i$ the sine error is bounded by $2\pi\sum_{t>i}3^{i-t}{\bf1}_{e_t=2}$. Summing geometrically gives at most $\pi(C_N+1/2)$. Whenever $e_{i+1}=2$, this individual allowance is at least $2\pi/3$, whereas the error never exceeds 2. Thus after multiplication by $(1+r)^2$ we save more than $1/5$ per counted 2.

In the modified expansion, a lag-two mismatch begins with 001, 011, 100 or 110. The first two give tails in $[1/27,1/18]$ or $[4/27,1/6]$. The others reflect these about $1/4$. In the first case $1/5<v_i<7/20$ and in the second $v_i>4/5$. Use $\sin t\ge t-t^3/6$ at $2\pi/27$, $\sin t\le t$ at $\pi/9$, and the alternating lower polynomial through degree seven at $8(31415/10000)/27$ for the last inequality. With $7/10<r<708/1000$ we get $f(v_i)\ge1/150$ in every case. Replacing a 2 costs at most two units of lag-two variation. Consequently
$$
 \sigma S_N-E_N/\sqrt2+9C_N
 \ge L/150+(9+1/5-K-1/75)C_N-O(1).
 \tag{2}
$$
The count coefficient on the right is positive, using $r<708/1000$ and $\pi<22/7$. It suffices to consider subsequences where $L+C_N=O(N^{1/4})$.

## 2. Two parity estimates from one initialized square

Put $n=N-2$, $h=\lfloor n/2\rfloor$, $m=\lfloor h/2\rfloor$, $g_i=\lfloor3^i y\rfloor$ and
$$
 P_i=g_{i+2}-g_i=8g_i+3e_{i+1}+e_{i+2}.
$$
Take $X_0=P_0$, $X_i=P_i-3P_{i-1}=e_{i+2}-e_i$ for $i\ge1$. The generating series $X$ satisfies $X(1/3)=8y$ by telescoping. Let
$$
 U=(X^2-8c X-64b)/(1-3z).
$$
Its coefficients are integers. The true value at $1/3$ yields $U_n=-\sum_{k\ge1}3^{-k}[z^{n+k}](X^2-8cX-64b)=O_y(1+L)$, since splitting at first index $n$ bounds each column by $O_y(1+L+k)$. Sum $3|U_{i-1}|\le|U_i|+|[z^i](X^2-8cX)|$ through $n$. This gives $\sum_{i\le n}|U_i|\le L^2/2+O_y(1+L)$.

Modulo two, squaring the relation $X=(1-3z)\sum P_i z^i$ gives $U\equiv(1+z)\sum P_i z^{2i}$. Each odd difference $e_{i+2}-e_{i+1}$ therefore gives two nonzero columns. Each difference of absolute value two uses a 2, incident to at most two pairs. Hence
$$
 T=\sum_{0\le i<h}|e_{i+2}-e_{i+1}|
 \le L^2/4+O_y(1+L+C_N).
$$

For the second estimate work in rationals with odd denominators. Put $A=X(z/3)$, $V=U(z/3)$, $d=1-z$ and $J_i=(-1)^i(e_{i+2}-e_{i+1})$. The coefficients of $A/d$ are $3^{-i}P_i$, congruent modulo four to $J_i$. For $i>0$ we have $[z^i]dJ=(-1)^i X_i$. Set
$$
 A'=(A-dJ)/4,\qquad V'=(V-J(2A-dJ-8c))/16.
$$
Expanding gives $(A')^2-2cA'-4b=dV'$. Since $A'$ has odd denominators, so does $V'$. Modulo two the coefficient at index $i$ of $A'/d$ is $e_{i+1}$ for even $i$ and $e_{i+2}$ for odd $i$. Indeed $3^{-i}$ modulo eight is 1 or 3 respectively. Squaring repeats each such bit twice in $V'$. In particular an adjacent 11 contributes two nonzero entries.

Through degree $h-1$, the support of $V$ costs $O_y(1+L^2)$ entries. At any other index where $V'$ is nonzero, the coefficient of $J(2A-dJ-8c)$ must be nonzero and divisible by 16. Charge weight $|J_i||X_j|$ for each pair with this sum and $j>0$, and, by convention, $2|J_i|$ for $j=0$. A single unit cannot suffice, because the factor $2\cdot3^{-j}-(-1)^j$ is odd at $j>0$. Total weight is at most $(L+2)T$. Thus pairs 11 starting at positions 1 through $m$ number at most $(L+2)T/4+O_y(1+L^2)$.

## 3. Covering ordinary nonzero positions

Cover these positions through $m$ by the indices $1\le i\le m$ where $e_i$ or $e_{i+1}$ is nonzero. Its indicator changes only if $e_i\ne e_{i+2}$, so there are at most $r_0=L/2+1$ runs. Besides the pairs 11 its size costs at most $T+2C_N$. Along the subsequences under consideration the total size is therefore $M\le L^3/16+O_y(N^{1/2}+1)$.

Here is the arithmetic lower bound on the sumset needed to finish. Write $v=\{y\}$ and $v^2+c'v+b'=0$, $c'=2\lfloor y\rfloor-c$. By subtracting initial columns,
$$
 R_k=\sum_{i+j>k}e_i e_j3^{k-i-j}+c'\sum_{i>k}e_i3^{k-i}
$$
is integral. Both indices start at one. It is positive at all cuts if $c'\ge0$. Otherwise the elementary quadratic norm gives $\|3^a y\|\gg_y3^{-a}$ by evaluating the scaled monic polynomial at the nearest integer and bounding the conjugate factor. Thus the last nonzero digit through $s$ is at least $s/2-O_y(1)$, by applying this estimate there.

Between consecutive nonzero positions $a<b_0$ consider $a\le k<b_1=\min(b_0,m)$. The linear tail costs at most $3|c'|3^{k-b_0}$. Take a fixed integer $D$ with $3^D>3|c'|$ and the last nonzero absolute digit position $l$ through $b_1-a-D$, or zero if absent. For $a\le k<a+l$ the pair $(a,l)$ alone dominates the linear tail. This covers at least $(b_1-a)/2-O_y(1)$ cuts. The initial prefix costs a constant, and the number of gaps is $o(m)$ by the bound on $M$. This proves positivity for at least $\rho m-o(m)$ cuts.

Let $q=\lceil4\log_3(m+2)\rceil$. If $(k,k+q]$ misses both the digit support and its sumset, the absolute tail is at most $\sum_{s>q}(4(m+s)+2|c'|)3^{-s}<1$ for large $m$. Apart from the final $q$ cuts, support through $m$ suffices. Add the singleton zero to our cover. Its sumset is covered by the unordered interval sums with repetition, of total length at most $(r_0+2)(M+1)$ since each interval occurs with total multiplicity at most $r_0+2$. Extending each to the left by $q$ costs $O((r_0+1)^2q)=o(N)$. Thus
$$
 \rho N/4-o(N)\le L^4/32+o(N).
$$
Combining with (2) proves (1). The proof uses the initialized quadratic equation at the tail bound and the support cover. The parity and covering methods build on [GF-570 §7](../phase70/Quadratic.md) and [the earlier gap argument](../phase57/w1-a1-ternary-language-sol.md). No theorem about primes or rational approximation is needed. Cross-model review is internal AI work.
