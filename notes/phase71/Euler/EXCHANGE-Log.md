# Inverse period and lift

**Paper proof.** Can backward depths supply a complete period? Even using **every** available depth on a row, they never do. For $k\ge2$ put $Q=Q_k$ and $n=\lfloor\log_3 Q\rfloor$. If $1\le j\le n$ then $0<3^j-1<Q$. If $Q\mid 3^{n+1}-1$, the quotient would be a positive even integer below three since $Q$ is odd and $Q>3^n$. Thus $2Q=3^{n+1}-1$ and $Q\equiv4\bmod9$. But the initialized denominators modulo nine starting with $k=0$ give
$$
 1,1,7,8,2,8,7,1,1,8,8,2,1,7,1,2,8,8
$$
followed by $1,1$ again. The coefficient $4k+2$ has period nine and the recurrence repeats this list. This rules out 4, so $\operatorname{ord}_Q(3)>n+1$. Multiplying by the prescribed inverse and sign, all units, preserves this orbit length. The $n+1$ sampled powers form a strict segment. A period of a proper divisor would leave the other residue unspecified, and the interval is a test modulo the whole $Q$.

For the finite-depth Euler event a hit on **any one** component suffices, without requiring a common window. Uniform one-coordinate trit statistics on the actual selected rows would suffice. The unavailable information is the marginal on the prescribed inverse at the selected exponent. In the logarithm calculation one must retain $V+c$ in the total word, while here $r_d=(r_0+jQ)/3^d$ needs the unique lift $j$ selected by divisibility. The $k=2$ example is $r_0=2,Q=7,j=1,d=1$, giving trit 1 instead of 0. The Padé phase and the true phase differ by a signed error. It is their trit that agrees exactly.
