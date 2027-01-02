# A common exceptional set for sparse observation windows

**Paper proof.** The growing comparison can be made strong enough to withstand selection on the scale of the [prime grid](../../phase101/LogGrid/README.md). The estimate is about the presence of a suitable pair **given a transition**, even if all the transitions are chosen adversarially. It never asserts that a transition occurs.

For $0<\theta<1/2$ use the first $K=\lfloor(\log N)^\theta\rfloor$ disjoint pairs in either original **least-prime** schedule. Here is the only growth input in this choice. In the logarithm case the prime number theorem, and in the BBP case the prime number theorem in the fixed progression $1\bmod8$, give $p_i=O(i\log(2i))$. Indeed $r_i=O(i)$ by the removal count in [the sparse control](../Arithmetic/Schedule.md). Every prime below $p_i$ in the relevant list, except possibly those at most $r_i$, has been chosen by step i. Thus the prime's rank is at most $i+r_i$. This invocation can be avoided by using K from [the four-axis test](Growing.md) and retaining only the estimate in K below.

Fix any positive integer r. The four-axis proof works for at most $4r$ axes with $r$ **fixed**, replacing $N^5$ by $N^{4r+1}$ and 40 differences by $8(4r+1)$. There are still only $O_r(\log N)$ insertions, the sum of distinct prime divisors is still $o_r(\log N)$, and the final normalized error is $O_r(N^{-\gamma_r})$ for some $\gamma_r>0$, for example $2^{-8(4r+1)-10}$. Only fixed frequencies are needed.

For each square from [the four-square test](../Arithmetic/Coverage.md) take the product of triangular tents of height one inscribed in its two sides. Its integral is $p/4$ with $p=1/4096$. By uniform approximation take a real trigonometric polynomial f within $p/32$ of this function, subtract $p/32$, and denote the resulting polynomial by g. Thus $g\le1_{\rm square}$, $|g|\le2$, and its mean $\mu_g\ge3p/16$. If the square count at a time is below $pK/16$, then the centered sum of g is at most $-pK/8$.

Average the $2r$-th power of that centered sum in time. Expanding, any term using an index only once has zero product-length integral. Every term differs from its product integral by $O_r(N^{-\gamma_r})$, uniformly in the chosen indices, since the combined polynomial has fixed coefficient norm and uses at most $4r$ axes. At most $O_r(K^r)$ terms have no singleton (partition the $2r$ slots into at most r groups). Markov and a union over four squares give an exceptional set E depending only on the components, with
~~~math
|E|/N=O_r(K^{-r}+N^{-\gamma_r}).
~~~
Outside E at least $pK/16$ pairs hit whenever the total changes digit, simultaneously for every possible total. Since r is arbitrary the same E, defined by the four counts, has size $O_A(N/(\log N)^A)$ for each fixed A in the least-prime schedules. There is no assertion of uniform constants in A.

For **any** subset of the first N starts, even selected using the actual incoming numerators, the number of changes in it is at most $16/p$ times its hit count averaged over K plus $|E|$. In particular a grid of size comparable to $N/\log N$ loses a vanishing proportion. The error still swamps a target of just a power of $\log N$ changes. There is no inference from marginal equidistribution that the selected starts change digits. The missing input is a signed lower estimate on actual hits, or on actual transitions themselves.
